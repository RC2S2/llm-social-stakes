## llm-social-stakes – OTKA project (NKKP Advanced 155029)

The KEAB (ethics) application of this project is not in this repo: it lives in the private RC2S2 KEAB repo, folder `../keab/llm-social-stakes/`. Work on it there, following that folder's `AGENTS.md`.

This is the project's public repo (GitHub Pages site built from `docs/`). Never commit personal data, KEAB material, raw research data or the research plan PDF (`kutatasi-terv/` is gitignored and stays local). The history was restarted on 2026-11-27; the earlier history, which contained personal data, is kept only locally as a git bundle, outside every repo.

Raw research data (the conversations) never goes into this repo.

The repo's primary language is English: write files, commit messages, pull requests and log entries in English. The website is bilingual (English and Hungarian).

### Working rules

The team's rules are in `CONTRIBUTING.md`. Never commit or push to `main`: work on a branch and open a pull request (`gh pr create`); `main` is protected. The site's editable content is in `content/` (`news.md`, `team.md`, `interns.md`; English and Hungarian in every entry); other page text is in `scripts/gen_site.py`. The HTML in `docs/` is generated and gitignored: never edit it by hand; run `python3 scripts/gen_site.py docs` to preview locally. GitHub Actions regenerates and deploys the site on every merge to `main`.

### Working repository and research log

Work in progress (code, interim results, drafts, literature) and the research log (`log/`) live in the private repository RC2S2/llm-social-stakes-work, visible to the RC2S2 research group only. When a methodological decision is made in a conversation, offer to record it there, following that repository's `AGENTS.md`.
