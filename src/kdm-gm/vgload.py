# Loads bilingual vignette files (vg/*.json). Every localized string is "Deutsch ¦ English".
import json, glob, os
SEP=" ¦ "
def sp(s):
    if not isinstance(s,str) or SEP not in s: return (s,s)
    a,b=s.split(SEP,1); return (a.strip(),b.strip())
def L(x,i):
    if isinstance(x,str): return sp(x)[i]
    if isinstance(x,list): return [L(y,i) for y in x]
    if isinstance(x,dict): return {k:L(v,i) for k,v in x.items()}
    return x
def load(order):
    out_de,out_en,ch_de,ch_en,mods,tips_de,tips_en={},{},{},{},{},{},{}
    for vid in order:
        V=json.load(open(f"/home/claude/kdm-gm/vg/{vid}.json"))
        items_de,items_en,names={},{},{}
        for k,v in V["items"].items():
            kd,ke=sp(k); dd,de_=sp(v); items_de[kd]=dd; items_en[kd]=de_; names[kd]=ke
        # every fx: mod text "de ¦ en" -> key de, MODS[de]=en ; gear names must be DE keys
        acts_de,acts_en,gmx_de,gmx_en=[],[],[],[]
        for a in V["acts"]:
            a=dict(a); g=a.pop("gmx")
            for c in a.get("choices",[]):
                for o in c["opts"]:
                    nf=[]
                    for f in o["fx"]:
                        if f[0]=="mod":
                            d,e=sp(f[1]); mods[d]=e; nf.append(["mod",d])
                        else:
                            for x in f[1:]:
                                if isinstance(x,str) and SEP in x: raise SystemExit(f"bilingual name in fx {f} ({vid})")
                            nf.append(f)
                    o["fx"]=nf
            acts_de.append(L(a,0)); acts_en.append(L(a,1)); gmx_de.append(L(g,0)); gmx_en.append(L(g,1))
        base={k:V[k] for k in V if k not in ("acts","items","chars","tips","name","sub","trackers","id","npcs")}
        trk_de=[L(t,0) for t in V["trackers"]]; trk_en=[L(t,1) for t in V["trackers"]]
        out_de[vid]={"name":sp(V["name"])[0],"sub":sp(V["sub"])[0],"trackers":trk_de,"items":items_de,"acts":acts_de,"gmx":gmx_de,"npcs":[L(n,0) for n in V.get("npcs",[])],**base}
        out_en[vid]={"name":sp(V["name"])[1],"sub":sp(V["sub"])[1],"trackers":trk_en,"items":items_en,"names":names,"acts":acts_en,"gmx":gmx_en,"npcs":[L(n,1) for n in V.get("npcs",[])],**base}
        for c in V["chars"]:
            if c.get("sfx"):
                nf=[]
                for f in c["sfx"]:
                    if f[0]=="mod": d,e=sp(f[1]); mods[d]=e; nf.append(["mod",d])
                    else: nf.append(f)
                c["sfx"]=nf
        ch_de[vid]=[L(c,0) for c in V["chars"]]; ch_en[vid]=[L(c,1) for c in V["chars"]]
        for k,v in V.get("tips",{}).items(): d,e=sp(v); tips_de[k]=d; tips_en[k]=e
        # sanity: referenced gear/ab exists as tip or item
        known=set(items_de)|set(json.load(open("/home/claude/kdm-gm/tips.json"))["de"])|set(V.get("tips",{}))
        for c in ch_de[vid]:
            for x in c["gear"]+c["fa"]:
                if x not in known: print("WARN no tip:",vid,x)
        for a in acts_de:
            for c in a.get("choices",[]):
                for o in c["opts"]:
                    for f in o["fx"]:
                        if len(f)>2 and f[1] in ("+gear","-gear","+ab","+fa","+dis") and f[2] not in known: print("WARN no tip:",vid,f)
                        if f[0] not in ("all","?","mod","trk","holder") and f[0] not in [c["n"] for c in ch_de[vid]]: print("WARN unknown char:",vid,f)
                        if f[0]=="trk" and f[1] not in [t["id"] for t in V["trackers"]]: print("WARN tracker:",vid,f)
    return out_de,out_en,ch_de,ch_en,mods,tips_de,tips_en
