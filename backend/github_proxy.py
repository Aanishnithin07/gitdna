"""Allow only the public GitHub reads used by the frontend."""

import re
from urllib.parse import quote

import httpx
from fastapi import HTTPException
from fastapi.responses import JSONResponse

_USER = r"[A-Za-z0-9][A-Za-z0-9-]{0,38}"
_REPO = r"[A-Za-z0-9_.-]{1,100}"
_USER_PATH = re.compile(rf"users/{_USER}(?:/repos|/events/public)?")
_COMMITS_PATH = re.compile(rf"repos/({_USER})/({_REPO})/commits")


async def public_github_request(client: httpx.AsyncClient, path: str, query):
    user_match = _USER_PATH.fullmatch(path)
    commits_match = _COMMITS_PATH.fullmatch(path)
    if not user_match and not commits_match:
        raise HTTPException(status_code=404, detail="Unsupported GitHub resource.")

    allowed = {"per_page"}
    if path.endswith("/repos"):
        allowed.add("sort")
    if commits_match:
        allowed.add("path")
    params = dict(query)
    if set(params) - allowed:
        raise HTTPException(status_code=400, detail="Unsupported GitHub query.")
    if "per_page" in params and (
        not params["per_page"].isdigit() or not 1 <= int(params["per_page"]) <= 100
    ):
        raise HTTPException(status_code=400, detail="per_page must be between 1 and 100.")
    if "sort" in params and params["sort"] not in {"created", "updated", "pushed", "full_name"}:
        raise HTTPException(status_code=400, detail="Unsupported repository sort.")
    if len(params.get("path", "")) > 1024:
        raise HTTPException(status_code=400, detail="File path is too long.")

    try:
        if commits_match:
            owner, repo = commits_match.groups()
            if repo in {".", ".."}:
                raise HTTPException(status_code=404, detail="GitHub resource not found.")
            # A future token with private repo access must never expose that data.
            metadata = await client.get(f"https://api.github.com/repos/{owner}/{repo}")
            if metadata.status_code != 200:
                return _response(metadata)
            if metadata.json().get("private") is not False:
                raise HTTPException(status_code=404, detail="GitHub resource not found.")

        response = await client.get(
            f"https://api.github.com/{quote(path, safe='/')}", params=params,
        )
        return _response(response)
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="GitHub API request failed.") from exc


def _response(response: httpx.Response):
    headers = {
        key: response.headers[key]
        for key in ("x-ratelimit-remaining", "x-ratelimit-reset", "retry-after")
        if key in response.headers
    }
    if response.status_code >= 400:
        return JSONResponse(
            {"detail": "GitHub API request failed."},
            status_code=response.status_code, headers=headers,
        )
    return JSONResponse(response.json(), headers=headers)
