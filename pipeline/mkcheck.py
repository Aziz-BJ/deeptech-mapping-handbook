import json,sys,subprocess
slug,name,gid=sys.argv[1],sys.argv[2],sys.argv[3]
exp=json.loads(subprocess.check_output(['python3','hashes.py',slug,name],cwd='pipeline'))
E=[5381,0]
def h(s):
    x=5381
    for c in s: x=((x*33)^ord(c))&0xFFFFFFFF
    return x
blank={3:h('\t\t'),7:h('\t'*6),1:5381}
ex=[exp[0],[v for v in exp[1] if v!=blank[7]],[v for v in exp[2] if v!=blank[1]],exp[3]]
js=open('check.js').read().replace('__GID__',gid)
js=js.split('const out=')[0]
js+=f"""const EX={json.dumps(ex)};
const nb=(rows,w)=>rows.map(r=>{{const a=[];for(let j=0;j<w;j++)a.push((r[j]||'').trim());return a}}).filter(a=>a.some(x=>x)).map(a=>h(a.join('\\t')));
const T1=await get('C5:F52');const G=[T1.map(r=>h([1,2,3].map(j=>(r[j]||'').trim()).join('\\t'))),nb(await get('C57:I96'),7),nb(await get('C101:C107'),1)];
const t=[];for(const c of ['B1','B3','B54','C100','B98']){{const r=await get(c);t.push(h(((r[0]||[])[0]||'').trim()))}}G.push(t);
const rep=G.map((g,k)=>{{const e=EX[k];const bad=[];for(let i=0;i<Math.max(e.length,g.length);i++)if(e[i]!==g[i])bad.push(i);return ['t1','t2','t3','titles'][k]+':'+(bad.length?'BAD '+bad.join(',')+' (exp '+e.length+' got '+g.length+')':'OK '+g.length)}});
const a1=await get('A1');rep.join(' | ')+' | t1rows='+T1.length+' | A1len='+(((a1[0]||[])[0]||'').length)"""
print(js)
