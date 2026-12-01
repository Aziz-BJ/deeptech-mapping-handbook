import sys
slug,name=sys.argv[1],sys.argv[2]
def h(s):
    x=5381
    for ch in s.encode('utf-16-le').decode('utf-16-le'):
        # JS charCodeAt over UTF-16 code units
        for cu in ([ord(ch)] if ord(ch)<0x10000 else [0xD800+((ord(ch)-0x10000)>>10),0xDC00+((ord(ch)-0x10000)&0x3FF)]):
            x=((x*33)^cu)&0xFFFFFFFF
    return x
out=[]
for p,n in [('t1',3),('t2',7),('t3',1)]:
    rows=open(f'/home/claude/audit/{slug}_{p}.tsv',encoding='utf-8').read().rstrip('\n').split('\n')
    out.append([h('\t'.join(c.strip() for c in r.split('\t'))) for r in rows])
titles=[f'Country Analysis: {name}',f'(1) Country Snapshot — {name}',f'(2) Ecosystem Actor Map — {name}',f'{name} — Preliminary Reading','(3) Country Mini Analysis Following the Mapping']
out.append([h(t) for t in titles])
import json;print(json.dumps(out))
