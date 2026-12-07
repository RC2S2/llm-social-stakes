# OTKA – az LLM-ek társadalmi kontextusérzékenysége

NKFI Alap, ADVANCED_26 pályázat (NKKP Advanced 155029), ELTE TáTK RC2S2. Vezető: Németh Renáta. Kezdés: 2027. január 1., négy év.

Ebben a repóban gyűlik minden, ami a projekthez tartozik. A közös munka szabályai: [SZABALYOK.md](SZABALYOK.md) (a mainbe csak pull requesttel).

| Mappa | Mi van benne |
|---|---|
| `kutatasi-terv/` | A beadott kutatási terv (`Research_Plan.pdf`, 2026. február) – csak helyben, nem nyilvános |
| KEAB-kérelem | Az RC2S2 privát KEAB-repójában: [`../keab/llm-social-stakes/`](../keab/llm-social-stakes/) (GitHub: [RC2S2/keab](https://github.com/RC2S2/keab), privát). 2026. november 27-ig itt volt. |
| `tartalom/` | A projektoldal szerkeszthető tartalma: hírek (`hirek.md`), csapat (`csapat.md`) |
| `docs/` | A projektoldal (GitHub Pages, angol + `docs/hu/` magyar) stílusa és képei. A HTML-oldalakat a `scripts/gen_site.py` generálja a `tartalom/` alapján; a GitHub Actions minden mainbe kerülés után legenerálja és kiteszi őket. Helyben: `python3 scripts/gen_site.py docs`. Tervezési rendszer: `DESIGN.md`, termékleírás: `PRODUCT.md`. |
| `openspec/` | OpenSpec: specifikációk és változásjavaslatok |
| `naplo/` | Kutatási napló: a módszertani döntések, ki hozta és miért ([sablon](naplo/README.md)) |

## Beépített skillek

A repóban két skill van telepítve Claude Code-hoz és Codexhez (`.claude/`, `.agents/`):

| Skill | Mire való | Indítás | Dokumentáció |
|---|---|---|---|
| Impeccable | A projektoldal tervezése, kritikája és csiszolása (`DESIGN.md`, `PRODUCT.md`) | `/impeccable`, például `/impeccable critique docs/` | [impeccable.style/docs](https://impeccable.style/docs/) |
| OpenSpec | Specifikációk és változásjavaslatok az `openspec/` mappában | `/opsx:explore`, `/opsx:propose`, `/opsx:apply`, `/opsx:archive` | [github.com/Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) |

A kutatási adat (a beszélgetések) nem kerül ebbe a repóba. Ez a projekt nyilvános repója: személyes adat, KEAB-anyag és a kutatási terv nem kerül bele.
