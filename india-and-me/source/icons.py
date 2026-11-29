import json
P='/tmp/claude-0/-home-user-llm/abd384df-0f76-5896-80cf-31aca4984198/scratchpad/pk/'
_hc=json.load(open(P+'iconify-json-fluent-emoji-high-contrast-1.2.6/package/icons.json'))
_no=json.load(open(P+'iconify-json-noto-1.2.10/package/icons.json'))
def _get(d,name):
    ic=d['icons'][name]; w=ic.get('width',d.get('width',16)); h=ic.get('height',d.get('height',16))
    return ic['body'],w,h
def line(name,cls='ic'):
    b,w,h=_get(_hc,name); return f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def color(name,cls='ic'):
    b,w,h=_get(_no,name); return f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
