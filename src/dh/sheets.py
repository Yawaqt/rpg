import json, html, asyncio, sys
from playwright.async_api import async_playwright
C=json.load(open('/home/claude/dh/core.json'))
L={'en':json.load(open('/home/claude/dh/en.json')),'de':json.load(open('/home/claude/dh/de.json'))}
e=html.escape
LBL={'en':{'ev':'Evasion','hp':'Hit Points','st':'Stress','hope':'Hope','arm':'Armor Slots','thr':'Damage thresholds','minor':'Minor: 1 HP','major':'Major: 2 HP','severe':'Severe: 3 HP','prof':'Proficiency','spell':'Spellcast trait','w':'Active weapons','a':'Armor','x':'Experiences (spend 1 Hope: +2)','f':'Class, subclass, ancestry & community features','c':'Domain cards','i':'Inventory','bg':'Background','play':'How to play','goal':'Personal goal','conn':'Connection question','say':'Three sayings (Dedicated)','gain':'Gained during the adventure','roll':'Roll 2d12 (Hope + Fear) + trait. Meet the Difficulty to succeed. Higher Hope die: gain a Hope. Higher Fear die: the GM gains a Fear. Doubles: critical success.','dmg':'Damage','foot':'Daggerheart fan one-shot "{T}". Includes materials from the Daggerheart SRD 1.0, © Critical Role, LLC, under the DPCGL (darringtonpress.com/license).','level':'Level 1','title':'The Silent Bell of Hollowmere'},
     'de':{'ev':'Evasion','hp':'Hit Points','st':'Stress','hope':'Hope','arm':'Armor Slots','thr':'Schadensschwellen','minor':'Minor: 1 HP','major':'Major: 2 HP','severe':'Severe: 3 HP','prof':'Proficiency','spell':'Spellcast-Trait','w':'Aktive Waffen','a':'Rüstung','x':'Experiences (1 Hope ausgeben: +2)','f':'Fähigkeiten aus Klasse, Unterklasse, Abstammung und Gemeinschaft','c':'Domain-Karten','i':'Inventar','bg':'Hintergrund','play':'So spielst du','goal':'Persönliches Ziel','conn':'Verbindungsfrage','say':'Drei Leitsätze (Dedicated)','gain':'Im Lauf des Abenteuers erhalten','roll':'2W12 würfeln (Hope + Fear) + Trait. Difficulty erreichen = Erfolg. Hope-Würfel höher: 1 Hope. Fear-Würfel höher: die SL bekommt 1 Fear. Pasch: kritischer Erfolg.','dmg':'Schaden','foot':'Daggerheart-Fan-One-Shot „{T}“. Enthält Material aus dem Daggerheart SRD 1.0, © Critical Role, LLC, unter der DPCGL (darringtonpress.com/license).','level':'Stufe 1','title':'Die stumme Glocke von Hollowmere'}}
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;font:8.4pt/1.35 Inter,sans-serif;color:#1d1a16}
.pg{height:277mm;display:flex;flex-direction:column;gap:2.6mm;page-break-after:always;overflow:hidden}.pg:last-child{page-break-after:auto}
.hd{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2.4pt solid #1d1a16;padding-bottom:1.6mm}
h1{font:800 28pt/1 Fraunces,'Crimson Text',serif;margin:0}.role{font:italic 10.5pt 'Crimson Text',serif}
.meta{text-align:right;font-size:8pt;color:#555}.meta b{display:block;font:700 11pt Fraunces,serif;color:#9a6b12}
.tr{display:grid;grid-template-columns:repeat(6,1fr);gap:1.6mm}.t{border:1.2pt solid #1d1a16;border-radius:2mm;text-align:center;padding:1.2mm 0 .8mm}
.t b{display:block;font:800 17pt/1 Fraunces,serif}.t span{font-size:7.2pt;color:#444}.t.sp{background:#f3e6c7}
.vit{display:grid;grid-template-columns:auto 1fr 1fr;gap:2mm 4mm;align-items:start}
.big{border:1.6pt solid #1d1a16;border-radius:3mm;text-align:center;padding:1.2mm 3mm}.big b{display:block;font:800 22pt/1 Fraunces,serif}.big span{font-size:7.5pt}
.trk .l{font-weight:600;font-size:8pt;display:flex;justify-content:space-between}.bxs{display:flex;gap:1.1mm;margin-top:.6mm;flex-wrap:wrap}
.bx{width:4.6mm;height:4.6mm;border:1pt solid #1d1a16;border-radius:.8mm}.bx.o{border-radius:50%;border-color:#9a6b12}.bx.f{background:#9a6b12}.bx.g{background:#ddd;border-color:#bbb}
.thr{display:flex;gap:0;margin-top:.8mm}.thr div{flex:1;border:1pt solid #1d1a16;padding:.8mm 1mm;font-size:7.4pt;text-align:center}.thr div+div{border-left:0}.thr b{font:800 11pt Fraunces,serif;display:block}
.cols{display:grid;grid-template-columns:1.12fr 1fr;gap:5mm;flex:1;min-height:0}
h2{font:700 10.2pt Fraunces,serif;margin:0 0 .8mm;border-bottom:.8pt solid #1d1a16;padding-bottom:.4mm}.s{margin-bottom:2.2mm}
.s p{margin:0 0 .8mm}ul{margin:0;padding-left:3.6mm}li{margin-bottom:.7mm}li b{font-weight:600}.n{color:#4a453c}
.it{font:italic 9.6pt/1.35 'Crimson Text',serif}.goal{border:1.1pt solid #9a6b12;border-radius:2mm;padding:1.4mm 2mm}
.lines div{border-bottom:.5pt solid #aaa;height:5.6mm}.foot{font-size:6.5pt;color:#777}.rule{background:#f3e6c7;border-radius:2mm;padding:1.4mm 2mm;font-size:7.8pt}"""
def sheet(c,lg,tpl=False):
    x=dict(L[lg]['pcs'][c['n']])
    if tpl: x.update(bg='',look='',pron='',conn=x.get('connOwn',''))
    F=L[lg]['feat'];K=L[lg]['cards'];I=L[lg]['items'];N=L[lg].get('names',{});l=LBL[lg]
    tr=''.join(f'<div class="t {"sp" if c["spell"]==k else ""}"><b>{v:+d}</b><span>{k}{" ✦" if c["spell"]==k else ""}</span></div>' for k,v in c['traits'].items())
    bx=lambda n,cls='',fill=0:'<div class="bxs">'+''.join(f'<span class="bx {cls} {"f" if i<fill else ""}"></span>' for i in range(n))+'</div>'
    hopeb='<div class="bxs">'+''.join(f'<span class="bx o {"f" if i<2 else ""}"></span>' for i in range(6))+'</div>'
    vit=f'''<div class="big"><b>{c["evasion"]}</b><span>{l["ev"]}</span></div>
    <div><div class="trk"><div class="l"><span>{l["hp"]} ({c["hp"]})</span></div>{bx(c["hp"])}</div><div class="trk" style="margin-top:1.4mm"><div class="l"><span>{l["st"]} ({c["stress"]})</span></div>{bx(c["stress"])}</div><div class="trk" style="margin-top:1.4mm"><div class="l"><span>{l["hope"]} (start 2, max 6)</span></div>{hopeb}</div></div>
    <div><div class="trk"><div class="l"><span>{l["arm"]} ({c["armor"]})</span></div>{bx(c["armor"])}</div><div class="l" style="margin-top:1.6mm;font-weight:600;font-size:8pt">{l["thr"]}</div><div class="thr"><div><b>&lt;{c["thr"][0]}</b>{l["minor"]}</div><div><b>{c["thr"][0]}+</b>{l["major"]}</div><div><b>{c["thr"][1]}+</b>{l["severe"]}</div></div>
    <div style="margin-top:1.4mm;font-size:8pt">{l["prof"]}: <b>{c["prof"]}</b>{f' · {l["spell"]}: <b>{c["spell"]}</b>' if c["spell"] else ''}</div></div>'''
    w=''.join(f'<li><b>{e(a["n"])}</b> · {a["t"]} · {a["r"]} · {l["dmg"]} {a["d"]} · {a["b"]}{" · <i>"+a["f"]+"</i>" if a["f"] else ""}</li>' for a in c['weapons'])
    left=f'''<div class="s"><h2>{l["w"]}</h2><ul>{w}</ul></div><div class="s"><h2>{l["a"]}</h2><p>{c["armorN"]} ({c["armorF"]})</p></div>
    <div class="s"><h2>{l["x"]}</h2><ul>{"".join(f"<li><b>{e(n)}</b> +{v}</li>" for n,v in c["exp"])}</ul></div>
    <div class="s"><h2>{l["f"]}</h2><ul>{"".join(f'<li><b>{f}.</b> <span class="n">{e(F[f])}</span></li>' for f in c["features"])}</ul></div>
    <div class="s"><h2>{l["c"]}</h2><ul>{"".join(f'<li><b>{f}.</b> <span class="n">{e(K[f])}</span></li>' for f in c["cards"])}</ul></div>'''
    inv=''.join(f'<li>{e(N.get(i,i))}{": <span class=n>"+e(I[i])+"</span>" if "Potion" in i else ""}</li>' for i in c['items'])
    right=(f'''<div class="s"><h2>{l["bg"]}</h2><div class="lines">{"<div></div>"*4}</div></div>''' if tpl else f'''<div class="s"><h2>{l["bg"]}</h2><p class="it">{e(x["bg"])}</p><p>{e(x["look"])}</p></div>''')+f'''
    <div class="s"><h2>{l["play"]}</h2><p>{e(x["play"])}</p></div>
    {f'<div class="s"><h2>{l["say"]}</h2><ul>{"".join(f"<li>{e(s)}</li>" for s in x["sayings"])}</ul></div>' if x.get("sayings") else ''}
    {f'<div class="s goal"><h2>{l["goal"]}</h2><p>{e(x["goal"])}</p></div>' if x.get("goal") else ''}
    <div class="s"><h2>{l["conn"]}</h2><p>{e(x["conn"])}</p></div>
    <div class="s"><h2>{l["i"]}</h2><ul>{inv}</ul></div>
    <div class="s"><h2>{l["gain"]}</h2><div class="lines">{"<div></div>"*5}</div></div>
    <div class="rule">{l["roll"]}</div>'''
    return f'''<section class="pg"><div class="hd"><div><h1>{"<span style='display:inline-block;min-width:80mm;border-bottom:1.2pt solid #1d1a16'>&nbsp;</span>" if tpl else c["n"]}</h1><div class="role">{e(x["role"])} · {e(x["pron"])} · {c["anc"]} · {c["com"]} · {c["cls"]} ({c["sub"]})</div></div><div class="meta"><b>{L[lg]["title"]}</b>Daggerheart · {l["level"]}</div></div>
    <div class="tr">{tr}</div><div class="vit">{vit}</div><div class="cols"><div>{left}</div><div>{right}</div></div><div class="foot">{l["foot"].replace("{T}",L[lg]["title"])}</div></section>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=await b.new_page()
        import sys; sys.path.insert(0,'/home/claude/dh')
        from dhload import load as dhl
        global C,L
        base={'C':C,'L':L}
        c0,e0,d0,_=dhl('hollowmere',None,None);base={'C':c0,'L':{'en':e0,'de':d0}}
        scen=[('hollowmere',base['C'],base['L'])]
        for sid in ['ashgrove','saltmarrow']:
            c2,e2,d2,_=dhl(sid,base['L']['en'],base['L']['de']); scen.append((sid,c2,{'en':e2,'de':d2}))
        for sid,C,L in scen:
          for lg in ['en','de']:
            fn=f'daggerheart-{sid}-{lg}.pdf'
            doc=f'<!DOCTYPE html><html lang={lg}><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(sheet(c,lg) for c in C["pcs"])}</body></html>'
            open(f'/home/claude/dh/sheets_{lg}.html','w').write(doc)
            await pg.goto(f'file:///home/claude/dh/sheets_{lg}.html')
            await pg.pdf(path=f'/home/claude/dh/out/{fn}',format='A4',print_background=True,margin={'top':'10mm','bottom':'10mm','left':'10mm','right':'10mm'})
            doc=f'<!DOCTYPE html><html lang={lg}><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(sheet(c,lg,True) for c in C["pcs"])}</body></html>'
            open(f'/home/claude/dh/sheets_{lg}.html','w').write(doc)
            await pg.goto(f'file:///home/claude/dh/sheets_{lg}.html')
            await pg.pdf(path=f'/home/claude/dh/out/daggerheart-{sid}-{"vorlagen" if lg=="de" else "templates"}-{lg}.pdf',format='A4',print_background=True,margin={'top':'10mm','bottom':'10mm','left':'10mm','right':'10mm'})
        await b.close()
asyncio.run(main())
