"""India & Me: Little Explorers (ages 2-6). One cohesive template per state."""
import json, random, html
from data import S
from data_little import FACTS, PLAY
from icons import color, line
from scenes import SCENES, scene_svg, india_scene
import gen
from gen import mitthu, art_line, bird_art, shape_art, page, pnum, TRICOLOUR, doc

E = html.escape
THEMES = [("#FFDDBF", "#C8642E"), ("#D6E8D2", "#4E8A47"), ("#F6D6CF", "#B44E45"), ("#F5E3B0", "#A7790A"),
          ("#D3E6E0", "#3B7F6E"), ("#F1D9E6", "#9C4C78"), ("#EEDFCB", "#8E6234"), ("#DCE3EC", "#4E6C8C")]
INDIA = json.load(open(__file__.replace("little.py", "india_svg.json")))
COUNT_POOL = sorted({s["count"] for s in S})


def tag(text, emoji=""):
    return f'<div class="lbl">{text}</div>'


def jumble(cap, seed):
    w = cap.upper()
    r = random.Random(seed)
    letters = list(w)
    while True:
        r.shuffle(letters)
        if "".join(letters) != w or len(w) < 2: break
    u = max(7.2, min(10.5, 118 / len(w) - 1.8))
    tiles = "".join(f'<span style="transform:rotate({r.choice([-8, -4, 0, 5, 9])}deg)">{c}</span>' for c in letters)
    blanks = "".join(f'<b>{c}</b>' if i % 2 == 0 else '<b class="bl"></b>' for i, c in enumerate(w))
    return f'<div class="tiles" style="--u:{u:.2f}mm">{tiles}</div><div class="slots" style="--u:{u:.2f}mm">{blanks}</div>'


WAVE = ('<svg class="wave" viewBox="0 0 210 14" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M0 8 C25 0 45 14 70 7 S115 0 140 7 S185 14 210 5 L210 14 L0 14 Z" fill="var(--paper)"/></svg>')


def state_page(s, i, n):
    bg, ac = THEMES[i % len(THEMES)]
    emoji, theme, _ = SCENES[s["name"]]
    animal = "red-panda" if s["name"] == "Sikkim" else s["animal_icon"]
    facts = "".join(f'<li>{E(f)}</li>' for f in FACTS[s["name"]])
    cap_note = '<div class="mapnote">Chandigarh sits just outside the state</div>' if s["cap"] == "Chandigarh" else ""
    body = f'''
<div class="hero"><div class="sky"><h1>{E(s["name"])}</h1><p class="theme">{E(theme)}</p></div>{scene_svg(s["name"])}{WAVE}</div>
<div class="paper">
 <div class="pair">
  <figure><div class="blob b1">{art_line(animal, "lt-art")}</div><figcaption><span class="lbl">State animal</span>{E(s["animal"])}</figcaption></figure>
  <figure><div class="blob b2">{bird_art(s, "lt-art")}</div><figcaption><span class="lbl">State bird</span>{E(s["bird"])}</figcaption></figure>
 </div>
 <div class="capital">
  <div class="capleft"><span class="lbl">Capital city</span><p class="hint">The letters got mixed up! Fill in the gaps.</p>{jumble(s["cap"], s["name"])}</div>
  <div class="capmap">{shape_art(s)}{cap_note}</div>
 </div>
 <div class="facts">{mitthu("lt-m")}<div class="bubble2"><div class="ft">Mitthu says…</div><ul>{facts}</ul><div class="play"><b>Let’s play!</b> {E(PLAY[s["name"]])}</div></div></div>
</div>
{pnum(n)}'''
    return f'<section class="page lt st" style="--bg:{bg};--ac:{ac}">{body}</section>'


def mini_hero(title, sub, scene=True):
    sc = india_scene() if scene else ""
    return f'<div class="hero shorthero"><div class="sky"><h1>{title}</h1><p class="theme">{sub}</p></div>{sc}{WAVE}</div>'


def lt_page(inner, bg="#FFF6E5", ac="#E07A2F", cls=""):
    return f'<section class="page lt {cls}" style="--bg:{bg};--ac:{ac}">{inner}</section>'


def cover():
    return f'''<section class="page lt st cv2" style="--bg:#FFE7C2;--ac:#E07A2F">
<div class="cv-sky"><div class="cv-ttl"><span class="i">India</span><span class="a">&amp;</span><span class="m">Me</span></div>
<p class="cv-s">Little Explorers</p><p class="cv-age2">For ages 2 to 6</p></div>
<div class="cv-bird">{mitthu("big", wave=True)}</div>
<div class="cv-land">{india_scene()}</div>
<div class="cv-foot">A colouring and puzzle book about all 28 states of India</div>
</section>'''


def hello(n):
    return lt_page(f'''{mini_hero("Namaste!", "Meet your guide")}<div class="paper"><div class="hello">
<div class="h-m">{mitthu("big", wave=True)}</div>
<div class="h-bub"><p>Hi! I’m <b>Mitthu</b>, a little green parakeet. I love flying all over India, and I want to show you my favourite places.</p></div>
<div class="h-body">
<p>India is a big country made of <b>28 states</b>. Each one has its own animals, birds, food and festivals.</p>
<p>Want to come with me? Turn the page and let’s go!</p>
<h3>On every page you can…</h3>
<ul class="howto">
<li><span class="dot"></span>Colour the state animal and the state bird.</li>
<li><span class="dot"></span>Fill in the missing letters of the capital city.</li>
<li><span class="dot"></span>Do my “Let’s play!” action.</li>
<li><span class="dot"></span>Listen to my fun facts, then colour a star in your passport.</li>
</ul>
<p class="grownup">For grown-ups: read Mitthu’s facts aloud and do the “Let’s play!” action together. The capital city puzzle is for older children, and the answers are at the back. India has 28 states and 8 union territories; this book visits the 28 states.</p>
</div></div></div>{pnum(n)}''', "#E6F5EA", "#3B8E4A", "st")


def india_map(n):
    paths = "".join(f'<path d="{p["d"]}"/>' for p in INDIA["paths"])
    return lt_page(f'''{mini_hero("This is India!", "Find your state on the map")}<div class="paper">
<div class="card mapcard"><svg class="india" viewBox="-6 -6 {INDIA["w"]+12} {INDIA["h"]+12}" xmlns="http://www.w3.org/2000/svg">
<g fill="#fff" stroke="#2b2d42" stroke-width="1.6" stroke-linejoin="round" vector-effect="non-scaling-stroke">{paths}</g></svg></div>
<div class="row2 short">
 <div class="card">{tag("Find your home", "🏠")}<p class="big-p">Ask a grown-up to show you the state you live in. Colour it in your favourite colour!</p></div>
 <div class="card">{tag("I live in", "✏️")}<div class="writeline"></div><div class="writeline"></div></div>
</div></div>{pnum(n)}''', "#FFDDBF", "#C8642E", "st")


def india_symbols(n):
    syms = [("tiger", "Tiger", "national animal"), ("peacock", "Peacock", "national bird"),
            ("lotus", "Lotus", "national flower"), ("mango", "Mango", "national fruit")]
    cards = "".join(f'<div class="card sym">{art_line(i, "sym-art")}<div class="nm">{a}</div><div class="sub">{b}</div></div>' for i, a, b in syms)
    return lt_page(f'''{mini_hero("Colours of India", "The flag and four special symbols")}<div class="paper">
<div class="card flagcard">{tag("Colour the flag", "🖍️")}<div class="flagwrap">{TRICOLOUR}</div>
<p class="big-p center">Orange on top, white in the middle, green at the bottom.<br>The blue wheel has 24 spokes. Can you count them?</p></div>
<div class="symgrid">{cards}</div></div>{pnum(n)}''', "#FFF0B3", "#B58600", "st")


def india_hello(n):
    hellos = [("Namaste", "Hindi"), ("Vanakkam", "Tamil"), ("Nomoshkar", "Bengali"), ("Sat Sri Akal", "Punjabi"),
              ("Kem cho", "Gujarati"), ("Namaskara", "Kannada"), ("Namaskaram", "Malayalam"), ("Julley", "Ladakhi")]
    bubbles = "".join(f'<div class="hb"><div class="hw">{w}</div><div class="hl">{l}</div></div>' for w, l in hellos)
    return lt_page(f'''{mini_hero("Say hello!", "Eight ways to say hello")}<div class="paper">
<div class="card">{tag("Hello, hello, hello", "👋")}<p class="big-p">People in India speak lots of languages. Here’s how to say hello in some of them. Try saying them out loud!</p>
<div class="hgrid">{bubbles}</div></div>
<div class="card selfie">{tag("This is me!", "😊")}<div class="selfie-in"><div class="frame">Draw your face here</div>
<div class="selfie-r"><p class="big-p">In my home we say hello like this:</p><div class="writeline"></div><div class="writeline"></div></div></div></div>
</div>{pnum(n)}''', "#FFDCE5", "#C9476F", "st")


def answers(n):
    rows = "".join(f'<div class="ak"><b>{E(s["name"])}</b><span>{E(s["cap"])}</span></div>' for s in S)
    return lt_page(f'''<header class="lt-head"><h1>Answers</h1><div class="theme">For grown-ups</div></header>
<div class="card akcard"><div class="akhead"><b>State</b><span>Capital city</span></div>{rows}</div>{pnum(n)}''', "#FFDDBF", "#C8642E")


def build():
    P = [cover(), gen.belongs(2), hello(3), india_map(4), india_symbols(5), india_hello(6)]
    for i, s in enumerate(S):
        P.append(state_page(s, i, len(P) + 1))
    P += [gen.passport(len(P) + 1, "My Explorer Passport", "Colour a star each time you finish a state!"),
          answers(len(P) + 2), gen.certificate(len(P) + 3, "LITTLE EXPLORER"), gen.backpage(len(P) + 4)]
    P = [p.replace('<section class="page ', '<section class="page lt ', 1) if ' lt ' not in p[:60] else p for p in P]
    css_extra = open(__file__.replace("little.py", "little.css")).read()
    open("book_a.html", "w").write(doc(P, "India & Me — Little Explorers (2–6)").replace("</style>", css_extra + "</style>", 1))


if __name__ == "__main__":
    build()
