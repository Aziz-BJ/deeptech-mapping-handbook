const GID=__GID__;
const parse=t=>{const R=[];let row=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c=='"'){if(t[i+1]=='"'){f+='"';i++}else q=false}else f+=c}else{if(c=='"')q=true;else if(c==','){row.push(f);f=''}else if(c=='\n'){row.push(f);R.push(row);row=[];f=''}else if(c!='\r')f+=c}}if(f!==''||row.length){row.push(f);R.push(row)}return R};
const h=s=>{let x=5381;for(let i=0;i<s.length;i++){x=(Math.imul(x,33)^s.charCodeAt(i))>>>0}return x};
const get=async rg=>parse(await (await fetch('/spreadsheets/d/1ZjOmeWyPT711nFa1mVokLlozcVDZvvJsXeIKkUckzAk/gviz/tq?tqx=out:csv&headers=0&gid='+GID+'&range='+rg,{credentials:'include'})).text());
const pad=(rows,n,w)=>{const o=[];for(let i=0;i<n;i++){const r=rows[i]||[];const a=[];for(let j=0;j<w;j++)a.push((r[j]||'').trim());o.push(h(a.join('\t')))}return o};
const out=[pad(await get('D5:F52'),48,3),pad(await get('C57:I96'),40,7),pad(await get('C101:C107'),7,1)];
const t=[];for(const c of ['B1','B3','B54','C100','B98']){const r=await get(c);t.push(h(((r[0]||[])[0]||'').trim()))}out.push(t);
const extra=await get('A1:I4');const e2=await get('B53:I56');const e3=await get('B97:I100');
JSON.stringify(out)+'|A1='+((extra[0]||[])[0]||'').length
