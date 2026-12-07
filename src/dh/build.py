import json, sys
sys.path.insert(0,'/home/claude/dh')
from dhload import load as dhl
ORDER=["hollowmere","ashgrove","saltmarrow"]
c0,e0,d0,m0=dhl("hollowmere",None,None)
SC={"hollowmere":{"C":c0,"L":{"en":e0,"de":d0},"M":m0}}
for sid in ORDER[1:]:
    c2,e2,d2,m2=dhl(sid,e0,d0); SC[sid]={"C":c2,"L":{"en":e2,"de":d2},"M":m2}
data=("const SC="+json.dumps(SC,ensure_ascii=False)+";\nconst SIDS=Object.keys(SC);\n"
 "let SID=new URLSearchParams(location.search).get('s');if(!SC[SID]){try{SID=localStorage.getItem('dh-sid')}catch(e){}}if(!SC[SID])SID='hollowmere';\n"
 "const C=SC[SID].C,L=SC[SID].L,MODSDE=SC[SID].M;")
t=open('/home/claude/dh/template.html').read().replace('/*DATA*/',data.replace('</','<\\/'))
open('/home/claude/dh/index.html','w').write(t);print("built",len(t))
