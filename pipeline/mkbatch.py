import json,sys
slug,tab,name=sys.argv[1],sys.argv[2],sys.argv[3]
parts=sys.argv[4].split(',') if len(sys.argv)>4 else ['t1','t2','t3','titles']
TID=899833259
def js(txt):
    return "(()=>{const dt=new DataTransfer();dt.setData('text/plain',"+json.dumps(txt,ensure_ascii=False)+");const t=document.activeElement;t.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));return 'ok'})()"
def go(ref):
    return [{"name":"computer","input":{"action":"triple_click","coordinate":[60,125],"tabId":TID,"action_summary":"Selects the Name box"}},
            {"name":"computer","input":{"action":"type","text":f"'{tab}'!{ref}","tabId":TID,"action_summary":f"Types {ref}"}},
            {"name":"computer","input":{"action":"key","text":"Return","tabId":TID,"action_summary":f"Jumps to {ref}"}}]
A=go('A1')+[{"name":"computer","input":{"action":"wait","duration":2,"tabId":TID}}]
cells={'t1':'D5','t2':'C57','t3':'C101'}
for p in parts:
    if p=='titles':
        for ref,val in [('B1',f'Country Analysis: {name}'),('B3',f'(1) Country Snapshot — {name}'),('B54',f'(2) Ecosystem Actor Map — {name}'),('C100',f'{name} — Preliminary Reading'),('B98','(3) Country Mini Analysis Following the Mapping')]:
            A+=go(ref)+[{"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TID,"text":js(val)}}]
    else:
        A+=go(cells[p])+[{"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TID,"text":js(open(f'{slug}_{p}.tsv',encoding='utf-8').read().rstrip('\n'))}}]
A+=[{"name":"computer","input":{"action":"wait","duration":2,"tabId":TID}}]
print(json.dumps(A,ensure_ascii=False))
