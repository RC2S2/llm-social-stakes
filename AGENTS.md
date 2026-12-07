## llm-social-stakes – OTKA project (NKKP Advanced 155029)

The KEAB (ethics) application of this project is not in this repo: it lives in the private RC2S2 KEAB repo, folder `../keab/llm-social-stakes/`. Work on it there, following that folder's `AGENTS.md`.

This is the project's public repo (GitHub Pages site in `docs/`). Never commit personal data, KEAB material, raw research data or the research plan PDF (`kutatasi-terv/` is gitignored and stays local). The history was restarted on 2026-11-27; the earlier history, which contained personal data, is kept only locally as a git bundle, outside every repo.

Raw research data (the conversations) never goes into this repo.

### Working rules

The team's rules are in `SZABALYOK.md`. Never commit or push to `main`: work on a branch and open a pull request (`gh pr create`); `main` is protected. The site's editable content is in `tartalom/` (`hirek.md`, `csapat.md`; both languages in every entry); other page text is in `scripts/gen_site.py`. The HTML in `docs/` is generated and gitignored: never edit it by hand; run `python3 scripts/gen_site.py docs` to preview locally. GitHub Actions regenerates and deploys the site on every merge to `main`.

### Research log (`naplo/`)

When a methodological decision is made in a conversation (sampling, coding scheme, model choice, analysis steps, or a change to any of these), offer to record it in `naplo/` as a new file `YYYY-MM-DD-short-title.md`, following the template in `naplo/README.md`, in Hungarian. Always fill in who decided (names and roles, as the researcher states them; ask if unclear) and who wrote the entry (you, and who asked). Never rewrite an existing entry: a changed decision gets a new entry that links the old one. No personal data, data excerpts or KEAB matters in the log; those go to the private `keab` repo.

