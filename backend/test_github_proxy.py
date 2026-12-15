import json
import unittest

import httpx
from fastapi import HTTPException

from github_proxy import public_github_request


class PublicGitHubProxyTests(unittest.IsolatedAsyncioTestCase):
    async def request(self, path, query=None, handler=None):
        self.requests = []

        def respond(request):
            self.requests.append(request)
            return handler(request) if handler else httpx.Response(200, json={"login": "octocat"})

        async with httpx.AsyncClient(
            transport=httpx.MockTransport(respond),
            headers={"Authorization": "Bearer test-token"},
        ) as client:
            return await public_github_request(client, path, query or {})

    async def test_public_user_uses_server_credential(self):
        response = await self.request("users/octocat")
        self.assertEqual(json.loads(response.body), {"login": "octocat"})
        self.assertEqual(self.requests[0].headers["Authorization"], "Bearer test-token")
        self.assertNotIn("test-token", response.body.decode())
        self.assertNotIn("authorization", response.headers)

    async def test_rejects_arbitrary_endpoints_before_upstream_request(self):
        for path in ["user", "user/repos", "https://example.com", "users/octocat/../user", "repos/o/r/issues"]:
            with self.assertRaises(HTTPException) as caught:
                await self.request(path)
            self.assertEqual(caught.exception.status_code, 404)
            self.assertEqual(self.requests, [])

    async def test_validates_query_parameters(self):
        for query in [{"per_page": "101"}, {"per_page": "0"}, {"per_page": "bad"}, {"access_token": "x"}, {"sort": "bad"}]:
            with self.assertRaises(HTTPException) as caught:
                await self.request("users/octocat/repos", query)
            self.assertEqual(caught.exception.status_code, 400)
            self.assertEqual(self.requests, [])

    async def test_private_repository_commits_are_never_returned(self):
        with self.assertRaises(HTTPException) as caught:
            await self.request("repos/owner/private/commits", handler=lambda _: httpx.Response(200, json={"private": True}))
        self.assertEqual(caught.exception.status_code, 404)
        self.assertEqual(len(self.requests), 1)

    async def test_public_repository_commits_and_file_filter(self):
        def handler(request):
            if request.url.path.endswith("/commits"):
                self.assertEqual(request.url.params["path"], "README.md")
                self.assertEqual(request.url.params["per_page"], "1")
                return httpx.Response(200, json=[{"sha": "abc"}])
            return httpx.Response(200, json={"private": False})

        response = await self.request("repos/owner/public/commits", {"path": "README.md", "per_page": "1"}, handler)
        self.assertEqual(json.loads(response.body), [{"sha": "abc"}])
        self.assertEqual(len(self.requests), 2)

    async def test_upstream_errors_keep_status_and_rate_limit_headers(self):
        for status in [401, 403, 404, 429]:
            response = await self.request("users/octocat", handler=lambda _, s=status: httpx.Response(s, json={"message": "internal error text"}, headers={"x-ratelimit-remaining": "0"}))
            self.assertEqual(response.status_code, status)
            self.assertEqual(response.headers["x-ratelimit-remaining"], "0")
            self.assertNotIn("internal error text", response.body.decode())

    async def test_network_failure_becomes_bad_gateway(self):
        def fail(request):
            raise httpx.ConnectError("offline", request=request)

        with self.assertRaises(HTTPException) as caught:
            await self.request("users/octocat", handler=fail)
        self.assertEqual(caught.exception.status_code, 502)


if __name__ == "__main__":
    unittest.main()
