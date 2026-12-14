# Download vector Twemoji SVGs (CC-BY 4.0, jdecked/twemoji) for every emoji in a job spec.
import sys, json, os, urllib.request
spec=json.load(open(sys.argv[1])); out='/root/vm/public/twemoji'; os.makedirs(out,exist_ok=True)
def code(e):
    cps=[f'{ord(c):x}' for c in e]
    return '-'.join(cps if '200d' in cps else [c for c in cps if c!='fe0f'])
found=set()
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('emoji',) and isinstance(v,str): found.add(v)
            elif k=='side': found.update(v)
            else: walk(v)
    elif isinstance(o,list):
        for x in o: walk(x)
walk(spec)
for e in found:
    c=code(e); p=f'{out}/{c}.svg'
    if os.path.exists(p): continue
    for cand in (c, '-'.join(f'{ord(ch):x}' for ch in e)):
        try:
            urllib.request.urlretrieve(f'https://raw.githubusercontent.com/jdecked/twemoji/main/assets/svg/{cand}.svg', p); break
        except Exception: pass
    else: print('MISSING', e, c)
print(len(found),'emoji ok')
