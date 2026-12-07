# Bilingual Daggerheart scenario files (sc/*.json): localized strings are "Deutsch ¦ English".
import json
SEP=" ¦ "
def sp(s):
    if not isinstance(s,str) or SEP not in s: return (s,s)
    a,b=s.split(SEP,1); return (a.strip(),b.strip())
def L(x,i):
    if isinstance(x,str): return sp(x)[i]
    if isinstance(x,list): return [L(y,i) for y in x]
    if isinstance(x,dict): return {k:L(v,i) for k,v in x.items()}
    return x
def load(sid, base_en, base_de):
    V=json.load(open(f"/home/claude/dh/sc/{sid}.json"))
    mods={}
    for a in V["acts"]:
        for c in a.get("choices",[]):
            for o in c["opts"]:
                nf=[]
                for f in o["fx"]:
                    if f[0]=="mod":
                        d,e=sp(f[1]); mods[e]=d; nf.append(["mod",e])
                    else: nf.append(f)
                o["fx"]=nf
    core={"pcs":[{k:v for k,v in p.items() if k!="txt"} for p in V["pcs"]],
          "foes":{k:{x:v[x] for x in ("type","bp","diff","thr","hp","stress","atk","att","exp")} for k,v in V["foes"].items()}}
    out=[]
    for i in (1,0):
        o={"title":sp(V["title"])[i],"sub":sp(V["sub"])[i],
           "pcs":{p["n"]:L(p["txt"],i) for p in V["pcs"]},
           "feat":{**((base_en if i else base_de) or {}).get("feat",{}),**L(V["feat"],i)},
           "cards":{**((base_en if i else base_de) or {}).get("cards",{}),**L(V["cards"],i)},
           "items":{**((base_en if i else base_de) or {}).get("items",{}),**L(V["items"],i)},
           "names":L(V.get("names",{}),i),
           "gloss":L(V["gloss"],i) if "gloss" in V else (base_en if i else base_de)["gloss"],
           "guide":L(V["guide"],i) if "guide" in V else (base_en if i else base_de)["guide"],
           "acts":L(V["acts"],i),"gmx":L(V["gmx"],i),"cds":L(V["cds"],i),
           "foes":{k:{"desc":sp(v["desc"])[i],"mot":sp(v["mot"])[i],"f":[sp(x)[i] for x in v["f"]],**({"name":sp(v["name"])[i]} if "name" in v else {})} for k,v in V["foes"].items()}}
        out.append(o)
    en,de=out
    # checks
    for p in core["pcs"]:
        for f in p["features"]: assert f in en["feat"] and f in de["feat"],(sid,f)
        for f in p["cards"]: assert f in en["cards"],(sid,f)
        for it in p["items"]: assert it in en["items"],(sid,it)
    for a in en["acts"]:
        for k in a.get("cds",[]): assert k in en["cds"],(sid,k)
        for c in a.get("choices",[]):
            for o in c["opts"]:
                for f in o["fx"]:
                    if len(f)>2 and f[1]=="+item": assert f[2] in en["items"],(sid,f)
                    if f[0]=="foe": assert f[2] in core["foes"],(sid,f)
                    if f[0]=="cd": assert f[1] in en["cds"],(sid,f)
                    if f[0] not in ("mod","fear","cd","foe","all"): assert f[0] in [p["n"] for p in core["pcs"]],(sid,f)
        if "enc" in a:
            for k,_ in a["enc"]["foes"]: assert k in core["foes"],(sid,k)
    assert len(en["gmx"])==len(en["acts"])==4
    return core,en,de,mods
