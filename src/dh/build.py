import json
C=json.load(open('core.json'));en=json.load(open('en.json'));de=json.load(open('de.json'));M=json.load(open('mods_de.json'))
# validate
for k in ['feat','cards','items','gloss']:
    miss=set(en[k])-set(de[k]); assert not miss,(k,miss)
for p in C['pcs']:
    for f in p['features']: assert f in en['feat'] and f in de['feat'],f
    for f in p['cards']: assert f in en['cards'],f
    for i in p['items']: assert i in en['items'] and i in de['items'],i
for ai,(a,b) in enumerate(zip(en['acts'],de['acts'])):
    assert len(a.get('choices',[]))==len(b.get('choices',[])),ai
    for c,d in zip(a.get('choices',[]),b.get('choices',[])):
        assert len(c['opts'])==len(d['opts']),c['q']
        for o in c['opts']:
            for f in o['fx']:
                if f[1]=='+item': assert f[2] in en['items'] and f[2] in de['items'],f
                if f[0]=='mod': assert f[1] in M,f
                if f[0]=='foe': assert f[2] in C['foes'],f
    assert len(a.get('events',[]))==len(b.get('events',[])),ai
    assert len(a['steps'])==len(b['steps']),(ai,'steps')
for k in en['foes']: assert k in de['foes'] and k in C['foes'],k
assert len(en['gmx'])==len(de['gmx'])==4
# Hollowmere: declare act countdowns and auto-ticking countdowns as data
for L_ in (en,de):
    L_['acts'][1]['cds']=['river']; L_['acts'][3]['cds']=['bell','forge','tide']
    L_['acts'][3]['addFoes']=['Tangle Bramble','Jagged Knife Lackey']
    L_['cds']['forge']['auto']=True; L_['cds']['tide']['auto']=True
import sys; sys.path.insert(0,'/home/claude/dh')
from dhload import load as dhl
SC={"hollowmere":{"C":C,"L":{"en":en,"de":de},"M":M}}
for sid in ["ashgrove","saltmarrow"]:
    c2,e2,d2,m2=dhl(sid,en,de)
    for L_ in (e2,d2): L_["acts"][3]["addFoes"]={"ashgrove":["Rotted Zombie","Skeleton Dredge"],"saltmarrow":["Pirate Raiders","Jagged Knife Lackey"]}[sid]
    SC[sid]={"C":c2,"L":{"en":e2,"de":d2},"M":m2}
data=("const SC="+json.dumps(SC,ensure_ascii=False)+";\nconst SIDS=Object.keys(SC);\n"
 "let SID=new URLSearchParams(location.search).get('s');if(!SC[SID]){try{SID=localStorage.getItem('dh-sid')}catch(e){}}if(!SC[SID])SID='hollowmere';\n"
 "const C=SC[SID].C,L=SC[SID].L,MODSDE=SC[SID].M;")
t=open('template.html').read().replace('/*DATA*/',data.replace('</','<\\/'))
open('index.html','w').write(t);print("built",len(t))
