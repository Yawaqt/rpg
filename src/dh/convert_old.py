# One-off: convert Hollowmere (core.json + en.json + de.json + mods_de.json) into sc/hollowmere.json
import json
SEP=" ¦ "
C=json.load(open('core.json'));en=json.load(open('en.json'));de=json.load(open('de.json'));MD=json.load(open('mods_de.json'))
for L_ in (en,de):
    L_['acts'][1]['cds']=['river']; L_['acts'][3]['cds']=['bell','forge','tide']
    L_['acts'][3]['addFoes']=['Tangle Bramble','Jagged Knife Lackey']
    L_['cds']['forge']['auto']=True; L_['cds']['tide']['auto']=True
def M(d,e):   # de first, en second
    if isinstance(d,str) and isinstance(e,str): return d if d==e else f"{d}{SEP}{e}"
    if isinstance(d,dict):
        e=e if isinstance(e,dict) else {}
        keys=list(d)+[k for k in e if k not in d]
        return {k:M(d.get(k,e.get(k)),e.get(k,d.get(k))) for k in keys}
    if isinstance(d,list) and isinstance(e,list) and len(d)==len(e): return [M(x,y) for x,y in zip(d,e)]
    return d
acts=[]
for a_e,a_d in zip(en['acts'],de['acts']):
    x=M({k:v for k,v in a_d.items() if k!='choices'},{k:v for k,v in a_e.items() if k!='choices'})
    if 'choices' in a_e:
        x['choices']=[{"q":M(cd['q'],ce['q']),"opts":[{"l":M(od['l'],oe['l']),"e":M(od['e'],oe['e']),"fx":[["mod",f"{MD[f[1]]}{SEP}{f[1]}"] if f[0]=='mod' else f for f in oe['fx']]} for od,oe in zip(cd['opts'],ce['opts'])]} for cd,ce in zip(a_d['choices'],a_e['choices'])]
    acts.append(x)
V={"title":M(de['title'],en['title']),"sub":M(de['sub'],en['sub']),
   "pcs":[{**p,"txt":M(de['pcs'][p['n']],en['pcs'][p['n']])} for p in C['pcs']],
   "feat":M(de['feat'],en['feat']),"cards":M(de['cards'],en['cards']),"items":M(de['items'],en['items']),
   "names":{k:f"{v}{SEP}{k}" for k,v in de.get('names',{}).items()},
   "gloss":M(de['gloss'],en['gloss']),"guide":M(de['guide'],en['guide']),
   "acts":acts,"gmx":M(de['gmx'],en['gmx']),"cds":M(de['cds'],en['cds']),
   "foes":{k:{**C['foes'][k],**M(de['foes'][k],en['foes'][k])} for k in C['foes']}}
json.dump(V,open('sc/hollowmere.json','w'),ensure_ascii=False,indent=1)
import sys; sys.path.insert(0,'.')
from dhload import load
c2,e2,d2,m2=load('hollowmere',None,None)
n=lambda x:json.loads(json.dumps(x,sort_keys=True))
print('core',n(c2)==n(C),'mods',m2==MD)
for lab,orig,new in [('EN',en,e2),('DE',de,d2)]:
    for k in set(orig)|set(new):
        if n(orig.get(k))!=n(new.get(k)): print(lab,'diff',k)
