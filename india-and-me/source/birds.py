"""Custom outline birds for colouring (128x128, facing left). Original artwork."""
W = 'fill="#fff" stroke="#2b2d42" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round"'

def _svg(body, cls):
    return f'<svg class="{cls} custom" viewBox="0 0 128 128" xmlns="http://www.w3.org/2000/svg"><g {W}>{body}</g></svg>'

EYE = lambda x, y, r=3.2: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2b2d42"/><circle cx="{x-1}" cy="{y-1}" r="1" fill="#fff" stroke="none"/>'
LEGS = lambda x1, x2, y0, y1: (f'<path d="M{x1} {y0} L{x1-2} {y1} M{x1-2} {y1} l-6 2 M{x1-2} {y1} l5 2 '
                               f'M{x2} {y0} L{x2+1} {y1} M{x2+1} {y1} l-6 2 M{x2+1} {y1} l5 2" fill="none"/>')

def hornbill(cls):
    return _svg(f'''
<path d="M88 74 L120 98 L112 112 L80 84 Z"/><path d="M104 88 L96 100 M114 96 L108 106" fill="none"/>
{LEGS(66, 76, 86, 108)}
<path d="M108 108 Q60 120 50 112" fill="none"/><path d="M20 112 L112 112" fill="none"/>
<ellipse cx="68" cy="70" rx="30" ry="19" transform="rotate(-18 68 70)"/>
<path d="M54 66 Q70 56 92 64 Q84 80 62 82 Z"/><path d="M64 70 Q74 66 86 68 M62 76 Q72 73 82 75" fill="none"/>
<circle cx="42" cy="44" r="14"/>
<path d="M33 37 Q18 28 6 46 Q18 40 30 44 Z"/>
<path d="M31 44 Q14 46 4 74 Q20 60 34 54 Z"/><path d="M9 64 Q18 54 30 50" fill="none"/>
{EYE(42, 41)}''', cls)

def crane(cls):
    return _svg(f'''
{LEGS(68, 80, 74, 122)}
<path d="M92 56 Q116 52 120 68 Q112 64 108 74 Q100 66 92 70 Z"/>
<ellipse cx="78" cy="62" rx="28" ry="15"/>
<path d="M64 60 Q80 52 98 58 Q92 70 72 70 Z"/>
<path d="M56 58 Q46 40 44 22 L52 22 Q54 40 64 54 Z"/>
<path d="M42 24 Q40 10 50 9 Q58 10 56 24 Z"/><path d="M42 20 Q46 26 56 20" fill="none"/>
<path d="M41 14 L8 20 L42 19 Z"/>
{EYE(47, 14, 2.4)}''', cls)

def bustard(cls):
    return _svg(f'''
{LEGS(66, 80, 80, 122)}
<path d="M96 54 Q120 56 122 72 Q108 70 96 76 Z"/>
<ellipse cx="76" cy="64" rx="30" ry="20"/>
<path d="M60 58 Q80 48 102 58 Q96 76 70 78 Z"/><path d="M68 64 l4 3 M78 60 l4 3 M88 62 l4 3 M76 70 l4 3" fill="none"/>
<path d="M50 58 Q40 46 40 28 L54 28 Q54 44 62 52 Z"/>
<circle cx="46" cy="22" r="10"/>
<path d="M37 19 Q46 8 56 20 Q46 16 37 19 Z" fill="#2b2d42"/>
<path d="M37 22 L24 25 L37 27 Z"/>
{EYE(43, 23, 2.4)}''', cls)

def kingfisher(cls):
    return _svg(f'''
<path d="M8 104 Q60 98 122 108" fill="none"/><path d="M100 106 q10 -12 20 -6 q-8 10 -20 6 Z"/>
<path d="M80 84 L104 112 L92 114 L72 90 Z"/>
<path d="M62 96 l-2 8 M70 96 l1 8" fill="none"/>
<ellipse cx="68" cy="74" rx="20" ry="24" transform="rotate(-25 68 74)"/>
<path d="M66 60 Q86 58 90 82 Q78 92 68 86 Z"/><path d="M72 68 Q80 70 84 80" fill="none"/>
<circle cx="52" cy="44" r="18"/>
<path d="M40 58 Q50 70 62 66 Q60 56 50 54 Z"/>
<path d="M36 40 L4 50 L36 50 Z"/>
{EYE(50, 40)}''', cls)

def flycatcher(cls):
    return _svg(f'''
<path d="M18 74 Q50 70 70 76" fill="none"/>
<path d="M52 56 Q90 70 110 120 Q118 122 120 114 Q100 74 60 52 Z"/>
<path d="M54 62 Q86 84 96 124 Q104 126 106 118 Q96 82 58 54 Z"/>
<path d="M38 64 l-2 10 M46 64 l1 10" fill="none"/>
<ellipse cx="44" cy="54" rx="18" ry="12" transform="rotate(15 44 54)"/>
<path d="M40 50 Q54 46 60 58 Q50 62 42 58 Z"/>
<circle cx="28" cy="40" r="11"/>
<path d="M30 30 L34 16 L38 28 L44 18 L42 32" />
<path d="M18 39 L8 41 L18 44 Z"/>
{EYE(26, 38, 2.6)}''', cls)

def pheasant_long(cls):
    return _svg(f'''
<path d="M66 70 Q100 74 124 104 Q118 112 110 108 Q90 86 62 82 Z"/>
<path d="M80 76 l-4 9 M92 82 l-5 9 M104 90 l-5 8 M114 98 l-5 6" fill="none"/>
{LEGS(44, 56, 82, 110)}
<ellipse cx="50" cy="68" rx="26" ry="18"/>
<path d="M40 64 Q56 54 72 62 Q66 76 46 78 Z"/><path d="M48 66 l4 3 M58 64 l4 3 M54 71 l4 3" fill="none"/>
<path d="M30 60 Q22 48 24 36 L36 36 Q36 48 42 56 Z"/>
<circle cx="28" cy="32" r="11"/>
<path d="M21 29 Q28 22 35 30 Q32 37 27 37 Q21 36 21 29 Z"/>
<path d="M18 31 L9 34 L18 36 Z"/>
{EYE(27, 30, 2.4)}''', cls)

def pheasant_plump(cls, horns=False, crest=False, spots=True, cheek=False):
    h = '<path d="M30 24 Q26 12 22 14 Q26 20 27 27 M38 24 Q40 12 45 14 Q40 20 36 27" />' if horns else ''
    c = ('<path d="M34 22 L30 6 M36 22 L38 6 M38 23 L46 10 M32 22 L24 10" fill="none"/>'
         '<circle cx="30" cy="5" r="2.6"/><circle cx="38" cy="5" r="2.6"/><circle cx="46" cy="9" r="2.6"/><circle cx="23" cy="9" r="2.6"/>') if crest else ''
    sp = ''.join(f'<circle cx="{x}" cy="{y}" r="2.6"/>' for x, y in [(46, 80), (56, 90), (68, 94), (80, 93), (92, 86), (50, 70)]) if spots else ''
    lap = '<path d="M28 44 Q20 58 32 62 Q40 56 36 44 Z"/>' if horns else ''
    ch = '<path d="M26 36 Q34 34 38 42 Q30 44 26 36 Z"/>' if cheek else ''
    return _svg(f'''
<path d="M96 66 Q118 58 122 76 Q110 84 98 84 Z"/>
{LEGS(60, 74, 96, 114)}
<ellipse cx="68" cy="76" rx="32" ry="24"/>
<path d="M58 70 Q78 58 98 70 Q90 84 66 84 Z"/>
{sp}
<path d="M38 66 Q30 52 34 42 L46 44 Q46 56 52 62 Z"/>
<circle cx="36" cy="34" r="13"/>{h}{c}{ch}{lap}
<path d="M24 32 L13 36 L24 39 Z"/>
{EYE(33, 31, 2.6)}''', cls)

CUSTOM = {
    "hornbill": hornbill, "crane": crane, "bustard": bustard, "kingfisher": kingfisher,
    "flycatcher": flycatcher, "pheasant-long": pheasant_long,
    "tragopan": lambda c: pheasant_plump(c, horns=True),
    "monal": lambda c: pheasant_plump(c, crest=True, spots=False),
    "blood-pheasant": lambda c: pheasant_plump(c, crest=False, spots=True),
    "francolin": lambda c: pheasant_plump(c, spots=True, cheek=True),
}
