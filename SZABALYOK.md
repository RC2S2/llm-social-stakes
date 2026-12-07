# Közös szabályok

Ez a repó a projekt nyilvános munkaterülete: a projektoldal, a kód és a módszertani döntések helye. Mindenki ugyanígy dolgozik benne, emberek és AI-asszisztensek is.

## 1. A mainbe csak pull requesttel

A `main` ágra senki nem ír közvetlenül, a vezetők és az adminok sem. Minden változtatás külön ágon készül, és pull requesttel (PR) kerül a mainbe. A GitHub ezt technikailag is kikényszeríti.

- **Böngészőből:** egy fájl szerkesztése után a GitHub felkínálja: *Create a new branch for this commit and start a pull request*. Ezt válaszd, adj rövid címet, és nyomd meg a *Create pull request* gombot.
- **AI-asszisztenssel** (Claude Code, Codex): kérd, hogy készítsen ágat és nyisson PR-t. Ezt a repó `AGENTS.md` fájlja elő is írja nekik.
- A PR-t a szerzője maga is beolvaszthatja (*Merge*), ha az automatikus ellenőrzés zöld. Ha valakinek a véleményét kéred, jelöld meg reviewerként.

## 2. Mi kerülhet a repóba

A repó nyilvános. Nem kerül bele:

- személyes adat (nevek a csapattagokon kívül, e-mail-címek, Neptun-kódok, aláírások);
- kutatási adat vagy adatrészlet, különösen a hallgató–MI beszélgetések;
- KEAB-anyag: ez a privát [RC2S2/keab](https://github.com/RC2S2/keab) repóba való;
- a kutatási terv PDF-je.

## 3. A projektoldal szerkesztése

- A hírek a [`tartalom/hirek.md`](tartalom/hirek.md), a csapat a [`tartalom/csapat.md`](tartalom/csapat.md) fájlban van. Ezeket böngészőből is nyugodtan szerkesztheted; a fájl elején leírás és minta van.
- Minden szöveg magyarul és angolul is megjelenik, ezért mindkét nyelven meg kell írni.
- A többi oldal szövege a `scripts/gen_site.py`-ban van; ezt AI-asszisztenssel vagy Árpival érdemes módosítani.
- A `docs/` mappa HTML-oldalait nem szerkesztjük kézzel: ezeket a GitHub minden mainbe kerülés után újragenerálja és kiteszi. A PR automatikus ellenőrzése jelzi, ha a Markdown-fájlban formai hiba van.

## 4. Módszertani döntések

Ha a projektben módszertani döntés születik (mintavétel, kódolási séma, modellválasztás, elemzési lépés), az bekerül a [kutatási naplóba](naplo/README.md), azzal együtt, hogy ki döntött és ki írta le.
