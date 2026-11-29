import random, html, sys
from data import S, PALETTE
from icons import line, color
import json
from birds import CUSTOM
SHAPES = json.load(open(__file__.replace("gen.py", "states_svg.json")))
BIRD = {"Andhra Pradesh": "parrot", "Arunachal Pradesh": "hornbill", "Assam": "duck", "Bihar": "bird", "Chhattisgarh": "black-bird",
        "Goa": "bird", "Gujarat": "flamingo", "Haryana": "francolin", "Himachal Pradesh": "tragopan", "Jharkhand": "black-bird",
        "Karnataka": "bird", "Kerala": "hornbill", "Madhya Pradesh": "flycatcher", "Maharashtra": "dove", "Manipur": "pheasant-long",
        "Meghalaya": "black-bird", "Mizoram": "pheasant-long", "Nagaland": "tragopan", "Odisha": "bird", "Punjab": "eagle",
        "Rajasthan": "bustard", "Sikkim": "blood-pheasant", "Tamil Nadu": "dove", "Telangana": "bird", "Tripura": "dove",
        "Uttar Pradesh": "crane", "Uttarakhand": "monal", "West Bengal": "kingfisher"}

def bird_art(s, cls):
    b = BIRD[s["name"]]
    return CUSTOM[b](cls) if b in CUSTOM else color(b, cls + " outline")

def shape_art(s):
    m = SHAPES[s["name"]]
    return (f'<svg class="shape" viewBox="-6 -6 212 212" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="{m["d"]}" fill="#fff" stroke="#2b2d42" stroke-width="2.4" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
            f'<circle cx="{m["cx"]}" cy="{m["cy"]}" r="7" fill="#fff" stroke="#e63946" stroke-width="3"/>'
            f'<circle cx="{m["cx"]}" cy="{m["cy"]}" r="3.2" fill="#e63946"/></svg>')

E = html.escape

# ---------- custom art ----------
def mitthu(cls="mascot", wave=False):
    """Original mascot: Mitthu the rose-ringed parakeet."""
    return f'''<svg class="{cls}" viewBox="0 0 120 150" xmlns="http://www.w3.org/2000/svg">
<path d="M52 118 L40 148 L56 132 L60 150 L66 130 L78 146 L70 116 Z" fill="#2A9D5C" stroke="#1d6b3f" stroke-width="2" stroke-linejoin="round"/>
<ellipse cx="60" cy="92" rx="33" ry="36" fill="#3BB273" stroke="#1d6b3f" stroke-width="2.5"/>
<ellipse cx="60" cy="100" rx="19" ry="24" fill="#B7EFA5"/>
<path d="M30 80 Q20 105 40 120 Q44 100 42 84 Z" fill="#2A9D5C" stroke="#1d6b3f" stroke-width="2"/>
{'<path d="M90 78 Q112 60 108 42 Q100 58 86 66 Z" fill="#2A9D5C" stroke="#1d6b3f" stroke-width="2"/>' if wave else '<path d="M90 80 Q100 105 80 120 Q76 100 78 84 Z" fill="#2A9D5C" stroke="#1d6b3f" stroke-width="2"/>'}
<circle cx="60" cy="46" r="31" fill="#3BB273" stroke="#1d6b3f" stroke-width="2.5"/>
<path d="M33 60 Q60 80 87 60" fill="none" stroke="#E5508A" stroke-width="4" stroke-linecap="round"/>
<path d="M35 64 Q60 84 85 64" fill="none" stroke="#222" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="47" cy="42" r="9" fill="#fff" stroke="#1d6b3f" stroke-width="1.5"/><circle cx="73" cy="42" r="9" fill="#fff" stroke="#1d6b3f" stroke-width="1.5"/>
<circle cx="49" cy="43" r="5" fill="#222"/><circle cx="71" cy="43" r="5" fill="#222"/>
<circle cx="51" cy="41" r="1.8" fill="#fff"/><circle cx="73" cy="41" r="1.8" fill="#fff"/>
<circle cx="38" cy="55" r="4" fill="#FF9EB5" opacity=".8"/><circle cx="82" cy="55" r="4" fill="#FF9EB5" opacity=".8"/>
<path d="M52 50 Q60 44 68 50 Q70 62 60 66 Q63 58 58 55 Q54 56 52 50 Z" fill="#E63946" stroke="#9b1c27" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M50 124 l-4 8 M50 124 l2 9 M70 124 l-2 9 M70 124 l4 8" stroke="#F4A259" stroke-width="3" stroke-linecap="round"/>
<path d="M56 16 Q60 4 66 14 Q70 8 72 18" fill="none" stroke="#1d6b3f" stroke-width="2.5" stroke-linecap="round"/>
</svg>'''

RED_PANDA = '''<svg class="{cls}" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" fill="#fff" stroke="#2b2d42" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round">
<path d="M40 44 Q56 46 60 34 Q62 24 56 20 Q58 30 50 34 Q44 37 38 36"/>
<path d="M55.5 21.5 l-3 5 M58.6 26 l-5 3.5 M58.5 32 l-6 1 M55 38 l-5 -2"/>
<path d="M14 40 Q14 30 26 30 L40 30 Q46 31 46 40 L46 54 Q46 57 43 57 L41 57 L40 48 L36 48 L35 57 L32 57 Q30 52 30 47 L22 47 L21 57 L18 57 Q15 52 14 47 Z"/>
<path d="M8 12 Q6 4 13 6 L16 9 M30 9 L33 6 Q40 4 38 12"/>
<path d="M23 34 Q8 34 7 21 Q7 9 23 8 Q39 9 39 21 Q38 34 23 34 Z"/>
<path d="M12 22 Q13 16 18 18 Q17 24 12 22 Z M34 22 Q33 16 28 18 Q29 24 34 22 Z" fill="#000"/>
<path d="M13 13 Q16 11 19 14 M33 13 Q30 11 27 14" stroke-width="1.6"/>
<circle cx="16" cy="20.5" r="1.4" fill="#fff" stroke="none"/><circle cx="30" cy="20.5" r="1.4" fill="#fff" stroke="none"/>
<path d="M21 27 Q23 29 25 27 M23 26 v1.6"/><ellipse cx="23" cy="25.4" rx="1.8" ry="1.2" fill="#000"/>
</svg>'''

def art_line(name, cls="ic"):
    if name == "red-panda": return RED_PANDA.format(cls=cls)
    return color(name, cls + " outline")

TRICOLOUR = '''<svg class="flag" viewBox="0 0 300 200" xmlns="http://www.w3.org/2000/svg">
<rect x="2" y="2" width="296" height="196" fill="#fff" stroke="#222" stroke-width="3"/>
<line x1="2" y1="67" x2="298" y2="67" stroke="#222" stroke-width="2"/><line x1="2" y1="133" x2="298" y2="133" stroke="#222" stroke-width="2"/>
<circle cx="150" cy="100" r="27" fill="none" stroke="#1a3d8f" stroke-width="2.5"/>
<circle cx="150" cy="100" r="4" fill="#1a3d8f"/>
''' + ''.join(f'<line x1="150" y1="100" x2="{150+27*__import__("math").cos(i*3.14159265/12):.2f}" y2="{100+27*__import__("math").sin(i*3.14159265/12):.2f}" stroke="#1a3d8f" stroke-width="1.2"/>' for i in range(24)) + '''
<text x="150" y="42" text-anchor="middle" font-size="16" fill="#bbb" font-family="Baloo 2">saffron</text>
<text x="150" y="182" text-anchor="middle" font-size="16" fill="#bbb" font-family="Baloo 2">green</text>
</svg>'''

def stars(n=5):
    return ''.join('<span class="starbox">☆</span>' for _ in range(n))

# ---------- puzzles ----------
def scramble_html(word, seed):
    r = random.Random(seed)
    letters = list(word.upper())
    cols = 6; rows = (len(letters) + cols - 1) // cols + 1
    cells = r.sample(range(cols * rows), len(letters))
    out = []
    for L, c in zip(letters, cells):
        x = (c % cols) * (100 / cols) + r.uniform(2, 7)
        y = (c // cols) * (100 / rows) + r.uniform(4, 14)
        rot = r.uniform(-25, 25)
        out.append(f'<span style="left:{x:.1f}%;top:{y:.1f}%;transform:rotate({rot:.0f}deg)">{L}</span>')
    return ''.join(out)

def blanks(word):
    w = word.upper(); n = len(w)
    show = {0} | {i for i in range(n) if i % 3 == 2}
    return ''.join(f'<b>{c}</b>' if i in show else '<b class="bl"></b>' for i, c in enumerate(w))

def wordsearch(words, seed, size=11):
    r = random.Random(seed)
    for attempt in range(500):
        g = [[None] * size for _ in range(size)]; pos = {}
        ok = True
        for w in sorted(words, key=len, reverse=True):
            placed = False
            for _ in range(400):
                d = r.choice([(0, 1), (1, 0), (1, 1)])
                rr = r.randrange(size - (len(w) - 1) * d[0]) if d[0] else r.randrange(size)
                cc = r.randrange(size - (len(w) - 1) * d[1]) if d[1] else r.randrange(size)
                cells = [(rr + i * d[0], cc + i * d[1]) for i in range(len(w))]
                if all(g[a][b] in (None, w[i]) for i, (a, b) in enumerate(cells)):
                    for i, (a, b) in enumerate(cells): g[a][b] = w[i]
                    pos[w] = cells; placed = True; break
            if not placed: ok = False; break
        if ok: break
    for a in range(size):
        for b in range(size):
            if g[a][b] is None: g[a][b] = r.choice("ABCDEFGHIJKLMNOPRSTUVWY")
    return g, pos

def ws_table(g, hl=None, cls="ws"):
    hl = hl or set()
    return f'<table class="{cls}">' + ''.join('<tr>' + ''.join(
        f'<td class="{"h" if (a, b) in hl else ""}">{g[a][b]}</td>' for b in range(len(g))) + '</tr>' for a in range(len(g))) + '</table>'

def quiz_shuffled(q, seed):
    r = random.Random(seed); out = []
    for qi, (question, opts, ans) in enumerate(q):
        idx = list(range(3)); r.shuffle(idx)
        new = [opts[i] for i in idx]; out.append((question, new, idx.index(ans)))
    return out

# ---------- page shells ----------
def page(inner, bg="#fff", cls=""):
    return f'<section class="page {cls}" style="--bg:{bg}">{inner}</section>'

def pnum(n): return f'<div class="pnum">{n}</div>'

def bubble(text, cls=""):
    return f'<div class="say {cls}">{mitthu("mini")}<div class="bubble">{text}</div></div>'

def cover(title, sub, age, accent):
    icons = ''.join(color(n, "cv") for n in ["peacock", "elephant", "tiger", "camel", "kite", "diya-lamp", "mango", "lotus", "rhinoceros", "hindu-temple", "dumpling", "coconut"])
    return page(f'''
<div class="cover">
  <div class="cv-icons">{icons}</div>
  <div class="cv-title"><span class="t1">India</span><span class="amp">&amp;</span><span class="t2">Me</span></div>
  <div class="cv-sub">{sub}</div>
  <div class="cv-age" style="background:{accent}">Ages {age}</div>
  <div class="cv-mascot">{mitthu("big", wave=True)}</div>
  <div class="cv-tag">Explore all 28 states of India — animals, food, festivals, history &amp; more!</div>
</div>''', "#FFF4E0", "coverpage")

def belongs(n):
    return page(f'''<div class="belong"><div class="cv-title small"><span class="t1">India</span><span class="amp">&amp;</span><span class="t2">Me</span></div>
<div class="bcard"><div class="blabel">This book belongs to</div><div class="bline"></div><div class="blabel s">I live in the state of</div><div class="bline"></div>
<div class="blabel s">My photo or drawing</div><div class="photo"></div></div></div>{pnum(n)}''', "#E8F0FF")

def hello(n, age_text, how):
    return page(f'''<div class="hello"><div class="h-m">{mitthu("big", wave=True)}</div>
<div class="h-bub"><h2>Namaste, my friend!</h2><p>I’m <b>Mitthu</b> the parakeet.</p></div>
<div class="h-body"><p>Did you know that India has <b>28 states</b>? Each one has its own language, food, festivals, animals and stories.</p>
<p>Come and fly with me across India! {age_text}</p>
<h3>How to play</h3><ul>{''.join(f"<li>{h}</li>" for h in how)}</ul>
<p class="fun">Have fun, explorer! ✨</p></div></div>{pnum(n)}''', "#E9F7EF")

def passport(n, title="My Explorer Passport", hint="Colour a star each time you finish a state!"):
    cells = ''.join(f'<div class="pp"><span class="ppn">{E(s["name"])}</span><span class="ppst">☆</span></div>' for s in S)
    return page(f'<h1 class="sec">{title}</h1><p class="center">{hint}</p><div class="ppgrid">{cells}</div>{pnum(n)}', "#FFF0F6")

def india_page(n, kids):
    syms = [("tiger", "National animal", "Tiger"), ("peacock", "National bird", "Peacock"),
            ("lotus", "National flower", "Lotus"), ("mango", "National fruit", "Mango")]
    sy = ''.join(f'<div class="sym">{art_line(i, "symic")}<div class="syml">{a}</div><div class="symn">{b}</div></div>' for i, a, b in syms)
    extra = {"a": "Colour the flag of India: saffron on top, white in the middle, green at the bottom!",
             "b": "Colour the flag and the national symbols of India. Can you name the colours of the flag?",
             "c": "Colour the flag. The wheel in the middle is the Ashoka Chakra — it has 24 spokes. Count them!"}[kids]
    return page(f'''<h1 class="sec">My India</h1><p class="center">{extra}</p>
<div class="flagwrap">{TRICOLOUR}</div><div class="syms">{sy}</div>
{bubble("All 28 states together make one big family — <b>India</b>! 🇮🇳", "wide")}{pnum(n)}''', "#FFF4E0")

def certificate(n, level):
    return page(f'''<div class="cert"><div class="cert-in">
<div class="cert-m">{mitthu("big", wave=True)}</div>
<h1>Certificate</h1><h2>of Super Exploring</h2>
<p>This is to certify that</p><div class="bline wide"></div>
<p>has explored all <b>28 states of India</b><br>and is now an official</p>
<div class="lvl">{level}</div>
<div class="sig"><div><div class="bline"></div>Date</div><div><div class="bline"></div>Signed</div></div>
</div></div>{pnum(n)}''', "#FFE8A3")

def backpage(n):
    return page(f'''<div class="back"><div class="cv-title small"><span class="t1">India</span><span class="amp">&amp;</span><span class="t2">Me</span></div>
<p class="center big">Three books, one big adventure:</p>
<div class="series"><div><b>Little Explorers</b><br>Ages 2–6</div><div><b>Junior Explorers</b><br>Ages 5–8</div><div><b>Super Explorers</b><br>Ages 8–12</div></div>
<div class="back-m">{mitthu("big", wave=True)}</div>
<p class="center">Phir milenge, dost! See you again soon!</p>
<p class="credits">Illustrations include emoji artwork from Google Noto Emoji (Apache License 2.0) and Microsoft Fluent Emoji (MIT License). Mascot “Mitthu”, custom bird drawings and all text are original. State outlines are simplified from <i>India boundaries</i> by DataMeet India (CC BY 4.0), github.com/datameet/maps.<br>State facts are given for children and simplified; state symbols as officially listed by each state.</p>
</div>{pnum(n)}''', "#E9F7EF")

# ---------- state pages per age ----------
def page_a(s, i, n):  # 2-5
    bg = PALETTE[i % len(PALETTE)]
    cap_note = " (it sits just outside the state)" if s["cap"] == "Chandigarh" else ""
    return page(f'''
<div class="hdr"><div class="badge">{color(s["hero"], "bic")}</div><h1>{E(s["name"])}</h1></div>
<div class="a-main"><div class="colorme">{art_line(s["hero"], "big-line")}<div class="cap">Colour the <b>{E(s["hero_label"].lower())}</b>!</div></div></div>
<div class="a-row">
 <div class="panel"><div class="ptitle">🐦 Colour the state bird</div>{bird_art(s, "bird-line")}<div class="cap"><b>{E(s["bird"])}</b></div></div>
 <div class="panel"><div class="ptitle">🗺️ The shape of {E(s["name"])}</div>{shape_art(s)}<div class="cap"><span class="dotkey"></span> Capital: <b>{E(s["cap"])}</b>{cap_note}</div></div>
</div>
{bubble(E(s["tiny"]))}{pnum(n)}''', bg, "state a")

def page_b(s, i, n):  # 5-8
    bg = PALETTE[i % len(PALETTE)]
    animal = "red-panda" if s["name"] == "Sikkim" else s["animal_icon"]
    return page(f'''
<div class="hdr"><div class="badge">{color(s["hero"], "bic")}</div><h1>{E(s["name"])}</h1></div>
<div class="b-grid">
 <div class="panel scr"><div class="ptitle">🧩 Unscramble the capital city</div><div class="letters">{scramble_html(s["cap"], s["name"])}</div><div class="blanks">{blanks(s["cap"])}</div></div>
 <div class="panel ani"><div class="ptitle">🎨 Colour the state animal</div>{art_line(animal, "mid-line")}<div class="cap"><b>{E(s["animal"])}</b></div></div>
 <div class="panel ani"><div class="ptitle">🐦 Colour the state bird</div>{bird_art(s, "mid-line")}<div class="cap"><b>{E(s["bird"])}</b></div></div>
 <div class="panel fest"><div class="ptitle">😋 Yummy food</div><div class="festname">{E(s["food"])}</div><div class="ptitle">🎉 Big festival</div><div class="festname">{E(s["fest"])}</div><div class="ptitle">💃 Famous dance</div><div class="festname">{E(s["dance"])}</div><div class="ptitle">🗺️ Must-see place</div><div class="festname">{E(s["sight"])}</div></div>
</div>
{bubble("<b>Did you know?</b> " + E(s["fact"]), "wide")}{pnum(n)}''', bg, "state b")

def page_c(s, i, n, ws, q):  # 8-12
    bg = PALETTE[i % len(PALETTE)]
    g, _ = ws
    facts = [("Capital", s["cap"]), ("Language", s["lang"]), ("State animal", s["animal"]), ("State bird", s["bird"]),
             ("Dance", s["dance"]), ("Food", s["food"]), ("Festival", s["fest"]), ("Must-see", s["sight"])]
    ff = ''.join(f'<tr><th>{a}</th><td>{E(b)}</td></tr>' for a, b in facts)
    words = ''.join(f'<span>{w}</span>' for w in s["ws"])
    qz = ''.join(f'<div class="q"><div class="qq">{qi+1}. {E(qq)}</div>' + ''.join(
        f'<div class="opt"><span class="ob">{"abc"[oi]}</span>{E(o)}</div>' for oi, o in enumerate(opts)) + '</div>'
        for qi, (qq, opts, a) in enumerate(q))
    return page(f'''
<div class="hdr"><div class="badge">{color(s["hero"], "bic")}</div><h1>{E(s["name"])}</h1><div class="capchip">Capital: {E(s["cap"])}</div></div>
<div class="c-top">
 <div class="panel ff"><div class="ptitle">📋 Fact file</div><table class="fft">{ff}</table></div>
 <div class="panel hist"><div class="ptitle">⏳ Time travel</div><p>{E(s["history"])}</p><div class="ptitle">💡 Did you know?</div><p>{E(s["fact"])}</p></div>
</div>
<div class="c-bot">
 <div class="panel wsp"><div class="ptitle">🔍 Word search</div>{ws_table(g)}<div class="wlist">{words}</div><div class="small">Words go across →, down ↓ or diagonally ↘</div></div>
 <div class="panel qz"><div class="ptitle">❓ Quick quiz</div>{qz}<div class="ptitle mt">✍️ If I visit {E(s["name"])}, I want to…</div><div class="lines"><div></div><div></div><div></div></div></div>
</div>{pnum(n)}''', bg, "state c")

# ---------- answer keys ----------
def answers_b(n):
    rows = ''.join(f'<div class="ak"><b>{E(s["name"])}</b> — {E(s["cap"])}</div>' for s in S)
    return page(f'<h1 class="sec">Answers: capital cities</h1><div class="akgrid">{rows}</div>{bubble("How many did you get right? Give yourself a big clap! 👏", "wide")}{pnum(n)}', "#E8F0FF")

def answers_c(pages_start, wsd, qd):
    out = []; per = 9
    for p0 in range(0, len(S), per):
        cells = []
        for s in S[p0:p0 + per]:
            g, pos = wsd[s["name"]]
            hl = set(c for cs in pos.values() for c in cs)
            ans = ', '.join(f'{qi+1}{"abc"[a]}' for qi, (_, _, a) in enumerate(qd[s["name"]]))
            cells.append(f'<div class="akc"><div class="akh">{E(s["name"])}</div>{ws_table(g, hl, "ws mini")}<div class="akq">Quiz: {ans}</div></div>')
        out.append(page(f'<h1 class="sec">Answers</h1><div class="akcgrid">{"".join(cells)}</div>{pnum(pages_start + len(out))}', "#E8F0FF"))
    return out

def capitals_list(n):
    rows = ''.join(f'<tr><td>{i+1}</td><td>{E(s["name"])}</td><td>{E(s["cap"])}</td><td>{E(s["lang"])}</td></tr>' for i, s in enumerate(S))
    return page(f'<h1 class="sec">States, capitals &amp; languages</h1><table class="caps"><tr><th>#</th><th>State</th><th>Capital</th><th>Main language(s)</th></tr>{rows}</table>{pnum(n)}', "#FFF4E0")

# ---------- assemble ----------
CSS = open(__file__.replace("gen.py", "style.css")).read()

def doc(pages, title):
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&family=Andika:wght@400;700&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>{"".join(pages)}</body></html>'''

def build():
    # Book A: 2-5
    P = [cover("India & Me", "Little Explorers · Colour &amp; Discover", "2–5", "#F4A259"), belongs(2),
         hello(3, "On every page you can colour animals and birds, and see the shape of each state.",
               ["Colour the big picture with your crayons.", "Colour the state bird.",
                "Find the dot on the state’s shape — that’s the capital city!", "Ask a grown-up to read what Mitthu says!"])]
    for i, s in enumerate(S): P.append(page_a(s, i, len(P) + 1))
    P += [india_page(len(P) + 1, "a"), passport(len(P) + 2), certificate(len(P) + 3, "LITTLE EXPLORER"), backpage(len(P) + 4)]
    open("book_a.html", "w").write(doc(P, "India & Me — Little Explorers (2–5)"))

    # Book B: 5-8
    P = [cover("India & Me", "Junior Explorers · Puzzles, Colouring & Fun Facts", "5–8", "#3BB273"), belongs(2),
         hello(3, "Unscramble the capital cities, colour the state animals and learn about food and festivals.",
               ["Unscramble the jumbled letters to find each state’s capital city.", "Colour the state animal.",
                "Colour the state bird and read about the food, festival and dance.", "Read Mitthu’s fun fact and colour a star in your passport!",
                "Stuck? Answers are at the back of the book."])]
    for i, s in enumerate(S): P.append(page_b(s, i, len(P) + 1))
    P += [india_page(len(P) + 1, "b"), capitals_list(len(P) + 2), answers_b(len(P) + 3), passport(len(P) + 4),
          certificate(len(P) + 5, "JUNIOR EXPLORER"), backpage(len(P) + 6)]
    open("book_b.html", "w").write(doc(P, "India & Me — Junior Explorers (5–8)"))

    # Book C: 8-12
    wsd = {s["name"]: wordsearch(s["ws"], "ws" + s["name"]) for s in S}
    qd = {s["name"]: quiz_shuffled(s["quiz"], "q" + s["name"]) for s in S}
    P = [cover("India & Me", "Super Explorers · History, Culture, Quizzes & Word Searches", "8–12", "#7B61FF"), belongs(2),
         hello(3, "Discover each state’s history, culture, food and wildlife — then test yourself!",
               ["Read the fact file and the ‘Time travel’ history story.", "Find the hidden words in the word search.",
                "Answer the quick quiz — the answers are hidden in the page!", "Write what you would love to do there.",
                "Check your answers at the back and colour a star in your passport."])]
    for i, s in enumerate(S): P.append(page_c(s, i, len(P) + 1, wsd[s["name"]], qd[s["name"]]))
    P += [india_page(len(P) + 1, "c"), capitals_list(len(P) + 2)]
    P += answers_c(len(P) + 1, wsd, qd)
    P += [passport(len(P) + 1), certificate(len(P) + 2, "SUPER EXPLORER"), backpage(len(P) + 3)]
    open("book_c.html", "w").write(doc(P, "India & Me — Super Explorers (8–12)"))

if __name__ == "__main__":
    build()
