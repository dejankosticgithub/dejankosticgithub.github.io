# Split every paper's PDF into ~150-word passages (references/acknowledgements dropped).
# usage (from tools/publications/map): python3 chunk.py   -> passages.json, then: node embed.mjs passages.json .
import sys, os, re, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE); PDFD = os.path.join(TOOLS, '..', '..', 'documents', 'publications')
sys.path.insert(0, TOOLS)
from data import P
ABS = json.load(open(f'{TOOLS}/abstracts.json', encoding='utf-8'))
def clean(t):
    t = t.replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬀ','ff').replace('ﬃ','ffi')
    t = re.sub(r'-\n(?=[a-z])', '', t)
    return t
def good(c):
    w = c.split()
    if len(w) < 40: return False
    alpha = sum(ch.isalpha() for ch in c) / max(1, len(c))
    longw = sum(1 for x in w if len(x) > 2 and x.isalpha()) / len(w)
    return alpha > 0.72 and longw > 0.55
order = {'conference':0,'workshop':1,'journal':2,'chapter':3}
seen = {}
for p in sorted(P, key=lambda p: order[p['type']]):
    if p['pdf'] and p['pdf'] not in seen: seen[p['pdf']] = p['id']
out = []
for p in P:
    chunks = []
    if p['pdf'] and seen.get(p['pdf']) == p['id']:
        t = subprocess.run(['pdftotext', f"{PDFD}/{p['pdf']}", '-'], capture_output=True, text=True).stdout
        t = clean(t)
        m = list(re.finditer(r'\n\s*(?:\d+\.?\s*)?(?:References|REFERENCES|R EFERENCES|Bibliography)\s*\n', t))
        if m and m[-1].start() > len(t) * 0.4: t = t[:m[-1].start()]
        t = re.split(r'\n\s*(?:\d+\.?\s*)?(?:Acknowledg(?:e)?ments?|ACKNOWLEDG(?:E)?MENTS?)\b', t)[0] if len(t) > 3000 else t
        paras = [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'\n\s*\n', t)]
        buf = []
        for para in paras:
            if not para: continue
            buf.append(para)
            words = ' '.join(buf).split()
            while len(words) >= 170:
                chunks.append(' '.join(words[:150])); words = words[150:]
                buf = [' '.join(words)] if words else []
        if buf and len(' '.join(buf).split()) >= 40: chunks.append(' '.join(buf))
        chunks = [c for c in chunks if good(c)]
    if ABS.get(p['id']) and (not chunks or True):
        if not (p['pdf'] and seen.get(p['pdf']) != p['id']):
            chunks.insert(0, ABS[p['id']])   # abstract is always a passage
    for i, c in enumerate(chunks):
        out.append(dict(pid=p['id'], i=i, text=c))
# cap long papers at 90 evenly spaced passages (abstract kept); title-only point for papers with no text
by = {}
for o in out: by.setdefault(o['pid'], []).append(o)
out = []
for p in P:
    L = by.get(p['id'], [])
    if len(L) > 90: L = [L[0]] + [L[1 + round(k * (len(L) - 2) / 88)] for k in range(89)]
    out += L
have = {o['pid'] for o in out}
for p in P:
    if p['id'] not in have and not (p['pdf'] and seen.get(p['pdf']) in have):
        out.append(dict(pid=p['id'], i=0, text=p['title'] + '. ' + p['venue_full'] + '.'))
json.dump(out, open(os.path.join(HERE, 'passages.json'), 'w'), ensure_ascii=False)
print(len(out), 'passages')
