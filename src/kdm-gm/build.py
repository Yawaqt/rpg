import json, sys
sys.path.insert(0,'/home/claude/kdm-gm')
from vgload import load as vgl
ORDER=['lion','phoenix','witch','slender','watcher','manhunter','flower','pariah']
de,en,d,den,MODS,tde,ten=vgl(ORDER)
TIPS=json.load(open('/home/claude/kdm-gm/tips.json'))
TIPS['de'].update(tde); TIPS['en'].update(ten)
data="const A="+json.dumps({"de":de,"en":en},ensure_ascii=False)+";\nconst D="+json.dumps({"de":d,"en":den},ensure_ascii=False)+";\nconst MODS="+json.dumps(MODS,ensure_ascii=False)+";\nconst TIPS="+json.dumps(TIPS,ensure_ascii=False)+";"
t=open('/home/claude/kdm-gm/template.html').read().replace('/*DATA*/',data.replace('</','<\\/'))
open('/home/claude/kdm-gm/index.html','w').write(t)
json.dump(den,open('/home/claude/kdm-gm/chars_en.json','w'),ensure_ascii=False)
print("built",len(t))
