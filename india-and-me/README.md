# India & Me — kids' activity books (all 28 states)

Three printable A4 books, inspired by the format of "Europe & You":

| Book | Ages | Pages | Per state |
|---|---|---|---|
| Little Explorers | 2–6 | 38 | full-colour landscape of the state's theme (e.g. Meghalaya's living root bridges), colour the state animal and bird, mixed-up capital letters with the state outline, three read-aloud facts. Plus 3 India pages: map, flag & national symbols, say hello |
| Junior Explorers | 5–8 | 37 | unscramble the capital, colour the state animal and state bird, food/festival/dance/place, fun fact |
| Super Explorers | 8–12 | 40 | fact file, history ("Time travel"), word search, 3-question quiz, writing prompt |

Every book also has: cover, "This book belongs to", intro from the mascot Mitthu the parakeet, "My India" page (flag + national symbols), explorer passport (star chart), certificate, back cover. Books 2 and 3 include answer keys.

## Rebuild
`source/data.py` holds all the text. Edit it, then:

```
cd source
npm pack @iconify-json/fluent-emoji-high-contrast @iconify-json/noto   # extract both; point P in icons.py at them
python3 gen.py && python3 little.py && node render.js a b c
```

Art: Google Noto Emoji (Apache-2.0) rendered as outlines; credit is on the back cover.
State outlines: simplified from DataMeet India boundaries (CC BY 4.0), github.com/datameet/maps — regenerate with source/geo.py.
