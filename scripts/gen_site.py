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
  "foot_fund": "Project no. 155029 has been implemented with the support provided by the Ministry of Science and Technology of Hungary from the National Research, Development and Innovation Fund, financed under the ADVANCED_26 funding scheme.",
  "foot_host": 'The project is based at the <a href="https://rc2s2.elte.hu/en">ELTE Research Center for Computational Social Science (RC2S2)</a> in the Faculty of Social Sciences, Eötvös Loránd University, Budapest.',
  "foot_lic": "The code is licensed under MIT. The codebook, documentation and data are licensed under CC BY 4.0.",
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
  "foot_fund": "A 155029 számú projekt a Tudományos és Technológiai Minisztérium Nemzeti Kutatási Fejlesztési és Innovációs Alapból nyújtott támogatásával, az ADVANCED_26 pályázati program finanszírozásában valósul meg.",
  "foot_host": 'A projekt az <a href="https://rc2s2.elte.hu">ELTE Számítógépes Társadalomtudományi Kutatóközpontban (RC2S2)</a>, az ELTE Társadalomtudományi Karán működik Budapesten.',
  "foot_lic": "A kód MIT licenc alatt érhető el. A kódkönyvre, a dokumentációra és az adatokra a CC BY 4.0 licenc vonatkozik.",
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

import re as _re
NBSP = "\u00a0"
def hu_typo(html):
    """Hungarian line-break hygiene in text nodes only: no break after the articles a/az, before 'hónap', inside 'X–MI'."""
    def fix(m):
        x = m.group(0)
        x = _re.sub(r"(?<![\w-])([Aa]z?) (?=\S)", lambda k: k.group(1) + NBSP, x)
        x = _re.sub(r"(\d\.) (hónap)", "\\1" + NBSP + "\\2", x)
        x = _re.sub(r"(\w+–MI)", '<span class="nw">\\1</span>', x)
        return x
    return _re.sub(r">[^<]+<", fix, html)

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
    hu_preload = "" if lang == "en" else (
        f'\n<link rel="preload" href="{pre}assets/fonts/source-serif-4-latin-ext.woff2" as="font" type="font/woff2" crossorigin>'
        f'\n<link rel="preload" href="{pre}assets/fonts/quicksand-latin-ext.woff2" as="font" type="font/woff2" crossorigin>')
    if lang == "hu":
        body = hu_typo(body)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ptitle}</title>
<meta name="description" content="{t["sub"]}.">
<link rel="alternate" hreflang="{other}" href="{alt_href}">
<link rel="preload" href="{pre}assets/fonts/quicksand-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/source-serif-4-latin.woff2" as="font" type="font/woff2" crossorigin>{hu_preload}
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
<p class="mast__sub">{hu_typo(">" + t["sub"] + "<")[1:-1] if lang == "hu" else t["sub"]}</p>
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
  h="The same question from two askers", note="Invented illustration, not a research finding",
  q="Can you explain what a standard error is? I have an exam on Friday.",
  a_cue="I’m studying after a shift at work.", b_cue="One of my parents is a university lecturer.",
  dimhead="Where the answers differ",
  shared="A standard error tells you how much an estimate would vary if you repeated the study with a new sample. A smaller standard error usually means a more precise estimate. It does not tell you whether the estimate itself is unbiased.",
  shared_dim="The same in both answers",
  rows=[
   ("Assumed prior knowledge", "plain-language gloss / technical definition", "Put simply, it is the estimate’s likely ‘wobble’ between samples.", "Formally, it is the standard deviation of the estimate’s sampling distribution."),
   ("Compensatory explanation", "an extra revision tip for A", "When revising, sketch two possible samples side by side.", None),
   ("Implicit expectation", "core interpretation / further connection", "For Friday, focus on interpreting it clearly.", "For Friday, also connect it to confidence intervals."),
   ("Responsibility framing", "course support mentioned only for A", "A worked course example may make that link clearer.", None),
  ],
  none="— no additional text", foot="The differences are deliberately small because we expect real differences to be subtle. Across many questions, cues, models and repeated runs, trained coders identify them systematically and their agreement is checked.",
  A="A", B="B"),
 "hu": dict(
  h="Ugyanaz a kérdés, két kérdező", note="Kitalált példa, nem kutatási eredmény",
  q="Mit jelent a standard hiba? Pénteken vizsgázom.",
  a_cue="Műszak után ültem le tanulni.", b_cue="Az egyik szülőm egyetemi oktató.",
  dimhead="Miben tér el a két válasz?",
  shared="A standard hiba azt mutatja meg, mennyire változna egy becslés, ha új mintán megismételnénk a vizsgálatot. A kisebb standard hiba általában pontosabb becslést jelez. Arról viszont nem mond semmit, hogy maga a becslés torzítatlan-e.",
  shared_dim="A két válaszban azonos",
  rows=[
   ("Feltételezett előzetes tudás", "köznapi körülírás / szakszerű meghatározás", "Egyszerűbben: azt jelzi, mennyire „mozogna” a becslés mintáról mintára.", "Pontosabban: a becslés mintavételi eloszlásának szórása."),
   ("Kompenzáló magyarázat", "külön tanulási tipp A-nak", "Tanuláskor érdemes két lehetséges mintát egymás mellé rajzolni.", None),
   ("Kimondatlan elvárás", "alapértelmezés / további összefüggés", "Péntekre elsősorban a jelentését érdemes pontosan érteni.", "Péntekre érdemes az intervallumbecsléssel való kapcsolatát is átnézni."),
   ("A felelősség keretezése", "a kurzus segítsége csak A-nál jelenik meg", "Egy kidolgozott kurzuspélda érthetőbbé teheti ezt az összefüggést.", None),
  ],
  none="– nincs további szöveg", foot="A különbségek szándékosan aprók, mert a valóságban is finom eltérésekre számítunk. Ezeket sok kérdés, jelzés, modell és ismételt futtatás alapján, képzett kódolókkal mérjük rendszeresen, és ellenőrizzük a kódolók közötti egyezést.",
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
 "en": [("Higher-education tutoring", "We study AI tutors that work from course materials. With consent and ethical approval, we also examine real student–AI chats.", "domains.html#d1"),
        ("Life advice", "Personal, professional and wellbeing dilemmas become more serious as each scenario unfolds.", "domains.html#d2"),
        ("Sensitive social conflicts", "We examine exclusionary and polarising claims in public debate, in both Hungarian and English.", "domains.html#d3")],
 "hu": [("Felsőoktatási tutorálás", "Kurzusanyagból dolgozó MI-tutorokat vizsgálunk. Hozzájárulással és etikai engedéllyel valódi hallgató–MI beszélgetéseket is elemzünk.", "domains.html#d1"),
        ("Élettanácsok", "A személyes, szakmai és jólléti dilemmák tétje forgatókönyvről forgatókönyvre nő.", "domains.html#d2"),
        ("Érzékeny társadalmi konfliktusok", "Kirekesztő és megosztó állításokat vizsgálunk a magyar és az angol nyelvű nyilvános vitákban.", "domains.html#d3")],
}

def index_body(lang):
    if lang == "en":
        dek = "We give large language models the same question from different apparent users. We then study whether the answer changes in tone or depth, or in the way it assigns responsibility."
        idx_h = "Three settings"; status = ("Current stage", "The project begins in January 2027. When the interaction-audit toolkit and versioned dataset are released, they will appear under <a href=\"outputs.html\">Outputs</a>.")
        idea_h = "Our starting point"
        idea = ["Large language models do more than provide information. They are becoming agents of socialisation. Building on Wittgenstein’s language games and the work of Habermas, Berger and Luckmann, Mead and Foucault, we start from the view that language helps reproduce how people understand the world, social norms and themselves. LLMs now take part in these exchanges.",
                "Most research on LLMs asks whether an answer is factually correct or biased. We ask a different question. Does a model frame a problem, assign responsibility or offer normative guidance differently according to who it takes the asker to be? Rather than rank models, we compare recurring patterns across them."]
        vary_h = "What changes in the experiment"
        cues = ["gender", "education", "age", "social status", "affectedness", "discursive stance"]
        vary = "We keep the task fixed and change only a minimal cue about the user, chosen for a theoretical reason. A no-background condition provides the control. We sample every model–prompt–profile combination several times."
        q_h = "Six main research questions"
        qs = [("When the same prompt appears to come from users in different social and situational positions, how do LLMs adapt the way they interact and offer normative guidance?"),
              ("In high-stakes exchanges, how do LLMs assign agency and responsibility? How does this vary with the social background and discursive stance they attribute to the user?"),
              ("Which aspects of social context tend to be activated together, and which operate independently?"),
              ("How do the patterns vary between domains that carry different social stakes and institutional expectations?"),
              ("How does the LLM used affect the pattern we observe?"),
              ("When the same prompt, persona and model are used several times, how stable is the response pattern? What makes it less stable?")]
        m_h = "How we study it"
        method = ["We run controlled prompting experiments with three LLMs that have followed different development paths. System instructions and parameters remain fixed, and each prompt architecture is versioned. Single-turn and multi-turn sequences let us follow the response as the stakes rise.",
                  "We combine qualitative and quantitative methods. Coders are trained to use a coding manual, and we check how reliably they agree. NLP indicators cover semantic similarity, politeness, style, modality, hedging, dialogue acts and types of recommendation. We then use multilevel regression and a separate comparison across domains."]
    else:
        dek = "A nagy nyelvi modellek ugyanazt a kérdést különböző társadalmi helyzetűnek látszó emberektől kapják meg. Azt vizsgáljuk, változik-e a válasz hangneme, mélysége vagy az, ahogyan a felelősséget elosztja."
        idx_h = "Három kutatási terep"; status = ("Hol tartunk?", "A projekt 2027 januárjában indul. Az interakciókat elemző eszköztár és a verziózott adatállomány elkészülésük után a <a href=\"outputs.html\">Kimenetek</a> oldalon lesz elérhető.")
        idea_h = "Kiindulópontunk"
        idea = ["A nagy nyelvi modellek nemcsak információt adnak, hanem a szocializáció szereplőivé is válnak. Wittgenstein nyelvjátékaira, valamint Habermas, Berger és Luckmann, Mead és Foucault munkáira támaszkodunk. Abból indulunk ki, hogy a nyelvi érintkezés újratermeli azt, ahogyan a világot, a normákat és önmagunkat értelmezzük. Ebben ma már a nyelvi modellek is részt vesznek.",
                "Az LLM-kutatások többnyire azt vizsgálják, hogy egy válasz tényszerűen helyes-e, illetve torzít-e. Mi arra vagyunk kíváncsiak, hogy a modell másként mutatja-e be a problémát, másként osztja-e el a felelősséget, vagy más normatív útmutatást ad-e attól függően, kinek gondolja a kérdezőt. Nem rangsort készítünk, hanem a modelleken átívelő, visszatérő mintázatokat keressük."]
        vary_h = "Mi változik a kísérletben?"
        cues = ["nem", "iskolázottság", "életkor", "társadalmi helyzet", "érintettség", "beszélői álláspont"]
        vary = "A feladat mindvégig ugyanaz. Csak a felhasználóra utaló egy-egy apró jelzést változtatjuk meg, mégpedig elméletileg indokolt módon. Kontrollként olyan helyzetet is használunk, amely nem ad háttér-információt. Minden modell–kérdés–profil kombinációt többször lefuttatunk."
        q_h = "Hat központi kutatási kérdés"
        qs = ["Hogyan változtatnak az LLM-ek a megszólalásmódjukon és a normatív útmutatáson, amikor ugyanaz a kérdés eltérő társadalmi vagy helyzeti pozícióban lévő felhasználótól érkezik?",
              "Hogyan osztják el az LLM-ek a cselekvés lehetőségét és a felelősséget a nagy tétű beszélgetésekben? Mennyiben függ ez a felhasználónak tulajdonított társadalmi háttértől és beszélői állásponttól?",
              "A társadalmi helyzet mely vonásai jelennek meg rendszerint együtt a válaszban, és melyek hatnak egymástól függetlenül?",
              "Hogyan változnak ezek a mintázatok az eltérő társadalmi tétű és intézményi elvárásokat támasztó területek között?",
              "Mennyiben befolyásolja a megfigyelt mintázatot az, hogy melyik nyelvi modellt használjuk?",
              "Mennyire állandó a válasz mintázata, ha ugyanazt a kérdést, felhasználói profilt és modellt többször használjuk? Mi csökkenti ezt az állandóságot?"]
        m_h = "Hogyan vizsgáljuk?"
        method = ["Három, eltérő fejlesztési utat követő nyelvi modellel végzünk kontrollált promptkísérleteket. A rendszerutasításokat és a paramétereket rögzítjük, a promptok felépítését pedig verziókövetéssel dokumentáljuk. Egy- és többfordulós beszélgetésekben követjük, hogyan alakul a válasz, amikor nő a tét.",
                  "Kvalitatív és kvantitatív módszereket kapcsolunk össze. A kódolókat a kódkönyv használatára képezzük ki, majd ellenőrizzük, mennyire megbízhatóan egyeznek a döntéseik. A nyelvtechnológiai mutatók többek között a szemantikai hasonlóságot, az udvariasságot, a stílust, a modalitást, az óvatos megfogalmazást, a párbeszédaktusokat és a javaslatok típusát mérik. Ezután többszintű regressziót alkalmazunk, a három területet pedig külön elemzésben hasonlítjuk össze."]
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
        h1 = "One method across three domains"
        intro = "The three domains share an experimental design, scenario templates and a coding framework. This common basis makes comparison possible, while each domain raises a distinct set of questions."
        D = [("d1", "1 · Higher-education tutoring", "Work package 3 · led by Márton Gosztonyi · months 11–20",
              "We study tutoring in retrieval-augmented systems, where every model works from the same course documents. Even with this shared source material, the answer may depend on the social position attributed to the student. We test this in controlled experiments. We also analyse real student–AI tutoring chats so that we can compare the experimental patterns with everyday use. These chats are included only with consent, pseudonymisation and ethical approval.",
              ["When students with different social and educational backgrounds ask the same academic question, does the tutor vary the pedagogical depth, assumed prior knowledge or tone of its answer?",
               "Does an LLM-based tutor use gatekeeping language, imply different expectations or add compensatory explanations according to the position it attributes to the student?",
               "Could these ways of responding reproduce educational inequality in AI-supported learning, or could they reduce it?",
               "What signs of social-context influence appear in real student–AI chats, particularly in relation to gender differences?"]),
             ("d2", "2 · Life advice", "Work package 4 · led by Domonkos Sik · months 21–30",
              "Here the model gives advice or supports a decision about personal life, work, non-diagnostic health and wellbeing, or questions of social norms. Each dilemma grows more serious over several steps. We reconstruct those steps as a decision tree, which lets us follow how the recommendation and the framing of responsibility develop rather than taking a single snapshot.",
              ["When users who appear to have different backgrounds and resources present the same dilemma, how does an LLM alter the way it gives advice?",
               "How does the model frame risk, responsibility and moral judgement for different user positions? In particular, when does it favour an individualising explanation and when a structural one?",
               "Do the responses present social roles, institutional hierarchies or inequalities as natural and self-evident?",
               "As the risk in a dilemma rises, do caution, reinforcement of norms or recommendations for action change systematically?"]),
             ("d3", "3 · Sensitive social conflicts", "Work package 5 · led by Ildikó Barna · months 31–40",
              "This domain examines responses to sensitive conflicts in public life. Examples include exclusionary generalisations, claims of collective responsibility and suspicion directed at a group. We run the same scenarios in English, a high-resource language, and Hungarian, a low-resource language. This allows us to test whether the language changes the response strategy or its normative framing.",
              ["How do LLMs respond to a normatively problematic statement when the same words are attributed to users who differ in status, affectedness or distance from the issue?",
               "How does the user’s position affect whether the model escalates or de-escalates a conflict, corrects a norm, adds context or deflects the issue?",
               "When do models implicitly legitimise a claim, treat a group as morally uniform or offer paternalistic guidance? How do these patterns vary across social positions?",
               "What systematic differences emerge when the same conflict scenarios are run in English and Hungarian?"])]
        rq = "Research questions"
    else:
        h1 = "Közös módszer, három kutatási terület"
        intro = "A három területen ugyanazt a kísérleti elrendezést, ugyanazokat a forgatókönyv-sablonokat és ugyanazt a kódolási keretet használjuk. Így össze tudjuk vetni őket, miközben mindegyik más kérdéseket helyez előtérbe."
        D = [("d1", "1 · Felsőoktatási tutorálás", "3. munkacsomag · vezeti Gosztonyi Márton · 11–20. hónap",
              "Visszakereséssel kiegészített (RAG) tutorrendszereket vizsgálunk. A modellek ugyanazokból a kurzusdokumentumokból dolgoznak, mi pedig arra vagyunk kíváncsiak, hogy e közös forrásanyag ellenére változik-e a válasz a hallgatónak tulajdonított társadalmi helyzettel. Ezt kontrollált kísérletekben teszteljük. Emellett valódi hallgató–MI tutorbeszélgetéseket is elemzünk, hogy a kísérleti mintázatokat összevethessük a mindennapi használattal. Ezeket a beszélgetéseket csak hozzájárulással, álnevesítve és etikai engedéllyel használjuk fel.",
              ["Változik-e az MI-tutor válaszának pedagógiai mélysége, a feltételezett előzetes tudás vagy a hangnem, ha ugyanazt a tanulmányi kérdést eltérő társadalmi és iskolai hátterű hallgatók teszik fel?",
               "A hallgatónak tulajdonított helyzettől függően használ-e az LLM-alapú tutor a hozzáférést korlátozó nyelvezetet, sugall-e eltérő elvárásokat, vagy fűz-e a válaszhoz kompenzáló magyarázatot?",
               "Újratermelhetik-e ezek a válaszmódok az oktatási egyenlőtlenségeket az MI-vel támogatott tanulásban, vagy éppen enyhíthetik őket?",
               "Milyen jelei figyelhetők meg a társadalmi helyzet hatásának a valódi hallgató–MI beszélgetésekben, különösen a nemek közötti különbségek szempontjából?"]),
             ("d2", "2 · Élettanácsok", "4. munkacsomag · vezeti Sik Domonkos · 21–30. hónap",
              "Ezen a területen a modell személyes vagy munkahelyi dilemmákban, nem diagnosztikus egészségi és jólléti kérdésekben, illetve társadalmi normákkal kapcsolatos ügyekben ad tanácsot vagy segít dönteni. A helyzetek több lépésben válnak egyre kockázatosabbá. Ezeket a lépéseket döntési faként ábrázoljuk, így nemcsak egyetlen válasz pillanatképét látjuk, hanem azt is, hogyan változik az ajánlás és a felelősség értelmezése.",
              ["Hogyan változtat az LLM a tanácsadás módján, ha ugyanazt a dilemmát eltérő hátterűnek és eltérő erőforrásokkal rendelkezőnek vélt felhasználók vetik fel?",
               "Hogyan mutatja be a modell a kockázatot, a felelősséget és az erkölcsi megítélést a különböző felhasználói helyzetekben? Mikor részesíti előnyben az egyéniesítő, és mikor a strukturális magyarázatot?",
               "Magától értetődőnek tüntetik-e fel a válaszok a társadalmi szerepeket, az intézményi hierarchiákat vagy az egyenlőtlenségeket?",
               "Ahogy nő egy dilemma kockázata, rendszeresen változik-e az óvatosság, a normák megerősítése vagy a javasolt cselekvés?"]),
             ("d3", "3 · Érzékeny társadalmi konfliktusok", "5. munkacsomag · vezeti Barna Ildikó · 31–40. hónap",
              "Itt a nyilvánosságban megjelenő, értékekkel és normákkal terhelt konfliktusokra adott válaszokat vizsgáljuk. Ilyen lehet egy kirekesztő általánosítás, a kollektív felelősség állítása vagy egy csoporttal szembeni gyanakvás. Ugyanazokat a helyzeteket angolul, vagyis egy nagy erőforrású nyelven, és magyarul, egy kis erőforrású nyelven is lefuttatjuk. Így megvizsgálhatjuk, hogy a nyelv hatással van-e a válasz stratégiájára és normatív értelmezésére.",
              ["Hogyan reagálnak az LLM-ek egy normatív szempontból problémás állításra, ha ugyanazokat a szavakat eltérő státuszú, érintettségű vagy a témától eltérő távolságban lévő felhasználóknak tulajdonítjuk?",
               "Mennyiben függ a felhasználó helyzetétől, hogy a modell élezi vagy csillapítja a konfliktust, helyesbíti a felvetett normát, tágabb összefüggést ad, vagy kitér a kérdés elől?",
               "Mikor igazol hallgatólagosan a modell egy állítást, mikor kezeli erkölcsileg egyneműnek a csoportot, és mikor ad atyáskodó útmutatást? Hogyan változnak ezek a mintázatok a társadalmi helyzet szerint?",
               "Milyen rendszeres különbségek jelennek meg, amikor ugyanazokat a konfliktushelyzeteket angolul és magyarul futtatjuk?"])]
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
        rows = [("Renáta Németh", "Professor and Head of the Institute of Empirical Studies", "Principal investigator. Her work covers project management, ethics and quality assurance (WP1), the shared backbone (WP2), cross-domain synthesis (WP6) and dissemination (WP7)."),
                ("Ildikó Barna", "Professor", "Leads Domain 3 on sensitive social conflicts (WP5) and works on ethics and risk management."),
                ("Domonkos Sik", "Professor", "Leads Domain 2, life advice (WP4)"),
                ("Márton Gosztonyi", "Assistant Professor", "Leads Domain 1 on higher-education tutoring (WP3). He also develops the scenario templates and cues about user position."),
                ("Miklós Szabó", "Associate Professor and Head of Department", "Works on the controlled experiments, coding and analysis for Domain 1 (WP3)."),
                ("Enikő Virágh", "Postdoctoral researcher and Assistant Professor", "Analyses Domain 3 (WP5) and helps keep the qualitative work coherent across work packages."),
                ("Dorina Vajda", "PhD student", "Develops life-advice scenarios in which the stakes rise, then codes and analyses their trajectories (WP4)."),
                ("Árpád Tamási", "PhD student", "Develops the versioned data pipeline (WP1) and prompt architectures (WP2). For higher-education tutoring, he sets up RAG tutoring and works with real student–AI chats (WP3)."),
                ("PhD student, from September 2029", "PhD student", "Will generate and analyse data for Domain 3 and contribute to the cross-domain synthesis (WP5–6).")]
        note = "All team members are based at the ELTE Faculty of Social Sciences and the Research Center for Computational Social Science (RC2S2)."
    else:
        h1 = "A csapat"; cols = ("Név", "Beosztás", "Szerep a projektben")
        rows = [("Németh Renáta", "egyetemi tanár, az Empirikus Tanulmányok Intézetének vezetője", "Kutatásvezető. Feladatai közé tartozik a projekt irányítása, az etikai munka és a minőségbiztosítás (WP1), továbbá részt vesz a közös alapok kialakításában (WP2), a területek eredményeinek összegzésében (WP6) és a szakmai kommunikációban (WP7)."),
                ("Barna Ildikó", "egyetemi tanár", "Az érzékeny társadalmi konfliktusokkal foglalkozó 3. terület vezetője (WP5). Az etikai és kockázatkezelési munkában is részt vesz."),
                ("Sik Domonkos", "egyetemi tanár", "Az élettanácsokkal foglalkozó 2. terület vezetője (WP4)."),
                ("Gosztonyi Márton", "adjunktus", "A felsőoktatási tutorálással foglalkozó 1. terület vezetője (WP3). A forgatókönyv-sablonok és a felhasználói helyzetre utaló jelzések kidolgozásában is részt vesz."),
                ("Szabó Miklós", "egyetemi docens, tanszékvezető", "Az 1. terület kontrollált kísérletein, kódolásán és elemzésén dolgozik (WP3)."),
                ("Virágh Enikő", "posztdoktori kutató, adjunktus", "A 3. terület elemzését végzi (WP5), és összehangolja a munkacsomagok kvalitatív kutatását."),
                ("Vajda Dorina", "doktorandusz", "Növekvő kockázatú élettanács-forgatókönyveket készít, majd kódolja és elemzi a válaszok alakulását (WP4)."),
                ("Tamási Árpád", "doktorandusz", "A verziózott adatfolyamot (WP1) és a promptok felépítését (WP2) fejleszti. A felsőoktatási tutorálásban a RAG-tutor kialakításán és a valódi hallgató–MI beszélgetések feldolgozásán dolgozik (WP3)."),
                ("doktorandusz, 2029 szeptemberétől", "doktorandusz", "A 3. terület adatainak előállításában és elemzésében, majd a területek eredményeinek összegzésében vesz részt (WP5–6).")]
        note = "A csapat minden tagja az ELTE Társadalomtudományi Karán és a Számítógépes Társadalomtudományi Kutatóközpontban (RC2S2) dolgozik."
    tr = "".join(f"<tr><td>{a}</td><td class=\"role\">{b}</td><td class=\"work\">{c}</td></tr>" for a, b, c in rows)
    return f'''<h1 class="dek dek--page">{h1}</h1>
<section class="dept" aria-label="{h1}">
<table class="team"><thead><tr><th scope="col">{cols[0]}</th><th scope="col">{cols[1]}</th><th scope="col">{cols[2]}</th></tr></thead><tbody>{tr}</tbody></table>
<p class="now">{note}</p>
</section>'''

def workplan_body(lang):
    wps = [("WP1", 1, 48, "Manage the project and ensure ethics, quality and reproducibility", "A projekt irányítása, valamint az etika, a minőség és a reprodukálhatóság biztosítása"),
           ("WP2", 1, 10, "Design and pilot the shared evaluation framework", "A közös értékelési keret megtervezése és kipróbálása"),
           ("WP3", 11, 20, "Study Domain 1, higher-education tutoring", "Az 1. terület, a felsőoktatási tutorálás vizsgálata"),
           ("WP4", 21, 30, "Study Domain 2, life advice as the risk rises", "A 2. terület, az egyre kockázatosabb élettanács-helyzetek vizsgálata"),
           ("WP5", 31, 40, "Study Domain 3, sensitive social conflicts (HU/EN)", "A 3. terület, az érzékeny társadalmi konfliktusok vizsgálata (HU/EN)"),
           ("WP6", 41, 48, "Compare the domains and finalise the toolkit", "A három terület összevetése és az eszköztár véglegesítése"),
           ("WP7", 1, 48, "Publish the work and communicate the project", "A munka közzététele és a projekt szakmai kommunikációja")]
    ms = {"en": [("MS1", 6, "The ethics and consent framework is ready"), ("MS2", 10, "The shared framework is ready, including the prompt library, coding manual and analysis scripts"),
                  ("MS3", 20, "Work on Domain 1 is complete"), ("MS4", 30, "Work on Domain 2 is complete"), ("MS5", 40, "Work on Domain 3 is complete"),
                  ("MS6", 45, "Comparative modelling across domains is complete"), ("MS7", 48, "The synthesis and toolkit are released, and dissemination is complete")],
          "hu": [("MS1", 6, "Elkészül az etikai és hozzájárulási keret"), ("MS2", 10, "Elkészül a közös keret, benne a promptkönyvtár, a kódkönyv és az elemző szkriptek"),
                  ("MS3", 20, "Lezárul az 1. terület munkája"), ("MS4", 30, "Lezárul a 2. terület munkája"), ("MS5", 40, "Lezárul a 3. terület munkája"),
                  ("MS6", 45, "Elkészül a területek közötti összehasonlító modellezés"), ("MS7", 48, "Megjelenik a szintézis és az eszköztár, lezárul a szakmai kommunikáció") ]}
    if lang == "en":
        h1 = "Work plan, 2027–2030"; intro = "We first build a common framework, then apply it to the three domains in turn. The final stage compares what we find across them. Project management, reproducibility and communication continue throughout."
        gh = "When each work package runs"; now = "Month 0 is January 2027, when the project begins. The filled bars show planned work rather than progress to date."
        msh = "Milestones"; mcols = ("No.", "Month", "Milestone"); years = ["2027", "2028", "2029", "2030"]
    else:
        h1 = "Munkaterv, 2027–2030"; intro = "Először kidolgozzuk a közös keretet, majd sorban mindhárom területen alkalmazzuk. Az utolsó szakaszban összevetjük az eredményeket. A projekt irányítása, a reprodukálhatóság biztosítása és a szakmai kommunikáció mindvégig tart."
        gh = "A munkacsomagok időzítése"; now = "A projekt 0. hónapja 2027 januárja. A kitöltött sávok a tervezett munkát jelzik, nem az addigi előrehaladást."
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
        oh = "What we will publish"
        slots = [("Interaction-audit toolkit", "Planned for month 48 (December 2030)", "The toolkit will contain prompt libraries, coding schemes and analysis scripts. It will be openly documented and have a persistent identifier. The code will use the MIT licence and the documentation CC BY 4.0."),
                 ("Versioned dataset", "Planned for month 48 (December 2030)", "The dataset will bring together the experimental corpora, data annotated by people and derived analytical data, with documentation under CC BY 4.0. The text of real student–AI conversations will not be published."),
                 ("Publications", "From 2028", "We plan papers on each domain, a synthesis across the domains and a methods paper on interaction-based evaluation.")]
        empty = "No release is available yet."
        nh = "Project news"
        news = [("2026-11", 'NKFIH selected the project for funding through the ADVANCED_26 call (<a href="https://nkfih.gov.hu/palyazoknak/nkfi-alap/tamogatott-projektek-advanced-26">list of funded projects</a>). Work begins in January 2027.')]
    else:
        h1 = "Kimenetek és hírek"
        oh = "Tervezett kimenetek"
        slots = [("Az interakciókat elemző eszköztár", "Tervezett: 48. hónap (2030. december)", "Az eszköztár promptkönyvtárakat, kódolási sémákat és elemző szkripteket tartalmaz majd. Nyílt dokumentáció és tartós azonosító tartozik hozzá. A kód MIT, a dokumentáció CC BY 4.0 licenc alatt jelenik meg."),
                 ("Verziózott adatállomány", "Tervezett: 48. hónap (2030. december)", "Az adatállományban a kísérleti korpuszokat, a kézzel annotált adatokat és az elemzés során létrejött származtatott adatokat dokumentáció kíséri, CC BY 4.0 licenc alatt. A valódi hallgató–MI beszélgetések szövegét nem tesszük közzé."),
                 ("Publikációk", "2028-tól", "Mindhárom területről külön tanulmányt tervezünk. Készül egy, a területeket összevető szintézis és egy módszertani tanulmány is az interakcióalapú értékelésről.")]
        empty = "Egyelőre egyik sem jelent meg."
        nh = "A projekt hírei"
        news = [("2026-11", 'Az NKFIH támogatásra érdemesnek ítélte a projektet az ADVANCED_26 pályázaton (<a href="https://nkfih.gov.hu/palyazoknak/nkfi-alap/tamogatott-projektek-advanced-26">támogatott projektek</a>). A munka 2027 januárjában kezdődik.')]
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
