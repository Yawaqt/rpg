# One-off: convert lion/phoenix/witch from the split DE/EN format into vg/<id>.json (bilingual)
import json, copy, sys
sys.path.insert(0,'/home/claude/kdm-gm')
from en_extra import MODS, CH, wp_en
SEP=" ¦ "
de=json.load(open('acts.json')); en_t=json.load(open('acts_en.json'))
d=json.load(open('data.json'))['chars']
# rebuild "en" exactly like build.py
exec(open('build.py').read().split("den=copy.deepcopy(d)")[0].split("en=copy.deepcopy(de)",1)[0])
en=copy.deepcopy(de)
src=open('build.py').read()
loop=src[src.index("for k in de:"):src.index("den=copy.deepcopy(d)")]
exec(loop)
den=copy.deepcopy(d)
for k in den:
    for c,ce in zip(den[k],CH[k]):
        c.update(ce); c['wp']=wp_en(c['wp'])
def M(a,b):
    if isinstance(a,str) and isinstance(b,str): return a if a==b else f"{a}{SEP}{b}"
    if isinstance(a,dict): return {k:M(v,b.get(k,v) if isinstance(b,dict) else v) for k,v in a.items()}
    if isinstance(a,list) and isinstance(b,list) and len(a)==len(b): return [M(x,y) for x,y in zip(a,b)]
    return a
for k in ['lion','phoenix','witch']:
    D_,E_=de[k],en[k]
    V={"id":k,"name":M(D_['name'],E_['name']),"sub":M(D_['sub'],E_['sub']),"trackers":M(D_['trackers'],E_['trackers'])}
    V["items"]={f"{n}{SEP}{E_['names'][n]}" if E_['names'][n]!=n else n: M(D_['items'][n],E_['items'][n]) for n in D_['items']}
    acts=[]
    for i,(a,ae) in enumerate(zip(D_['acts'],E_['acts'])):
        x=M({kk:vv for kk,vv in a.items() if kk!='choices'},{kk:vv for kk,vv in ae.items() if kk!='choices'})
        if 'choices' in a:
            ch=[]
            for c,ce in zip(a['choices'],ae['choices']):
                opts=[]
                for o,oe in zip(c['opts'],ce['opts']):
                    fx=[["mod",f"{f[1]}{SEP}{MODS[f[1]]}"] if f[0]=='mod' else f for f in o['fx']]
                    opts.append({"l":M(o['l'],oe['l']),"e":M(o['e'],oe['e']),"fx":fx})
                ch.append({"q":M(c['q'],ce['q']),"opts":opts})
            x['choices']=ch
        x['gmx']=M(D_['gmx'][i],E_['gmx'][i])
        acts.append(x)
    V["acts"]=acts
    for kk in D_:
        if kk not in ('name','sub','trackers','items','acts','gmx','names') : V[kk]=D_[kk]
    V["chars"]=M(d[k],den[k]); V["tips"]={}
    json.dump(V,open(f'vg/{k}.json','w'),ensure_ascii=False,indent=1)
    # round trip
    from vgload import load
    a,b,c1,c2,mods,_,_=load([k])
    def norm(x): return json.loads(json.dumps(x,sort_keys=True))
    okde=norm(a[k])==norm({**D_}) ; okchars=norm(c1[k])==norm(d[k]) and norm(c2[k])==norm(den[k])
    E2={**E_}
    oken=norm(b[k])==norm(E2)
    okmods=all(MODS[m]==mods[m] for m in mods)
    print(k,'DE',okde,'EN',oken,'chars',okchars,'mods',okmods)
    if not (okde and oken):
        for key in set(a[k])|set(D_):
            if norm(a[k].get(key))!=norm(D_.get(key)): print('  DE diff',key)
            if norm(b[k].get(key))!=norm(E_.get(key)): print('  EN diff',key)
