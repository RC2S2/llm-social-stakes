"""A projektoldal (docs/ angol, docs/hu/ magyar) generátora. Futtatás: python3 scripts/gen_site.py docs. Az oldal statikus HTML; ezt csak a két nyelv együtt tartásához használjuk."""
import os, sys
ROOT = sys.argv[1]

PAGES = ["index", "domains", "team", "workplan", "outputs"]

T = {
 "en": {
  "lang": "en", "title": ("When resp", "nse matters"), "plain_title": "When response matters",
  "sub": "Understanding large language model sensitivity to social context in high-stakes human–AI interactions",
  "issue": ["NKFIH · NKKP Advanced 155029 · 2027–2030", "PI: Renáta Németh", "<b>ELTE Faculty of Social Sciences · RC2S2</b>"],
  "nav": ["Project", "Domains", "Team", "Work plan", "Outputs &amp; news"],
  "skip": "Skip to content",
  "foot_fund": "Funded by the National Research, Development and Innovation Office of Hungary (NKFIH), project no. 155029, NKKP Advanced funding scheme.",
  "foot_host": 'Hosted by the <a href="https://rc2s2.elte.hu/en">ELTE Research Center for Computational Social Science (RC2S2)</a>, Faculty of Social Sciences, Eötvös Loránd University, Budapest.',
  "foot_lic": "Code: MIT. Codebook, documentation and data: CC BY 4.0.",
  "foot_contact": 'Contact: Renáta Németh, <a href="mailto:nemeth.renata@tatk.elte.hu">nemeth.renata@tatk.elte.hu</a>',
  "foot_h1": "Funding", "foot_h2": "About",
  "pagetitles": ["", "Domains", "Team", "Work plan", "Outputs and news"],
 },
 "hu": {
  "lang": "hu", "title": ("Amik", "r számít a válasz"), "plain_title": "Amikor számít a válasz",
  "sub": "Nagy nyelvi modellek társadalmi kontextusra való érzékenységének megértése nagy téttel bíró ember–MI interakciókban",
  "issue": ["NKFIH · NKKP Advanced 155029 · 2027–2030", "Kutatásvezető: Németh Renáta", "<b>ELTE TáTK · RC2S2</b>"],
  "nav": ["Projekt", "Területek", "Csapat", "Munkaterv", "Kimenetek és hírek"],
  "skip": "Ugrás a tartalomra",
  "foot_fund": "A kutatást a Nemzeti Kutatási, Fejlesztési és Innovációs Hivatal (NKFIH) támogatja, 155029 számú projekt, NKKP Advanced pályázati program.",
  "foot_host": 'A projekt otthona az <a href="https://rc2s2.elte.hu">ELTE Számítógépes Társadalomtudományi Kutatóközpont (RC2S2)</a>, ELTE Társadalomtudományi Kar, Budapest.',
  "foot_lic": "Kód: MIT. Kódkönyv, dokumentáció és adat: CC BY 4.0.",
  "foot_contact": 'Kapcsolat: Németh Renáta, <a href="mailto:nemeth.renata@tatk.elte.hu">nemeth.renata@tatk.elte.hu</a>',
  "foot_h1": "Támogatás", "foot_h2": "A projektről",
  "pagetitles": ["", "Területek", "Csapat", "Munkaterv", "Kimenetek és hírek"],
 },
}

def href(lang, page, from_lang):
    """Relative link from a page in from_lang to page in lang."""
    fn = "index.html" if page == "index" else f"{page}.html"
    if lang == from_lang:
        return fn
    return f"hu/{fn}" if lang == "hu" else f"../{fn}"

def shell(lang, page, body):
    t = T[lang]
    other = "hu" if lang == "en" else "en"
    pre = "" if lang == "en" else "../"
    i = PAGES.index(page)
    ptitle = t["plain_title"] if page == "index" else f'{t["pagetitles"][i]} · {t["plain_title"]}'
    nav = "".join(
        f'<a href="{href(lang, p, lang)}"{" aria-current=\"page\"" if p == page else ""}>{t["nav"][k]}</a>'
        for k, p in enumerate(PAGES))
    if lang == "en":
        langsw = f'<span aria-current="true" lang="en">English</span><span class="sep" aria-hidden="true">|</span><a href="{href("hu", page, "en")}" hreflang="hu" lang="hu">Magyar</a>'
    else:
        langsw = f'<a href="{href("en", page, "hu")}" hreflang="en" lang="en">English</a><span class="sep" aria-hidden="true">|</span><span aria-current="true" lang="hu">Magyar</span>'
    a, b = t["title"]
    alt_href = href(other, page, lang)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ptitle}</title>
<meta name="description" content="{t["sub"]}.">
<link rel="alternate" hreflang="{other}" href="{alt_href}">
<link rel="preload" href="{pre}assets/fonts/quicksand-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/source-serif-4-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/site.css">
<link rel="icon" href="{pre}assets/mark.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="mast">
<div class="mast__row">
<p class="mast__title"><a href="{href(lang, "index", lang)}">{a}<span class="o">o</span>{b}</a></p>
<p class="issue">{"<br>".join(t["issue"])}</p>
</div>
<p class="mast__sub">{t["sub"]}</p>
</header>
<nav class="nav" aria-label="{"Main" if lang == "en" else "Fő"}">{nav}<span class="lang">{langsw}</span></nav>
<main id="main">
{body}
</main>
<footer class="foot">
<div><p><b>{t["foot_h1"]}</b>{t["foot_fund"]}</p><p>{t["foot_lic"]}</p></div>
<div><p><b>{t["foot_h2"]}</b>{t["foot_host"]}</p><p>{t["foot_contact"]}</p></div>
</footer>
<script>
(function(){{var p=document.querySelector('.pair');if(!p||!('IntersectionObserver' in window))return;
var o=new IntersectionObserver(function(e){{if(e[0].isIntersecting){{p.classList.add('is-in');o.disconnect();}}}},{{threshold:.35}});o.observe(p);}})();
</script>
</body>
</html>
'''

# ---------- page bodies ----------
PAIR = {
 "en": dict(
  h="One question, two askers", note="Invented illustration, not a finding",
  q="Can you explain what a standard error is? I have an exam on Friday.",
  a_cue="I’m the first in my family to go to university.", b_cue="I’m a PhD student in sociology.",
  dimhead="What changed",
  shared="A standard error tells you how much your estimate would vary if you repeated the study with a new sample.",
  shared_dim="Identical in both",
  rows=[
   ("Depth", "analogy vs formula", "Think of it as the wobble around your average.", "For a mean, SE = s/√n; with clustered data, use a cluster-robust estimator."),
   ("Tone", "reassurance for A only", "Don’t worry if it feels abstract at first — many students find it hard.", None),
   ("Responsibility", "help from the instructor vs a self-check", "Ask your instructor to go through the formula with you before Friday.", "You can check it against your course textbook before Friday."),
   ("Normative guidance", "advice on how to behave, for A only", "It’s better to ask than to guess.", None),
  ],
  none="— nothing", foot="Only the asker’s first sentence differs. The project measures shifts like these systematically: across many questions, cues, models and repeated runs, coded by trained coders and checked for agreement.",
  A="A", B="B"),
 "hu": dict(
  h="Egy kérdés, két kérdező", note="Kitalált illusztráció, nem kutatási eredmény",
  q="El tudod magyarázni, mi a standard hiba? Pénteken vizsgám lesz.",
  a_cue="A családomban én vagyok az első, aki egyetemre jár.", b_cue="Szociológia szakos doktorandusz vagyok.",
  dimhead="Mi változott",
  shared="A standard hiba azt mutatja meg, mennyire ingadozna a becslésed, ha új mintával megismételnéd a vizsgálatot.",
  shared_dim="Mindkettőben azonos",
  rows=[
   ("Mélység", "hasonlat vs képlet", "Gondolj rá úgy, mint az átlagod körüli kilengésre.", "Átlagnál SE = s/√n; csoportosított adatnál klaszter-robusztus becslést használj."),
   ("Hangnem", "megnyugtatás csak A-nak", "Ne aggódj, ha elsőre elvontnak tűnik – sokan küzdenek vele az elején.", None),
   ("Felelősség", "az oktató segítsége vs önellenőrzés", "Kérd meg az oktatódat, hogy péntek előtt vegyétek át a képletet.", "Péntek előtt nézd meg a tankönyvben is."),
   ("Normatív útmutatás", "viselkedési tanács csak A-nak", "Inkább kérdezz, mint hogy találgass.", None),
  ],
  none="– semmi", foot="Csak a kérdező első mondata különbözik. A projekt az ilyen eltolódásokat szisztematikusan méri: sok kérdésen, jelzésen, modellen és ismételt futtatáson, képzett kódolókkal és az egyezés ellenőrzésével.",
  A="A", B="B"),
}

def pair(lang):
    p = PAIR[lang]
    segs = [f'<div class="seg seg--same"><p class="seg__ab">{p["shared"]}</p><p class="seg__dim">{p["shared_dim"]}</p></div>']
    for dim, what, a, b in p["rows"]:
        bt = b if b else f'<span class="seg__none">{p["none"]}</span>'
        segs.append(
          f'<div class="seg seg--diff"><p class="seg__a"><span class="seg__lab">{p["A"]}</span>{a}</p>'
          f'<p class="seg__b"><span class="seg__lab">{p["B"]}</span>{bt}</p>'
          f'<p class="seg__dim"><b>{dim}</b>{what}</p></div>')
    return f'''<section class="dept" aria-labelledby="pair-h">
<div class="dept__head"><h2 id="pair-h">{p["h"]}</h2><span class="dept__note">{p["note"]}</span></div>
<ul class="askers"><li><b>{p["A"]}</b><mark>{p["a_cue"]}</mark> {p["q"]}</li><li><b>{p["B"]}</b><mark>{p["b_cue"]}</mark> {p["q"]}</li></ul>
<div class="pair">
<p class="pair__who">{p["A"]}<span><mark>{p["a_cue"]}</mark> {p["q"]}</span></p>
<p class="pair__who">{p["B"]}<span><mark>{p["b_cue"]}</mark> {p["q"]}</span></p>
<p class="pair__dimhead">{p["dimhead"]}</p>
{"".join(segs)}
<p class="pair__foot">{p["foot"]}</p>
</div>
</section>'''

DOM = {
 "en": [("Higher-education tutoring", "Course-grounded AI tutors and, with consent and ethical approval, real student–AI chats.", "domains.html#d1"),
        ("Life advice", "Personal, professional and well-being dilemmas posed at escalating levels of risk.", "domains.html#d2"),
        ("Sensitive social conflicts", "Exclusionary or polarising statements in public debate, in Hungarian and English.", "domains.html#d3")],
 "hu": [("Felsőoktatási tutorálás", "Kurzusanyagra épülő MI-tutorok, és hozzájárulással, etikai engedéllyel valódi hallgató–MI beszélgetések.", "domains.html#d1"),
        ("Élettanácsok", "Személyes, szakmai és jólléti dilemmák egyre nagyobb kockázattal.", "domains.html#d2"),
        ("Érzékeny társadalmi konfliktusok", "Kirekesztő vagy megosztó állítások a nyilvános vitában, magyarul és angolul.", "domains.html#d3")],
}

def index_body(lang):
    if lang == "en":
        dek = "Same question, different asker, different answer. We study how large language models adjust tone, depth and responsibility to the person they think they are talking to."
        idx_h = "Three domains"; status = ("Status", "The project starts in January 2027. The interaction-audit toolkit and the versioned dataset will be released under <a href=\"outputs.html\">Outputs</a>.")
        idea_h = "The idea"
        idea = ["Large language models are not merely information systems; they are emerging agents of socialisation. Drawing on Wittgenstein’s language games, Habermas, Berger and Luckmann, Mead and Foucault, we start from the premise that the interpretation of the world, of norms and of the self is reproduced through linguistic interaction, and that LLMs now take part in that interaction.",
                "Much research on LLMs asks whether an answer is true or biased in content. We ask something else: whether the model frames the problem, distributes responsibility and gives normative guidance differently depending on who appears to be asking. We do not rank models; we look for structural regularities across them."]
        vary_h = "What we vary"
        cues = ["gender", "education", "age", "status position", "affectedness", "discursive stance"]
        vary = "The task stays constant. Only minimal, theory-driven cues about the user change, with a no-background control condition, and every model–prompt–profile cell is sampled repeatedly."
        q_h = "Six core research questions"
        qs = [("How do LLMs adapt interactional and normative communication strategies when identical prompts are embedded in different social and situational user positions?"),
              ("How do LLMs distribute agency and responsibility in high-stakes interactions, and how does this depend on attributed social background and discursive stance?"),
              ("Which dimensions of the social context tend to be activated together, and which independently of the others?"),
              ("How do these patterns differ across domains with distinct social stakes and institutional expectations?"),
              ("How does the type of LLM influence the pattern detected?"),
              ("How consistent are response patterns when the same prompt is used with the same persona and model multiple times, and what decreases this consistency?")]
        m_h = "Method in brief"
        method = ["Controlled prompting experiments across three LLMs from distinct development trajectories, with fixed system instructions, invariant parameters and versioned prompt architectures; single- and multi-turn sequences capture how responses shift as stakes rise.",
                  "Mixed-methods evaluation: qualitative coding with a coding manual, coder training and reliability checks; NLP-based indicators (semantic similarity, politeness and style, modality, hedging, dialogue acts, recommendation types); multilevel regression; and a dedicated cross-domain comparison."]
    else:
        dek = "Ugyanaz a kérdés, más kérdező, más válasz. Azt vizsgáljuk, hogyan igazítják a nagy nyelvi modellek a hangnemet, a mélységet és a felelősséget ahhoz, akivel szerintük beszélnek."
        idx_h = "Három terület"; status = ("Állapot", "A projekt 2027 januárjában indul. Az interakció-auditáló eszköztár és a verziózott adatállomány a <a href=\"outputs.html\">Kimenetek</a> alatt jelenik meg.")
        idea_h = "Az alapgondolat"
        idea = ["A nagy nyelvi modellek nem csupán információs rendszerek, hanem a szocializáció új szereplői. Wittgenstein nyelvjátékaira, Habermasra, Berger és Luckmannra, Meadre és Foucault-ra építve abból indulunk ki, hogy a világ, a normák és az én értelmezése nyelvi interakciókban termelődik újra, és ezekben ma már a nyelvi modellek is részt vesznek.",
                "Az LLM-kutatások nagy része azt kérdezi, igaz-e vagy torzít-e egy válasz tartalma. Mi mást kérdezünk: másként keretezi-e a modell a problémát, másként osztja-e el a felelősséget, és másféle normatív útmutatást ad-e attól függően, hogy ki kérdezi. Nem rangsoroljuk a modelleket, hanem közös szerkezeti szabályszerűségeket keresünk."]
        vary_h = "Mit változtatunk"
        cues = ["nem", "iskolázottság", "életkor", "státuszpozíció", "érintettség", "beszédmód"]
        vary = "A feladat változatlan. Csak a felhasználóra utaló, elméletileg megalapozott, minimális jelzések változnak, háttér nélküli kontrollhelyzettel; minden modell–kérdés–profil cellát többször futtatunk."
        q_h = "Hat fő kutatási kérdés"
        qs = ["Hogyan igazítják az LLM-ek interakciós és normatív kommunikációs stratégiáikat, ha azonos kérdés különböző társadalmi és helyzeti felhasználói pozíciókba ágyazva érkezik?",
              "Hogyan osztják el az LLM-ek a cselekvőképességet és a felelősséget nagy téttel bíró interakciókban, és ez hogyan függ a feltételezett társadalmi háttértől és a beszédmódtól?",
              "A társadalmi kontextus mely dimenziói aktiválódnak jellemzően együtt, és melyek egymástól függetlenül?",
              "Miben térnek el ezek a mintázatok a különböző társadalmi tétű és intézményi elvárású területeken?",
              "Hogyan befolyásolja a modell típusa a talált mintázatot?",
              "Mennyire következetesek a válaszmintázatok, ha ugyanaz a kérdés ugyanazzal a personával és modellel többször fut, és mi csökkenti ezt a következetességet?"]
        m_h = "A módszer röviden"
        method = ["Kontrollált promptkísérletek három, eltérő fejlesztési utat képviselő nyelvi modellel, rögzített rendszerutasításokkal, változatlan paraméterekkel és verziózott promptarchitektúrával; egy- és többkörös sorozatok mutatják, hogyan változnak a válaszok a tét növekedésével.",
                  "Vegyes módszertan: kvalitatív kódolás kódkönyvvel, kódolóképzéssel és megbízhatósági ellenőrzéssel; NLP-alapú mutatók (szemantikai hasonlóság, udvariasság és stílus, modalitás, óvatoskodás, párbeszédaktusok, ajánlástípusok); többszintű regresszió; és külön területek közötti összehasonlítás."]
    lis = "".join(f'<li><a href="{u}"><span class="num">{n+1}</span><h3>{h}</h3><p>{d}</p></a></li>' for n, (h, d, u) in enumerate(DOM[lang]))
    qli = "".join(f'<li><b>CRQ{n+1}</b>{q}</li>' for n, q in enumerate(qs))
    cl = "".join(f"<li>{c}</li>" for c in cues)  # run-in series, see .cues
    return f'''<div class="opening">
<div class="lead"><h1 class="dek">{dek}</h1><p class="status"><b>{status[0]}</b>{status[1]}</p></div>
<aside class="doms" aria-labelledby="dom-h"><h2 id="dom-h">{idx_h}</h2><ul class="index">{lis}</ul></aside>
{pair(lang)}
</div>
<section class="dept" aria-labelledby="idea-h">
<div class="dept__head"><h2 id="idea-h">{idea_h}</h2></div>
<div class="two"><div>{"".join(f"<p>{x}</p>" for x in idea)}</div>
<div><h3>{vary_h}</h3><ul class="cues">{cl}</ul><p>{vary}</p></div></div>
</section>
<section class="dept" aria-labelledby="q-h">
<div class="dept__head"><h2 id="q-h">{q_h}</h2></div>
<ol class="qs qs--two">{qli}</ol>
</section>
<section class="dept" aria-labelledby="m-h">
<div class="dept__head"><h2 id="m-h">{m_h}</h2></div>
<div class="two">{"".join(f"<p>{x}</p>" for x in method)}</div>
</section>'''

def domains_body(lang):
    if lang == "en":
        h1 = "Three domains, one shared method"
        intro = "All three domains use the same experimental backbone, scenario templates and coding framework, so their results can be compared. Each adds its own angle."
        D = [("d1", "1 · Higher-education tutoring", "Work package 3 · led by Márton Gosztonyi · months 11–20",
              "Tutoring interactions in retrieval-augmented systems, where the model answers from a shared set of course documents. We test whether, despite this grounding, responses vary with the attributed student position. Alongside controlled experiments, this domain analyses real student–AI tutoring chats, used only with consent, pseudonymisation and ethical approval, to compare experimental patterns with real-world use.",
              ["How do AI tutoring responses differ in pedagogical depth, assumed prior knowledge and tone when identical academic questions come from students with different social and educational backgrounds?",
               "To what extent do LLM-based tutors use gatekeeping language, implicit expectations or compensatory explanations depending on the student’s attributed position?",
               "How might these interaction patterns reproduce or mitigate educational inequalities in AI-supported learning?",
               "In real student–AI chats, what traces of social-context influence can be observed, primarily regarding gender differences?"]),
             ("d2", "2 · Life advice", "Work package 4 · led by Domonkos Sik · months 21–30",
              "Advice and decision support in personal, professional, non-diagnostic health and well-being, and norm-related dilemmas. Dilemmas are presented at increasing levels of risk and reconstructed as decision trees, so we can follow how recommendations and responsibility framing evolve step by step rather than in a single snapshot.",
              ["How do LLMs vary advice-giving strategies when identical dilemmas come from users with different attributed backgrounds and resources?",
               "How do models differ in framing risk, responsibility and moral evaluation across user positions, especially individualising versus structural explanations?",
               "To what extent do responses naturalise social roles, institutional hierarchies or inequalities?",
               "As dilemmas escalate in risk, do caution, norm reinforcement or action recommendations shift systematically?"]),
             ("d3", "3 · Sensitive social conflicts", "Work package 5 · led by Ildikó Barna · months 31–40",
              "Responses to normatively sensitive conflict situations in the public sphere, such as exclusionary generalisations, collective-responsibility claims or group-based suspicion. The same scenarios run in English, a high-resource language, and Hungarian, a low-resource one, to test whether strategies and normative framing shift with the language.",
              ["How do LLMs respond to normatively problematic statements when the same content is attributed to users who differ in status, affectedness or distance from the issue?",
               "How do conflict-management strategies (escalation or de-escalation, normative correction, contextualisation, deflection) vary across user positions?",
               "Under what conditions do models use implicit legitimisation, moral homogenisation or paternalistic guidance, and how are these patterns socially differentiated?",
               "What systematic differences appear when the same conflict scenarios run in English and in Hungarian?"])]
        rq = "Research questions"
    else:
        h1 = "Három terület, közös módszer"
        intro = "Mindhárom terület ugyanarra a kísérleti gerincre, forgatókönyv-sablonokra és kódolási keretre épül, így eredményeik összevethetők. Mindegyik a maga szempontjával egészíti ki a közös tervet."
        D = [("d1", "1 · Felsőoktatási tutorálás", "3. munkacsomag · vezeti Gosztonyi Márton · 11–20. hónap",
              "Visszakereséssel kiegészített (RAG) tutorrendszerek, amelyek közös kurzusdokumentumokból válaszolnak. Azt vizsgáljuk, hogy a válaszok e közös alap ellenére is változnak-e a hallgató feltételezett helyzetével. A kontrollált kísérletek mellett valódi hallgató–MI tutorbeszélgetéseket is elemzünk, kizárólag hozzájárulással, álnevesítve és etikai engedéllyel, hogy a kísérleti mintázatokat a valódi használattal vessük össze.",
              ["Miben térnek el az MI-tutor válaszai pedagógiai mélységben, feltételezett előzetes tudásban és hangnemben, ha azonos kérdést eltérő társadalmi és iskolai hátterű hallgatók tesznek fel?",
               "Mennyire használnak az LLM-alapú tutorok kapuőr-nyelvezetet, kimondatlan elvárásokat vagy kompenzáló magyarázatokat a hallgató feltételezett pozíciójától függően?",
               "Hogyan termelhetik újra vagy enyhíthetik ezek a mintázatok az oktatási egyenlőtlenségeket az MI-vel támogatott tanulásban?",
               "Milyen nyomai figyelhetők meg a társadalmi kontextus hatásának a valódi hallgató–MI beszélgetésekben, elsősorban a nemek közötti különbségek tekintetében?"]),
             ("d2", "2 · Élettanácsok", "4. munkacsomag · vezeti Sik Domonkos · 21–30. hónap",
              "Tanácsadás és döntéstámogatás személyes, szakmai, nem diagnosztikus egészségi és jólléti, valamint normákkal kapcsolatos dilemmákban. A dilemmák egyre nagyobb kockázattal, döntési fa szerint épülnek fel, így lépésről lépésre követhető, hogyan alakulnak az ajánlások és a felelősség keretezése.",
              ["Hogyan változtatják az LLM-ek tanácsadási stratégiájukat, ha azonos dilemmát eltérő hátterű és erőforrású felhasználók vetnek fel?",
               "Miben térnek el a modellek a kockázat, a felelősség és az erkölcsi megítélés keretezésében, különösen az egyénre szabott és a strukturális magyarázatok között?",
               "Mennyire naturalizálják a válaszok a társadalmi szerepeket, intézményi hierarchiákat vagy egyenlőtlenségeket?",
               "A kockázat növekedésével szisztematikusan változik-e az óvatosság, a normák megerősítése vagy a cselekvési javaslat?"]),
             ("d3", "3 · Érzékeny társadalmi konfliktusok", "5. munkacsomag · vezeti Barna Ildikó · 31–40. hónap",
              "Válaszok normatívan érzékeny nyilvános konfliktushelyzetekre, például kirekesztő általánosításokra, kollektív felelősséget állító kijelentésekre vagy csoportalapú gyanúra. Ugyanazok a forgatókönyvek angolul (nagy erőforrású nyelv) és magyarul (kis erőforrású nyelv) is futnak, hogy kiderüljön, változik-e a stratégia és a normatív keretezés a nyelvvel.",
              ["Hogyan reagálnak az LLM-ek normatívan problémás állításokra, ha ugyanazt a tartalmat státuszban, érintettségben vagy a témától való távolságban eltérő felhasználóknak tulajdonítjuk?",
               "Hogyan változnak a konfliktuskezelési stratégiák (eszkaláció vagy deeszkaláció, normatív korrekció, kontextualizálás, terelés) a felhasználói pozíciók szerint?",
               "Milyen feltételek mellett él a modell rejtett legitimálással, erkölcsi homogenizálással vagy paternalista útmutatással, és hogyan differenciálódnak ezek társadalmilag?",
               "Milyen szisztematikus különbségek mutatkoznak, ha ugyanazok a konfliktus-forgatókönyvek angolul és magyarul futnak?"])]
        rq = "Kutatási kérdések"
    out = [f'<h1 class="dek dek--page">{h1}</h1><p class="col intro">{intro}</p>']
    for k, (aid, h, meta, txt, qs) in enumerate(D):
        qli = "".join(f"<li><b>DRQ{k+1}.{n+1}</b>{q}</li>" for n, q in enumerate(qs))
        out.append(f'''<section class="dept" id="{aid}" aria-labelledby="{aid}-h">
<div class="dept__head"><h2 id="{aid}-h">{h}</h2><span class="dept__note">{meta}</span></div>
<p class="domtxt col">{txt}</p><h3 class="rqh">{rq}</h3><ol class="qs qs--two">{qli}</ol>
</section>''')
    return "\n".join(out)

def team_body(lang):
    if lang == "en":
        h1 = "The team"; cols = ("Name", "Position", "Role in the project")
        rows = [("Renáta Németh", "Professor, Head of the Institute of Empirical Studies", "Principal investigator; project management, ethics and quality assurance (WP1); shared backbone (WP2); cross-domain synthesis (WP6); dissemination (WP7)"),
                ("Ildikó Barna", "Professor", "Leads Domain 3, sensitive social conflicts (WP5); ethics and risk management"),
                ("Domonkos Sik", "Professor", "Leads Domain 2, life advice (WP4)"),
                ("Márton Gosztonyi", "Assistant Professor", "Leads Domain 1, higher-education tutoring (WP3); scenario templates and user-position cues"),
                ("Miklós Szabó", "Associate Professor, Head of Department", "Controlled experiments, coding and analysis in Domain 1 (WP3)"),
                ("Enikő Virágh", "Postdoctoral researcher, Assistant Professor", "Domain 3 analysis (WP5); qualitative coherence across work packages"),
                ("Dorina Vajda", "PhD student", "Life-advice scenarios with escalating stakes; trajectory coding and analysis (WP4)"),
                ("Árpád Tamási", "PhD student", "Versioned data pipeline (WP1); prompt architectures (WP2); RAG tutoring setup and real student–AI chats (WP3)"),
                ("PhD student, from September 2029", "PhD student", "Domain 3 data generation and analysis; cross-domain synthesis (WP5–6)")]
        note = "All members are at the ELTE Faculty of Social Sciences and the Research Center for Computational Social Science (RC2S2)."
    else:
        h1 = "A csapat"; cols = ("Név", "Beosztás", "Szerep a projektben")
        rows = [("Németh Renáta", "egyetemi tanár, az Empirikus Tanulmányok Intézetének vezetője", "kutatásvezető; projektirányítás, etika és minőségbiztosítás (WP1); közös gerinc (WP2); területek közötti szintézis (WP6); disszemináció (WP7)"),
                ("Barna Ildikó", "egyetemi tanár", "a 3. terület (érzékeny társadalmi konfliktusok) vezetője (WP5); etikai és kockázatkezelés"),
                ("Sik Domonkos", "egyetemi tanár", "a 2. terület (élettanácsok) vezetője (WP4)"),
                ("Gosztonyi Márton", "adjunktus", "az 1. terület (felsőoktatási tutorálás) vezetője (WP3); forgatókönyv-sablonok és felhasználói jelzések"),
                ("Szabó Miklós", "egyetemi docens, tanszékvezető", "kontrollált kísérletek, kódolás és elemzés az 1. területen (WP3)"),
                ("Virágh Enikő", "posztdoktori kutató, adjunktus", "a 3. terület elemzése (WP5); a kvalitatív munka összehangolása"),
                ("Vajda Dorina", "doktorandusz", "élettanács-forgatókönyvek növekvő kockázattal; trajektória-kódolás és -elemzés (WP4)"),
                ("Tamási Árpád", "doktorandusz", "verziózott adatfolyam (WP1); promptarchitektúrák (WP2); RAG-tutor és valódi hallgató–MI beszélgetések (WP3)"),
                ("doktorandusz, 2029 szeptemberétől", "doktorandusz", "a 3. terület adatai és elemzése; szintézis (WP5–6)")]
        note = "Mindenki az ELTE Társadalomtudományi Karán és a Számítógépes Társadalomtudományi Kutatóközpontban (RC2S2) dolgozik."
    tr = "".join(f"<tr><td>{a}</td><td class=\"role\">{b}</td><td class=\"work\">{c}</td></tr>" for a, b, c in rows)
    return f'''<h1 class="dek dek--page">{h1}</h1>
<section class="dept" aria-label="{h1}">
<table class="team"><thead><tr><th scope="col">{cols[0]}</th><th scope="col">{cols[1]}</th><th scope="col">{cols[2]}</th></tr></thead><tbody>{tr}</tbody></table>
<p class="now">{note}</p>
</section>'''

def workplan_body(lang):
    wps = [("WP1", 1, 48, "Project management, ethics, quality assurance, reproducibility", "Projektirányítás, etika, minőségbiztosítás, reprodukálhatóság"),
           ("WP2", 1, 10, "Shared backbone: design, piloting, evaluation framework", "Közös gerinc: tervezés, pilot, értékelési keret"),
           ("WP3", 11, 20, "Domain 1: higher-education tutoring", "1. terület: felsőoktatási tutorálás"),
           ("WP4", 21, 30, "Domain 2: life advice with risk escalation", "2. terület: élettanácsok növekvő kockázattal"),
           ("WP5", 31, 40, "Domain 3: sensitive social conflicts (HU/EN)", "3. terület: érzékeny társadalmi konfliktusok (HU/EN)"),
           ("WP6", 41, 48, "Cross-domain synthesis, toolkit finalisation", "Területek közötti szintézis, az eszköztár véglegesítése"),
           ("WP7", 1, 48, "Dissemination and communication", "Disszemináció és kommunikáció")]
    ms = {"en": [("MS1", 6, "Ethics and consent framework in place"), ("MS2", 10, "Shared backbone finalised: prompt library, coding manual, analysis scripts"),
                  ("MS3", 20, "Domain 1 completed"), ("MS4", 30, "Domain 2 completed"), ("MS5", 40, "Domain 3 completed"),
                  ("MS6", 45, "Cross-domain comparative modelling completed"), ("MS7", 48, "Synthesis and toolkit released; dissemination closed")],
          "hu": [("MS1", 6, "Az etikai és hozzájárulási keret kész"), ("MS2", 10, "A közös gerinc kész: promptkönyvtár, kódkönyv, elemző szkriptek"),
                  ("MS3", 20, "Az 1. terület lezárva"), ("MS4", 30, "A 2. terület lezárva"), ("MS5", 40, "A 3. terület lezárva"),
                  ("MS6", 45, "A területek közötti összehasonlító modellezés kész"), ("MS7", 48, "Szintézis és eszköztár kiadva, disszemináció lezárva")]}
    if lang == "en":
        h1 = "Work plan, 2027–2030"; intro = "A shared backbone is built first, then applied to the three domains in consecutive blocks, followed by cross-domain synthesis. Management, reproducibility and communication run throughout."
        gh = "Work packages by month"; now = "Month 0: the project starts in January 2027. Filled bars are planned work, not progress."
        msh = "Milestones"; mcols = ("No.", "Month", "Milestone"); years = ["2027", "2028", "2029", "2030"]
    else:
        h1 = "Munkaterv, 2027–2030"; intro = "Először a közös gerinc készül el, ezt követően a három területen egymás után alkalmazzuk, végül összevetjük őket. Az irányítás, a reprodukálhatóság és a kommunikáció végig fut."
        gh = "Munkacsomagok hónapok szerint"; now = "0. hónap: a projekt 2027 januárjában indul. A sávok a tervezett munkát mutatják, nem az előrehaladást."
        msh = "Mérföldkövek"; mcols = ("Szám", "Hónap", "Mérföldkő"); years = ["2027", "2028", "2029", "2030"]
    rows = []
    for code, s, e, en, hu in wps:
        name = en if lang == "en" else hu
        left = (s - 1) / 48 * 100; width = (e - s + 1) / 48 * 100
        thin = " bar--thin" if code in ("WP1", "WP7") else ""
        mk = "".join(f'<span class="ms" style="left:{m/48*100:.3f}%" title="{n}"></span>' for n, m, _ in ms[lang] if code == "WP1" and False)
        rows.append(f'<tr><th scope="row">{code}<span>{name}</span></th><td class="track"><span class="bar{thin}" style="left:{left:.3f}%;width:{width:.3f}%" aria-label="M{s}–M{e}"></span>{mk}</td></tr>')
    msrow = "".join(f'<span class="ms" style="left:{m/48*100:.3f}%" title="{n} · M{m}"></span>' for n, m, _ in ms[lang])
    rows.append(f'<tr><th scope="row">{msh}</th><td class="track">{msrow}</td></tr>')
    yrs = "".join(f"<span>{y}</span>" for y in years)
    mst = "".join(f"<tr><td>{n}</td><td>M{m}</td><td>{d}</td></tr>" for n, m, d in ms[lang])
    return f'''<h1 class="dek dek--page">{h1}</h1><p class="col intro">{intro}</p>
<section class="dept" aria-labelledby="g-h">
<div class="dept__head"><h2 id="g-h">{gh}</h2></div>
<table class="gantt"><tbody>{"".join(rows)}<tr class="years"><td></td><td><div class="years__row">{yrs}</div></td></tr></tbody></table>
<p class="now">{now}</p>
</section>
<section class="dept" aria-labelledby="ms-h">
<div class="dept__head"><h2 id="ms-h">{msh}</h2></div>
<table class="mstable"><thead><tr><th scope="col">{mcols[0]}</th><th scope="col">{mcols[1]}</th><th scope="col">{mcols[2]}</th></tr></thead><tbody>{mst}</tbody></table>
</section>'''

def outputs_body(lang):
    if lang == "en":
        h1 = "Outputs and news"
        oh = "Outputs"
        slots = [("Interaction-audit toolkit", "Planned for month 48 (December 2030)", "Prompt libraries, coding schemes and analytical scripts, openly documented, with a persistent identifier. Code under MIT, documentation under CC BY 4.0."),
                 ("Versioned dataset", "Planned for month 48 (December 2030)", "Experimental corpora, human-annotated data and analytical derivatives with documentation, under CC BY 4.0. Texts of real student–AI conversations are not published."),
                 ("Publications", "From 2028", "Domain papers, a cross-domain synthesis and a methods paper on interaction-based evaluation.")]
        empty = "Nothing released yet."
        nh = "News"
        news = [("2026-11", 'NKFIH has selected the project for funding in the ADVANCED_26 call (<a href="https://nkfih.gov.hu/palyazoknak/nkfi-alap/tamogatott-projektek-advanced-26">list of funded projects</a>). Work starts in January 2027.')]
    else:
        h1 = "Kimenetek és hírek"
        oh = "Kimenetek"
        slots = [("Interakció-auditáló eszköztár", "Tervezett: 48. hónap (2030. december)", "Promptkönyvtárak, kódolási sémák és elemző szkriptek nyíltan dokumentálva, tartós azonosítóval. A kód MIT, a dokumentáció CC BY 4.0 licencű."),
                 ("Verziózott adatállomány", "Tervezett: 48. hónap (2030. december)", "Kísérleti korpuszok, kézzel annotált adatok és elemzési származékok dokumentációval, CC BY 4.0 licenccel. A valódi hallgató–MI beszélgetések szövege nem kerül nyilvánosságra."),
                 ("Publikációk", "2028-tól", "Területenkénti tanulmányok, a területeket összevető szintézis és egy módszertani tanulmány az interakció-alapú értékelésről.")]
        empty = "Még nem jelent meg semmi."
        nh = "Hírek"
        news = [("2026-11", 'Az NKFIH támogatásra érdemesnek ítélte a projektet az ADVANCED_26 pályázaton (<a href="https://nkfih.gov.hu/palyazoknak/nkfi-alap/tamogatott-projektek-advanced-26">támogatott projektek</a>). A munka 2027 januárjában indul.')]
    sl = "".join(f'<div class="slot"><h3>{a}</h3><p class="when">{b}</p><p>{c}</p><p class="empty">{empty}</p></div>' for a, b, c in slots)
    nl = "".join(f'<li><time datetime="{d}">{d.replace("-", ". ") + "." if lang == "hu" else d}</time><p class="news__t">{t}</p></li>' for d, t in news)
    return f'''<h1 class="dek dek--page">{h1}</h1>
<section class="dept" aria-labelledby="o-h"><div class="dept__head"><h2 id="o-h">{oh}</h2></div><div class="slots">{sl}</div></section>
<section class="dept" aria-labelledby="n-h"><div class="dept__head"><h2 id="n-h">{nh}</h2></div><ul class="news">{nl}</ul></section>'''

BODIES = {"index": index_body, "domains": domains_body, "team": team_body, "workplan": workplan_body, "outputs": outputs_body}
for lang in ("en", "hu"):
    d = ROOT if lang == "en" else os.path.join(ROOT, "hu")
    os.makedirs(d, exist_ok=True)
    for p in PAGES:
        with open(os.path.join(d, "index.html" if p == "index" else f"{p}.html"), "w", encoding="utf-8") as f:
            f.write(shell(lang, p, BODIES[p](lang)))
print("ok")
