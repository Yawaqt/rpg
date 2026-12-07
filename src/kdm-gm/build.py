import json, copy, sys
sys.path.insert(0,'/home/claude/kdm-gm')
from en_extra import MODS, CH, wp_en
de=json.load(open('/home/claude/kdm-gm/acts.json')); en_t=json.load(open('/home/claude/kdm-gm/acts_en.json'))
d=json.load(open('/home/claude/kdm-gm/data.json'))['chars']
en=copy.deepcopy(de)
for k in de:
    E=en_t[k]; X=en[k]
    X['name']=E['name'];X['sub']=E['sub'];X['items']=E['items'];X['names']=E['names']
    assert set(E['items'])==set(de[k]['items']),k
    for tr,te in zip(X['trackers'],E['trackers']): tr['n']=te['n'];tr['h']=te['h']
    assert len(X['acts'])==len(E['acts'])
    for a,ae in zip(X['acts'],E['acts']):
        for f in ['t','read','gm','win','lose','big','camp','name']:
            if f in a: a[f]=ae[f]
        if 'roll' in a: a['roll']=ae['roll']
        if 'choices' in a:
            assert len(a['choices'])==len(ae['choices']),(k,a['t'])
            for c,ce in zip(a['choices'],ae['choices']):
                c['q']=ce['q'];assert len(c['opts'])==len(ce['opts']),(k,c['q'])
                for o,oe in zip(c['opts'],ce['opts']): o['l']=oe['l'];o['e']=oe['e']
        if 'events' in a:
            assert len(a['events'])==len(ae['events'])
            for ev,ee in zip(a['events'],ae['events']):
                for f in ['tr','n','r','x']: ev[f]=ee[f]
    X['gmx']=E['gmx']
    for a in de[k]['acts']:
        for c in a.get('choices',[]):
            for o in c['opts']:
                for f in o['fx']:
                    if f[0]=='mod': assert f[1] in MODS, f[1]
                    if f[1] in ('+gear','-gear','+ab'): pass
den=copy.deepcopy(d)
from vgload import load as vgl
NEW=['slender','watcher','manhunter','flower','pariah']
nde,nen,cde,cen,nmods,tde,ten=vgl(NEW)

for k in den:
    for c,ce in zip(den[k],CH[k]):
        c.update(ce); c['wp']=wp_en(c['wp'])
for k in NEW:
    de[k]=nde[k]; en[k]=nen[k]; d[k]=cde[k]; den[k]=cen[k]
MODS.update(nmods)
TIPS=json.load(open('/home/claude/kdm-gm/tips.json'))
TIPS['de'].update(tde); TIPS['en'].update(ten)
data="const A="+json.dumps({"de":de,"en":en},ensure_ascii=False)+";\nconst D="+json.dumps({"de":d,"en":den},ensure_ascii=False)+";\nconst MODS="+json.dumps(MODS,ensure_ascii=False)+";\nconst TIPS="+json.dumps(TIPS,ensure_ascii=False)+";"
t=open('/home/claude/kdm-gm/template.html').read().replace('/*DATA*/',data.replace('</','<\\/'))
open('/home/claude/kdm-gm/index.html','w').write(t)
json.dump(den,open('/home/claude/kdm-gm/chars_en.json','w'),ensure_ascii=False)
print("built",len(t))
