# Working together

This repository is the project's public face: the project website and the shared rules. Work in progress (code, interim results, drafts, literature, the research log) lives in the private working repository [RC2S2/llm-social-stakes-work](https://github.com/RC2S2/llm-social-stakes-work), visible to the RC2S2 research group only. Finished results are published openly: when a paper is submitted, its code and data go into an anonymised copy for the reviewers; after acceptance, into a public repository under RC2S2. Everyone works in it the same way, people and AI assistants alike.

The repository's primary language is English. The website is bilingual, so everything shown on it is written in English and Hungarian.

## 1. Changes reach `main` only through pull requests

Nobody writes to `main` directly, project leads and admins included. Every change is made on a separate branch and reaches `main` through a pull request (PR). GitHub enforces this.

- **In the browser:** after editing a file, GitHub offers *Create a new branch for this commit and start a pull request*. Choose it, give the change a short title and click *Create pull request*.
- **With an AI assistant** (Claude Code, Codex): ask it to create a branch and open a PR. The repository's `AGENTS.md` requires this of them too.
- The author may merge their own PR once the automatic check is green. If you want someone's opinion, request them as a reviewer.

## 2. What may go into the repository

The repository is public. It never contains:

- personal data (names other than the team's, e-mail addresses, student IDs, signatures);
- research data or excerpts of it, in particular the student–AI conversations;
- ethics committee (KEAB) material, which belongs in the private [RC2S2/keab](https://github.com/RC2S2/keab) repository;
- the research plan PDF.

## 3. Editing the website

- News is in [`content/news.md`](content/news.md), the team in [`content/team.md`](content/team.md), and interns in [`content/interns.md`](content/interns.md). These files feed the website in both languages and include instructions for adding entries.
- Every entry is written in English and in Hungarian.
- While a paper is under review, the website announces neither the paper nor its venue, so reviewers cannot identify the authors. The news item goes up after acceptance.
- The text of the other pages is in `scripts/gen_site.py`; change it with an AI assistant or ask Árpád.
- Nobody edits the HTML in `docs/` by hand: GitHub regenerates and publishes the site after every merge to `main`. The PR check reports formatting errors in the content files.

## 4. Methodological decisions

When the project makes a methodological decision (sampling, coding scheme, model choice, an analysis step), it goes into the research log in the working repository ([RC2S2/llm-social-stakes-work](https://github.com/RC2S2/llm-social-stakes-work), `log/`), together with who decided and who wrote the entry.
