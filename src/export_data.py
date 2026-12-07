"""Export character data for the member area (rpg/data/*.json) from the GM tool sources."""
import json, sys
sys.path.insert(0,'/home/claude/dh'); sys.path.insert(0,'/home/claude/kdm-gm')
from dhload import load as dhl
from vgload import load as vgl
# Daggerheart: one entry per scenario
C=json.load(open('/home/claude/dh/core.json')); en=json.load(open('/home/claude/dh/en.json')); de=json.load(open('/home/claude/dh/de.json'))
def txt(L): return {k:L.get(k,{}) for k in ['pcs','feat','cards','items','gloss','names']}|{'title':L['title']}
DH={'hollowmere':{'pcs':C['pcs'],'txt':{'en':txt(en),'de':txt(de)}}}
for sid in ['ashgrove','saltmarrow']:
    c2,e2,d2,_=dhl(sid,en,de); DH[sid]={'pcs':c2['pcs'],'txt':{'en':txt(e2),'de':txt(d2)}}
json.dump(DH,open('/home/claude/rpg/data/daggerheart.json','w'),ensure_ascii=False)
# KDM: add new vignettes to the existing export
K=json.load(open('/home/claude/rpg/data/kdm.json'))
NEW=['lion','phoenix','witch','slender','watcher','manhunter','flower','pariah']
nde,nen,cde,cen,mods,tde,ten=vgl(NEW)
for k in NEW:
    K['chars']['de'][k]=cde[k]; K['chars']['en'][k]=cen[k]
    K['items']['de'][k]=nde[k]['items']; K['items']['en'][k]=nen[k]['items']
    K['names'][k]=nen[k]['names']; K['titles']['de'][k]=nde[k]['name']; K['titles']['en'][k]=nen[k]['name']
    K.setdefault('years',{}).setdefault(k,False)
K['tips']['de'].update(tde); K['tips']['en'].update(ten)
json.dump(K,open('/home/claude/rpg/data/kdm.json','w'),ensure_ascii=False)
print('exported', list(DH), list(K['chars']['de']))
