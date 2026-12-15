```
 ██████╗ ██╗████████╗██████╗ ███╗   ██╗ █████╗
██╔════╝ ██║╚══██╔══╝██╔══██╗████╗  ██║██╔══██╗
██║  ███╗██║   ██║   ██║  ██║██╔██╗ ██║███████║
██║   ██║██║   ██║   ██║  ██║██║╚██╗██║██╔══██║
╚██████╔╝██║   ██║   ██████╔╝██║ ╚████║██║  ██║
 ╚═════╝ ╚═╝   ╚═╝   ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝
```

Your code has a fingerprint. We read it.

[<img src="./public/favicon.svg" alt="GitDNA Logo" width="52" />](https://gitdna.xyz)
[![Live Website](https://img.shields.io/badge/Live-gitdna.xyz-00dcff?style=for-the-badge&logo=googlechrome&logoColor=black)](https://gitdna.xyz)

[![GitHub stars](https://img.shields.io/github/stars/Aanishnithin07/gitdna?style=for-the-badge)](https://github.com/Aanishnithin07/gitdna/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](./LICENSE)
[![Made with React](https://img.shields.io/badge/Made%20with-React-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![Powered by Groq](https://img.shields.io/badge/Powered%20by-Groq-F55036?style=for-the-badge)](https://console.groq.com/)

![GitDNA Demo](./docs/demo.gif)


## What Is GitDNA

GitHub profiles are mostly static stats: stars, repos, followers, and a sea of green squares. They tell you what happened, not how someone builds, ships, collaborates, or burns out. The most interesting signal on GitHub is behavior, and behavior is buried in events, commit language, timing, consistency, and execution style.

GitDNA turns public GitHub activity into behavioral intelligence. It analyzes patterns, generates a developer archetype, maps working rhythm, scores traits, and surfaces insights through a cinematic frontend. It feels less like reading a profile and more like decoding a builder.

## Features

| Feature | Description |
|---|---|
| 🧬 Developer DNA Scan | Generates an AI-backed personality and coding archetype from live GitHub telemetry. |
| 🧠 Neural Traits Radar | Visual trait profile for creativity, discipline, collaboration, boldness, depth, and velocity. |
| ⚔️ Battle Mode | Compare two developers head-to-head with trait overlays and AI battle analysis. |
| 🔥 Roast Engine | Brutal but data-grounded profile roast with redemptive closing line. |
| 🕰️ Time Machine | Year-by-year narrative evolution of a developer's coding journey. |
| 🗺️ GitMap | Geospatial-style insight card connecting region, language focus, and output signal. |
| ✍️ Commit Linguistics | Psychological and style analysis from real commit message patterns. |
| 💥 Cognitive Load Analysis | Burnout-style risk scoring based on timing, activity spread, and commit behavior. |
| 📰 GitHub Newspaper | Multi-page AI-generated news edition for a developer profile. |
| 🎴 Trading Card Generator | Exportable collectible-style developer card with rarity and stats. |
| 🏆 Achievement Vault | Unlockable profile achievements and progression style milestones. |
| 🔗 Share + Deep Links | Direct links to profile states and comparison flows. |
| 🥚 Hidden Layer | ...and 9 hidden easter eggs. | try to figure it out!

## Tech Stack

- Frontend: React, Vite, Recharts, Framer Motion
- AI Layer: Groq (Llama 3.1) + Google Gemini Flash
- Backend: FastAPI, Python, httpx
- Deployment: Vercel (frontend) + Railway (backend)
- Data: GitHub REST API + GitHub Events API

## Contributing

GitHub credentials belong on the backend. For local development, set
`GITHUB_TOKEN` in `backend/.env`; on Vercel, set it in the project's environment
variables and redeploy. Browser requests use `/api/github` to fetch public data
through the backend. Do not set `VITE_GITHUB_TOKEN`: Vite embeds `VITE_` values
in public JavaScript bundles.

GitDNA is open source. PRs welcome.

- Open issues: https://github.com/Aanishnithin07/gitdna/issues
- Fork, build, improve, ship.

## Creator

Built by @Aanishnithin07

Vision: make developer identity visible through behavior, not vanity metrics.

- GitHub: https://github.com/Aanishnithin07
- X/Twitter: https://x.com/aanishnithin07

## License

MIT Licensed.
Free to use, fork, and build on.







