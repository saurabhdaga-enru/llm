"""Colourable line-art theme scenes for each state (canvas 400 x 125). Original artwork,
plus Noto emoji rendered as outlines."""
from icons import _no

ST = 'stroke="#3b3355" stroke-opacity=".45" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"'

def emo(name, x, y, s):
    ic = _no['icons'][name]; w = ic.get('width', _no.get('width', 128)); h = ic.get('height', _no.get('height', 128))
    return f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="0 0 {w} {h}">{ic["body"]}</svg>'

FILL = {}
def g(body, x=0, y=0, s=1.0, flip=False, fill=None):
    sx = -s if flip else s
    f = fill or FILL.get(body, "#fff")
    return f'<g transform="translate({x} {y}) scale({sx} {s})"><g fill="{f}" {ST}>{body}</g></g>'

# ---- full-width backgrounds ----
LOW_HILLS = '<path d="M0 104 Q60 88 130 100 Q200 86 270 100 Q340 88 400 100 L400 125 L0 125 Z"/>'
HILLS = '<path d="M0 92 Q50 58 110 84 Q170 50 240 80 Q310 52 400 86 L400 125 L0 125 Z"/>'
FAR_HILLS = '<path d="M0 78 Q70 40 140 70 Q210 34 290 66 Q350 44 400 62 L400 125 L0 125 Z"/>'
GROUND = '<path d="M0 104 Q100 98 200 104 Q300 110 400 102 L400 125 L0 125 Z"/>'
WATER = ('<path d="M0 100 L400 100 L400 125 L0 125 Z"/>'
         '<path d="M10 108 q10 -5 20 0 t20 0 M90 114 q10 -5 20 0 t20 0 M180 108 q10 -5 20 0 t20 0 M270 115 q10 -5 20 0 t20 0 M340 107 q10 -5 20 0 t20 0" fill="none"/>')
SEA = ('<path d="M0 92 Q50 86 100 92 T200 92 T300 92 T400 92 L400 125 L0 125 Z"/>'
       '<path d="M20 104 q10 -5 20 0 t20 0 M120 110 q10 -5 20 0 t20 0 M240 104 q10 -5 20 0 t20 0 M330 112 q10 -5 20 0 t20 0" fill="none"/>')
SAND = '<path d="M0 108 Q120 98 220 106 Q320 112 400 104 L400 125 L0 125 Z"/>'
DUNES = '<path d="M0 98 Q60 72 130 96 Q200 66 280 94 Q340 74 400 92 L400 125 L0 125 Z"/><path d="M40 110 q30 -8 60 0 M220 114 q30 -8 60 0" fill="none"/>'
RIVER = '<path d="M150 125 Q200 100 260 96 Q330 92 400 84 L400 102 Q330 108 270 112 Q220 116 210 125 Z"/><path d="M280 102 q10 -4 20 0 M340 96 q10 -4 20 0" fill="none"/>'

# ---- custom objects (local coordinates) ----
WATERFALL = '''<path d="M0 100 L0 48 Q2 34 12 32 Q14 20 26 22 Q34 14 42 24 L44 100 Z"/><path d="M120 100 L120 44 Q118 30 108 30 Q104 18 92 20 Q84 14 78 24 L76 100 Z"/><path d="M12 32 Q16 40 24 40 M26 22 Q28 30 34 30 M108 30 Q102 38 96 38 M92 20 Q90 28 84 30 M6 60 Q16 58 20 66 M114 64 Q104 60 100 68" fill="none"/>
<path fill="#CDEEFB" d="M40 22 Q60 12 80 22 L80 88 L40 88 Z"/><path d="M48 26 Q46 56 50 84 M60 22 Q58 56 60 86 M72 26 Q74 56 70 84" fill="none"/>
<path fill="#fff" d="M30 96 Q34 84 46 88 Q52 78 62 86 Q72 78 78 88 Q90 84 92 96 Z"/>
<path d="M8 84 q8 -4 14 0 M98 82 q8 -4 14 0" fill="none"/>'''

ROOT_BRIDGE = '''<path d="M6 112 Q20 84 22 40 L38 40 Q40 84 54 112 Z"/><path d="M166 112 Q180 84 182 40 L198 40 Q200 84 214 112 Z"/>
<g transform="translate(-12 -2)"><path fill="#6DBE6A" d="M0 40 Q-6 20 14 16 Q18 0 38 4 Q52 -6 66 6 Q86 6 84 26 Q92 44 72 48 L12 48 Q-4 50 0 40 Z"/></g><g transform="translate(148 -2)"><path fill="#6DBE6A" d="M0 40 Q-6 20 14 16 Q18 0 38 4 Q52 -6 66 6 Q86 6 84 26 Q92 44 72 48 L12 48 Q-4 50 0 40 Z"/></g>
<path d="M14 112 Q4 108 0 112 M48 112 Q58 106 64 112 M172 112 Q160 106 156 112 M206 112 Q216 108 220 112" fill="none"/>
<path fill="#C08A5B" d="M38 70 Q110 104 182 70 L182 80 Q110 114 38 80 Z"/>
<path d="M36 50 Q110 84 184 50" fill="none"/><path d="M36 56 Q110 90 184 56" fill="none"/>
<path d="M56 62 L58 84 M76 70 L78 92 M96 76 L96 98 M116 78 L116 100 M136 76 L134 98 M156 70 L154 92 M170 62 L168 84" fill="none"/>
<path d="M60 92 q2 8 -2 14 M100 102 q3 6 0 12 M140 100 q-3 8 1 12" fill="none"/>'''

TEA = '''<path d="M0 30 Q15 10 30 30 Q45 10 60 30 Q75 10 90 30 Q105 10 120 30 Q135 10 150 30 Q165 10 180 30 L180 40 L0 40 Z"/>
<path d="M10 22 l4 -4 M40 20 l4 -4 M70 22 l4 -4 M100 20 l4 -4 M130 22 l4 -4 M160 20 l4 -4" fill="none"/>'''

FORT = '''<path d="M0 80 L0 30 L8 30 L8 22 L16 22 L16 30 L24 30 L24 22 L32 22 L32 30 L40 30 L40 40 L80 40 L80 30 L88 30 L88 22 L96 22 L96 30 L104 30 L104 22 L112 22 L112 30 L120 30 L120 80 Z"/>
<path d="M48 40 L48 34 L54 34 L54 40 M66 40 L66 34 L72 34 L72 40" fill="none"/>
<path fill="#8B5A2B" d="M48 80 L48 60 Q60 46 72 60 L72 80 Z"/><path d="M12 44 h12 v10 h-12 Z M96 44 h12 v10 h-12 Z"/>
<path fill="#E63946" d="M20 4 L20 22 M20 4 L32 8 L20 12" />'''

CHARMINAR = '''<path d="M14 110 L14 40 L86 40 L86 110 Z"/><path d="M34 110 L34 74 Q50 50 66 74 L66 110 Z"/>
<path d="M14 40 L86 40 L86 32 L14 32 Z"/><path d="M26 52 h10 v10 h-10 Z M64 52 h10 v10 h-10 Z"/>
<path d="M2 110 L2 16 L14 16 L14 110 Z"/><path d="M86 110 L86 16 L98 16 L98 110 Z"/>
<path d="M2 16 Q8 0 14 16 Z M86 16 Q92 0 98 16 Z"/><path d="M2 40 h12 M2 64 h12 M86 40 h12 M86 64 h12" fill="none"/>
<path d="M36 32 Q50 14 64 32 Z"/>'''

TAJ = '''<path d="M0 110 L150 110 L150 98 L0 98 Z"/>
<path d="M40 98 L40 56 L110 56 L110 98 Z"/><path d="M62 98 L62 74 Q75 58 88 74 L88 98 Z"/>
<path d="M46 66 Q52 58 58 66 L58 80 L46 80 Z M92 66 Q98 58 104 66 L104 80 L92 80 Z"/>
<path d="M54 56 Q50 30 75 22 Q100 30 96 56 Z"/><path d="M75 22 L75 10" fill="none"/><circle cx="75" cy="9" r="2"/>
<path d="M40 56 Q42 44 50 44 Q58 44 58 56 Z M92 56 Q92 44 100 44 Q108 44 110 56 Z"/>
<path d="M6 98 L8 40 L14 40 L16 98 Z M134 98 L136 40 L142 40 L144 98 Z"/>
<path d="M7 40 Q11 30 15 40 Z M135 40 Q139 30 143 40 Z"/><path d="M8 60 h7 M8 80 h8 M135 60 h7 M134 80 h8" fill="none"/>'''

PALACE = '''<path d="M0 70 L140 70 L140 76 L0 76 Z"/><path d="M10 70 L10 36 L130 36 L130 70 Z"/>
<path d="M26 70 L26 52 Q34 42 42 52 L42 70 Z M62 70 L62 50 Q70 40 78 50 L78 70 Z M98 70 L98 52 Q106 42 114 52 L114 70 Z"/>
<path d="M10 36 L130 36 L130 30 L10 30 Z"/>
<path d="M20 30 Q28 12 36 30 Z M56 30 Q70 4 84 30 Z M104 30 Q112 12 120 30 Z"/>
<path d="M2 70 L2 22 L10 22 L10 70 Z M130 70 L130 22 L138 22 L138 70 Z"/><path d="M2 22 Q6 12 10 22 Z M130 22 Q134 12 138 22 Z"/>'''

BAMBOO = '''<path d="M10 110 L10 0 L18 0 L18 110 Z"/><path d="M10 22 h8 M10 46 h8 M10 70 h8 M10 94 h8" fill="none"/>
<path d="M18 22 Q34 10 40 18 Q30 24 18 22 Z M10 46 Q-6 34 -12 42 Q-2 48 10 46 Z M18 70 Q34 58 40 66 Q30 72 18 70 Z"/>'''

MANGROVE = '''<path d="M28 80 L32 40 L40 40 L44 80 Z"/>
<path d="M30 70 Q16 74 8 96 M32 74 Q26 84 24 98 M42 74 Q50 84 52 98 M44 70 Q58 74 64 96" fill="none"/>
<g transform="translate(-6 -4)"><path fill="#4E9F5D" d="M0 40 Q-6 20 14 16 Q18 0 38 4 Q52 -6 66 6 Q86 6 84 26 Q92 44 72 48 L12 48 Q-4 50 0 40 Z"/></g>'''

FLAGC = ["#4D8FE0", "#FFFFFF", "#E5484D", "#4CB86B", "#FFD23F"]
def _flags():
    out = '<path d="M0 10 Q100 70 200 10" fill="none"/>'
    for k, x in enumerate(range(12, 196, 16)):
        t = x / 200; y = 10 + 60 * t * (1 - t)
        out += (f'<path fill="{FLAGC[k % 5]}" d="M{x-6} {y:.1f} L{x+6} {y:.1f} L{x} {y+14:.1f} Z"/>' if k % 2 else
                f'<path fill="{FLAGC[k % 5]}" d="M{x-5} {y:.1f} L{x+5} {y:.1f} L{x+5} {y+12:.1f} L{x-5} {y+12:.1f} Z"/>')
    return out
PRAYER_FLAGS = _flags()

PHUMDI = '''<ellipse cx="40" cy="20" rx="40" ry="10"/><path d="M10 16 l2 -8 l2 8 M24 12 l2 -9 l2 9 M44 12 l2 -10 l2 10 M60 14 l2 -8 l2 8" />'''

TEMPLE_GOPURAM = '''<path d="M0 100 L80 100 L80 90 L0 90 Z"/><path d="M8 90 L18 10 L62 10 L72 90 Z"/>
<path d="M12 70 h56 M14 50 h52 M16 30 h48" fill="none"/><path d="M30 90 L30 74 Q40 64 50 74 L50 90 Z"/>
<path d="M18 10 Q40 -6 62 10 Z"/><path d="M28 2 l0 -6 M40 -2 l0 -6 M52 2 l0 -6" fill="none"/>'''

DRUM = '''<path d="M0 10 L40 10 L36 40 L4 40 Z"/><ellipse cx="20" cy="10" rx="20" ry="5"/><path d="M4 12 L20 38 L36 12" fill="none"/>'''

SUNRISE = '''<path d="M0 40 Q0 0 40 0 Q80 0 80 40 Z"/><path d="M40 -8 L40 -20 M10 2 L2 -8 M70 2 L78 -8 M-4 24 L-16 20 M84 24 L96 20" fill="none"/>'''

DIYA = '''<path d="M0 10 Q20 26 40 10 Z"/><path fill="#FFC94A" d="M20 8 Q14 0 20 -10 Q26 0 20 8 Z"/>'''

WHEEL = '''<circle cx="30" cy="30" r="30"/><circle cx="30" cy="30" r="22"/><circle cx="30" cy="30" r="5"/>''' + ''.join(
    f'<path d="M30 30 L{30 + 22 * __import__("math").cos(a * 0.3927):.1f} {30 + 22 * __import__("math").sin(a * 0.3927):.1f}" fill="none"/>' for a in range(16))

BOAT = '''<path d="M0 10 Q50 30 100 10 Q96 22 80 26 L20 26 Q4 22 0 10 Z"/><path fill="#fff" d="M50 18 L50 -30 L80 12 Z"/>'''

def HB(x, y, sc, flip=False):
    from birds import hornbill
    import re as _re
    body = _re.search(r'<g [^>]*>(.*)</g></svg>', hornbill("x"), _re.S).group(1)
    return g(body, x, y, sc, flip, fill="#F6F1E7")

def _fills():
    FILL.update({HILLS: "#9DD48B", FAR_HILLS: "#C9EAB8", LOW_HILLS: "#A7DA94", GROUND: "#B5E09C", WATER: "#86CDEE", SEA: "#7CC6EC",
                 SAND: "#F7E1A6", DUNES: "#F3C97E", RIVER: "#86CDEE", WATERFALL: "#B8A797", ROOT_BRIDGE: "#A47148", TEA: "#4FA35A",
                 FORT: "#E9B872", CHARMINAR: "#F2E2C2", TAJ: "#FFFFFF", PALACE: "#F4B8A4", BAMBOO: "#8CC152", MANGROVE: "#8B6B4A",
                 PRAYER_FLAGS: "none", PHUMDI: "#7DBB5B", TEMPLE_GOPURAM: "#F4B26B", SUNRISE: "#FFC94A", DIYA: "#D9773B",
                 WHEEL: "#C9A27A", BOAT: "#D9875A", DRUM: "#C0723A"})

def scene(parts):
    return f'<svg class="scene" viewBox="0 0 400 125" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def bg(*paths): return ''.join(g(p_) for p_ in paths)

SCENES = {
 "Andhra Pradesh": ("⛰️", "Tirumala Hills", lambda: [bg(FAR_HILLS), emo("sun", 330, 6, 40), g(TEMPLE_GOPURAM, 160, 18, 0.75), bg(GROUND),
                    emo("palm-tree", 20, 40, 70), emo("palm-tree", 300, 46, 64), emo("hot-pepper", 100, 86, 26), emo("hot-pepper", 250, 88, 24)]),
 "Arunachal Pradesh": ("🌅", "First sunrise in India", lambda: [g(SUNRISE, 160, 40, 1.0), bg(FAR_HILLS), bg(HILLS),
                    emo("evergreen-tree", 20, 50, 56), emo("evergreen-tree", 60, 60, 46), emo("evergreen-tree", 320, 54, 52), emo("evergreen-tree", 360, 62, 42), emo("cloud", 40, 4, 40), emo("cloud", 300, 0, 44)]),
 "Assam": ("🍃", "Tea gardens", lambda: [bg(FAR_HILLS), emo("sun", 20, 6, 36), g(TEA, 0, 76, 1.0), g(TEA, 180, 80, 1.0), g(TEA, 330, 76, 1.0), bg(GROUND),
                    emo("rhinoceros", 150, 62, 60), emo("deciduous-tree", 300, 34, 60)]),
 "Bihar": ("🌞", "Chhath Puja by the river", lambda: [emo("sun", 170, 2, 56), bg(GROUND), bg(RIVER), emo("palm-tree", 20, 36, 70),
                    g(DIYA, 70, 98, 0.8), g(DIYA, 110, 102, 0.8), g(DIYA, 300, 112, 0.6), emo("sugarcane", 340, 40, 60) if "sugarcane" in _no["icons"] else emo("seedling", 340, 70, 40)]),
 "Chhattisgarh": ("💦", "Chitrakote Falls", lambda: [bg(FAR_HILLS), g(WATERFALL, 150, 10, 1.0), bg(GROUND), emo("evergreen-tree", 30, 46, 60),
                    emo("deciduous-tree", 300, 40, 62), emo("sheaf-of-rice", 90, 78, 34), emo("sheaf-of-rice", 260, 80, 32), emo("cloud", 340, 4, 40)]),
 "Goa": ("🏖️", "Sunny beaches", lambda: [emo("sun", 330, 4, 42), bg(SEA), bg(SAND), emo("palm-tree", 10, 30, 80), emo("palm-tree", 70, 44, 64),
                    g(BOAT, 200, 70, 0.8), emo("crab", 300, 96, 26), emo("spiral-shell", 140, 100, 22)]),
 "Gujarat": ("🪁", "Kites at Uttarayan", lambda: [emo("kite", 30, 4, 46), emo("kite", 120, 14, 40), emo("kite", 220, 2, 44), emo("kite", 320, 12, 42),
                    bg(GROUND), emo("house", 20, 58, 52), emo("house", 90, 64, 46), emo("house", 280, 60, 50), emo("house", 340, 66, 44), emo("lion", 170, 66, 46)]),
 "Haryana": ("🌾", "Village farms", lambda: [emo("sun", 20, 4, 40), bg(FAR_HILLS), bg(GROUND), emo("house-with-garden", 40, 50, 60),
                    emo("cow", 160, 62, 56), emo("sheaf-of-rice", 250, 72, 36), emo("sheaf-of-rice", 290, 70, 38), emo("sheaf-of-rice", 330, 72, 36), emo("cloud", 260, 2, 40)]),
 "Himachal Pradesh": ("🍎", "Snowy hills & apple trees", lambda: [emo("snow-capped-mountain", 70, -4, 110), emo("snow-capped-mountain", 220, 4, 100), bg(LOW_HILLS),
                    emo("deciduous-tree", 20, 54, 56), emo("deciduous-tree", 330, 52, 58), emo("red-apple", 100, 92, 24), emo("red-apple", 130, 96, 22), emo("locomotive", 180, 82, 40)]),
 "Jharkhand": ("🌳", "Forests & waterfalls", lambda: [bg(FAR_HILLS), g(WATERFALL, 260, 16, 0.9), bg(GROUND), emo("evergreen-tree", 10, 40, 64),
                    emo("deciduous-tree", 70, 44, 60), emo("elephant", 150, 60, 60), emo("evergreen-tree", 360, 50, 50)]),
 "Karnataka": ("🐘", "Mysuru Dasara parade", lambda: [g(PRAYER_FLAGS, 0, -4, 1.0), g(PRAYER_FLAGS, 200, -4, 1.0), emo("sparkles", 180, 34, 28), bg(GROUND),
                    emo("elephant", 30, 46, 72), emo("elephant", 160, 44, 76), emo("elephant", 290, 48, 70)]),
 "Kerala": ("🛶", "Backwaters", lambda: [emo("sun", 180, 4, 36), emo("palm-tree", 0, 20, 84), emo("palm-tree", 60, 34, 70), emo("palm-tree", 320, 24, 80),
                    bg(WATER), emo("canoe", 140, 72, 70), emo("canoe", 240, 80, 54)]),
 "Madhya Pradesh": ("🐯", "Tiger forests", lambda: [bg(FAR_HILLS), bg(GROUND), emo("evergreen-tree", 10, 34, 70), emo("deciduous-tree", 80, 40, 64),
                    emo("tiger", 160, 64, 66), emo("deciduous-tree", 270, 38, 66), emo("evergreen-tree", 340, 40, 62)]),
 "Maharashtra": ("🏰", "Forts on the hills", lambda: [emo("sun", 20, 4, 38), bg(FAR_HILLS), g(FORT, 140, 28, 1.0), bg(HILLS), emo("mango", 40, 90, 26),
                    emo("deciduous-tree", 300, 40, 60), emo("cloud", 320, 2, 40)]),
 "Manipur": ("🏝️", "Floating islands of Loktak Lake", lambda: [bg(FAR_HILLS), emo("sun", 330, 4, 38), bg(WATER), g(PHUMDI, 30, 88, 1.0), g(PHUMDI, 250, 94, 1.0),
                    emo("canoe", 140, 84, 56), emo("deer", 50, 50, 46), emo("lotus", 330, 98, 24)]),
 "Meghalaya": ("🌉", "Living root bridges", lambda: [emo("cloud-with-rain", 20, 0, 44), emo("cloud-with-rain", 330, 0, 44), g(ROOT_BRIDGE, 100, 6, 1.0), bg(WATER),
                    emo("fern" if "fern" in _no["icons"] else "herb", 20, 76, 36), emo("herb", 340, 74, 36)]),
 "Mizoram": ("🎋", "Bamboo hills", lambda: [bg(FAR_HILLS), bg(HILLS), g(BAMBOO, 20, 10, 1.0), g(BAMBOO, 60, 20, 0.9), g(BAMBOO, 330, 12, 1.0), g(BAMBOO, 366, 24, 0.85),
                    emo("goat", 160, 60, 50), emo("cloud", 200, 0, 40)]),
 "Nagaland": ("🎉", "Hornbill Festival", lambda: [bg(FAR_HILLS), bg(GROUND), HB(30, 30, 0.6), HB(370, 30, 0.6, True), emo("hut", 140, 44, 62),
                    emo("hot-pepper", 230, 84, 30), emo("hot-pepper", 260, 86, 28), emo("cloud", 300, 2, 40)]),
 "Odisha": ("🐢", "Turtle beach", lambda: [emo("sun", 20, 4, 40), bg(SEA), bg(SAND), emo("turtle", 80, 86, 36), emo("turtle", 160, 92, 30), emo("turtle", 230, 88, 34),
                    g(WHEEL, 280, 50, 0.9), emo("palm-tree", 340, 24, 64)]),
 "Punjab": ("🌾", "Golden wheat fields", lambda: [emo("sun", 330, 4, 42), bg(GROUND), emo("tractor", 140, 50, 70), emo("sheaf-of-rice", 20, 64, 44),
                    emo("sheaf-of-rice", 60, 66, 42), emo("sheaf-of-rice", 260, 64, 44), emo("house", 310, 54, 56)]),
 "Rajasthan": ("🐪", "Desert & forts", lambda: [emo("sun", 20, 4, 42), g(FORT, 250, 26, 1.0), bg(DUNES), emo("camel", 80, 44, 70), emo("camel", 160, 56, 54)]),
 "Sikkim": ("🏔️", "Mountains & prayer flags", lambda: [emo("snow-capped-mountain", 120, -18, 130), g(PRAYER_FLAGS, 0, 30, 1.0), g(PRAYER_FLAGS, 200, 30, 1.0), bg(LOW_HILLS),
                    emo("evergreen-tree", 20, 60, 50), emo("evergreen-tree", 340, 58, 50)]),
 "Tamil Nadu": ("🛕", "Temple towns", lambda: [emo("sun", 330, 4, 40), bg(GROUND), g(TEMPLE_GOPURAM, 150, 14, 1.0), g(TEMPLE_GOPURAM, 60, 40, 0.6),
                    emo("palm-tree", 260, 30, 74), emo("palm-tree", 330, 46, 60), emo("blossom", 20, 92, 24)]),
 "Telangana": ("🕌", "The Charminar", lambda: [emo("sun", 20, 4, 40), bg(GROUND), g(CHARMINAR, 150, 0, 1.0), emo("deciduous-tree", 40, 44, 60),
                    emo("deciduous-tree", 300, 44, 60), emo("cloud", 300, 0, 40)]),
 "Tripura": ("🏯", "Neermahal, the lake palace", lambda: [emo("sun", 330, 2, 40), g(PALACE, 130, 30, 1.0), bg(WATER), emo("pineapple", 30, 70, 36),
                    emo("canoe", 280, 86, 50), emo("cloud", 30, 4, 40)]),
 "Uttar Pradesh": ("🕌", "The Taj Mahal", lambda: [emo("sun", 20, 2, 36), g(TAJ, 125, 0, 1.0), bg(GROUND), emo("evergreen-tree", 60, 52, 54),
                    emo("evergreen-tree", 290, 52, 54), emo("peacock", 340, 72, 46)]),
 "Uttarakhand": ("🏞️", "Ganga in the mountains", lambda: [emo("snow-capped-mountain", 160, -4, 110), emo("snow-capped-mountain", 280, 6, 96), bg(LOW_HILLS), bg(RIVER),
                    emo("evergreen-tree", 20, 56, 50), emo("evergreen-tree", 80, 62, 44), emo("blossom", 120, 100, 20)]),
 "West Bengal": ("🐅", "Sundarbans mangroves", lambda: [emo("sun", 330, 4, 38), g(MANGROVE, 10, 26, 1.0), g(MANGROVE, 290, 30, 1.0), bg(WATER),
                    emo("tiger", 140, 52, 60), emo("canoe", 230, 88, 46), emo("fish", 80, 106, 18)]),
}

def scene_svg(name):
    _fills()
    return scene(SCENES[name][2]())

def india_scene():
    _fills()
    parts = [emo("kite", 40, 2, 34), emo("kite", 300, 8, 30), emo("sun", 350, 0, 36),
             emo("snow-capped-mountain", 0, 4, 90), bg(FAR_HILLS), g(TAJ, 120, 16, 0.75), g(TEMPLE_GOPURAM, 250, 30, 0.6),
             bg(GROUND), bg(RIVER), emo("palm-tree", 330, 44, 60), emo("camel", 20, 70, 42), emo("elephant", 70, 66, 46),
             emo("peacock", 200, 74, 40), emo("tiger", 120, 84, 34), emo("canoe", 300, 96, 40)]
    return scene(parts)
