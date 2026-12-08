import json, html, asyncio, sys
from playwright.async_api import async_playwright

LANG = sys.argv[1] if len(sys.argv) > 1 else "de"
D = json.load(open("/home/claude/kdm-gm/data.json"))
sys.path.insert(0,"/home/claude/kdm-gm")
from vgload import load as _vgl
_NEW=["lion","phoenix","witch","slender","watcher","manhunter","flower","pariah"]
_nde,_nen,_cde,_cen,*_ = _vgl(_NEW)
D["chars"].update(_cde)
if LANG == "en":
    D = {"chars": json.load(open("/home/claude/kdm-gm/chars_en.json"))}
REPL_EN = [
 ("2: −1 Mov · 4: −1 Str/Eva · 6: Staub","2: −1 Mov · 4: −1 Str/Eva · 6: dust"),("3 = verschleppt","3 = dragged away"),("3+ schützt vor Brain Damage","3+ protects from brain damage"),
 ("5 = tot","5 = dead"),("Armor-Werte aus den Gear-Karten eintragen. L = Light, H = Heavy Injury.","Enter armor values from the gear cards. L = light, H = heavy injury."),
 ("Fan-Vignette, Charakterbogen","Fan vignette, character sheet"),(">Fesseln<",">Shackles<"),(">Hintergrund<",">Background<"),
 ("Im Verlauf der Vignette (von Hand eintragen)","During the vignette (write in by hand)"),(">Keine.<",">None.<"),(">Lebensjahre<",">Years<"),
 (">Ort<",">Location<"),(">Persönliches Ziel<",">Personal goal<"),(">Dein Geheimnis<",">Your secret<"),(">Erinnerungen<",">Memories<"),("Geopferte Erinnerung ankreuzen. Dein Survivor kann sich nie wieder daran erinnern.","Tick a sacrificed memory. Your survivor can never remember it again."),("Geheimnis von ","Secret of "),(" · nur für diese Figur, gefaltet austeilen"," · for this character only, hand out folded"),("<b>Wann du es sagen darfst:</b>","<b>When you may say it:</b>"),("<b>Was es bewirkt:</b>","<b>What it does:</b>"),("Vorher kein Wort und keine Andeutung. Ob du es dann sagst, entscheidest du. Erwähnst du es zu früh, verliert die Gruppe den Vorteil, dein Preis bleibt.","Not a word and no hints before then. Whether you say it then is up to you. Mention it too early and the group loses the benefit, but your price stays."),("Nur für dich. Ob und wann du es teilst, entscheidest du.","Only for you. Whether and when you share it is up to you."),(">Spezialregeln<",">Special rules<"),("Survival-Grenze: 10","Survival limit: 10"),
 (">Verletzung<",">Injury<"),("erfüllt<","fulfilled<"),(">Kopf<",">Head<"),(">Arme<",">Arms<"),(">Körper<",">Body<"),(">Taille<",">Waist<"),(">Beine<",">Legs<"),
 (">Gear erhalten<",">Gear gained<"),(">Gear verloren<",">Gear lost<"),(">Severe Injuries<",">Severe injuries<"),(">Notizen<",">Notes<"),
 ("So spielst du ","How to play "),("(Start ","(start "),("Fang im Schnee","Fang in the Snow"),("Asche der Zeit","Ashes of Time"),("Der rote Zirkel","The Red Circle"),("Das Loch im Gedächtnis","The Hole in Memory"),("Die letzte Laterne","The Last Lantern"),("Der Mann mit dem Hut","The Man in the Hat"),("Das Märchen der Alten","The Crone's Tale"),("Geschenke von unten","Gifts from Below"),
 ('<html lang=de>','<html lang=en>')]
VIG = {"lion": ("Fang im Schnee", "White Lion"), "phoenix": ("Asche der Zeit", "Phoenix"), "witch": ("Der rote Zirkel", "Red Witches"),
 "slender": ("Das Loch im Gedächtnis", "Slenderman"), "watcher": ("Die letzte Laterne", "Watcher"), "manhunter": ("Der Mann mit dem Hut", "Manhunter"),
 "flower": ("Das Märchen der Alten", "Flower Knight"), "pariah": ("Geschenke von unten", "Pariah")}
SLUG = {"lion": "fang-im-schnee", "phoenix": "asche-der-zeit", "witch": "der-rote-zirkel", "slender": "das-loch-im-gedaechtnis", "watcher": "die-letzte-laterne", "manhunter": "der-mann-mit-dem-hut", "flower": "das-maerchen-der-alten", "pariah": "geschenke-von-unten"}
e = html.escape

CSS = """
@page{size:A4;margin:12mm}
*{box-sizing:border-box}
body{margin:0;font:9.6pt/1.4 Inter,sans-serif;color:#1a1714}
.page{height:273mm;display:grid;grid-template-rows:auto auto auto 1fr auto;gap:4mm;page-break-after:always;overflow:hidden}
.page:last-child{page-break-after:auto}\n.slips{display:grid;grid-template-rows:none;grid-auto-rows:min-content;gap:0}.slip{border-top:1pt dashed #6b6257;padding:5mm 2mm 6mm;font-size:9.5pt;line-height:1.4}.slip:first-child{border-top:none}.slip h2{color:#9c1f17;border-color:#9c1f17}.slip .fold{font-size:7pt;color:#6b6257;margin-bottom:2mm;text-transform:uppercase;letter-spacing:.06em}.slip .sm{font-size:7.5pt;color:#6b6257}.slip p{margin:0 0 1.4mm}
.hd{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2.5pt solid #1a1714;padding-bottom:2mm}
.hd h1{font:700 30pt/1 Cardo,'Crimson Text',serif;margin:0}
.hd .role{font:italic 12pt 'Crimson Text',serif;margin-top:1mm}
.hd .vig{text-align:right;font-size:8.5pt;color:#555}
.hd .vig b{display:block;font:700 12pt Cardo,serif;color:#9c1f17}
.stats{display:grid;grid-template-columns:repeat(6,1fr);gap:2mm}
.st{border:1.2pt solid #1a1714;border-radius:2mm;text-align:center;padding:1.5mm 0 1mm}
.st .v{font:700 20pt/1 Cardo,serif}
.st .l{font-size:7.5pt;text-transform:none;color:#444}
.st .w{border-top:.6pt dashed #999;margin:1mm 3mm 0;font-size:7pt;color:#888;height:4.2mm}
.tracks{display:grid;grid-template-columns:1fr 1fr;gap:2mm 6mm}
.trk .l{font-weight:600;font-size:8.5pt;display:flex;justify-content:space-between}
.boxes{display:flex;gap:1.2mm;margin-top:1mm}
.bx{width:5.2mm;height:5.2mm;border:1pt solid #1a1714;border-radius:1mm;font-size:6.5pt;color:#999;display:flex;align-items:flex-end;justify-content:flex-end;padding:0 .4mm}
.bx.s{background:#1a1714}
.bx.r{border-color:#9c1f17}
.cols{display:grid;grid-template-columns:1.05fr 1fr;gap:6mm;min-height:0}
h2{font:700 12pt Cardo,serif;margin:0 0 1mm;border-bottom:.8pt solid #1a1714;padding-bottom:.6mm}
.sec{margin-bottom:3.2mm}
.sec p{margin:0 0 1.2mm}
.it{font:italic 10.5pt/1.4 'Crimson Text',serif}
.goal{border:1.2pt solid #9c1f17;border-radius:2mm;padding:2mm 2.5mm}
.goal h2{color:#9c1f17;border-color:#9c1f17}
.secret{border-style:dashed;margin-top:2mm;font-size:8pt;line-height:1.3}.secret p{margin:0 0 .9mm}.secret .sm{font-size:7pt;color:#6b6257;margin:1mm 0 0}
ul{margin:0;padding-left:4mm}
li{margin-bottom:.8mm}
.chk{display:flex;gap:2mm;align-items:center;margin-bottom:1mm}
.chk .bx{flex:none;width:4mm;height:4mm}
table.hl{width:100%;border-collapse:collapse;font-size:8.5pt}
.hl th{text-align:left;font-weight:600;border-bottom:.8pt solid #1a1714;padding:1mm}
.hl td{border-bottom:.5pt solid #bbb;padding:1mm 1mm;vertical-align:middle}
.hl .ar{width:9mm;height:6mm;border:1pt solid #1a1714;border-radius:1mm;display:inline-block}
.hl .bx{display:inline-block;width:4.2mm;height:4.2mm;vertical-align:middle}
.lines div{border-bottom:.5pt solid #bbb;height:6.4mm}
.chg td{height:6.6mm}.chg td:first-child{width:27mm;font-weight:600;font-size:8pt}
.vg{display:grid;grid-template-columns:1fr 1fr;column-gap:6mm}.vl{border-bottom:.6pt solid #999;height:8.2mm;display:flex;align-items:flex-start;padding-top:.8mm}.vl span{font-weight:600;font-size:7.8pt;color:#555}
.foot{font-size:7pt;color:#888;margin-top:2mm}
"""

def boxes(n, start=0, label=False, red=False, startfrom=0):
    out = []
    for i in range(startfrom, n + startfrom):
        cls = "bx" + (" s" if i < start else "") + (" r" if red else "")
        out.append(f'<span class="{cls}">{i if label else ""}</span>')
    return '<div class="boxes">' + "".join(out) + "</div>"

def sheet(k, c):
    title, mon = VIG[k]
    st = "".join(f'<div class="st"><div class="v">{v:+d}</div><div class="l">{e(n)}</div><div class="w"></div></div>' if n != "Movement" else f'<div class="st"><div class="v">{v}</div><div class="l">{e(n)}</div><div class="w"></div></div>' for n, v in c["stats"].items())
    tr = f'<div class="trk"><div class="l"><span>Survival (Start {c["surv"]})</span><span>Survival-Grenze: 10</span></div>{boxes(11, 0, True)}</div>'
    tr += f'<div class="trk"><div class="l"><span>Insanity (Start {c["ins"]})</span><span>3+ schützt vor Brain Damage</span></div>{boxes(11, 0, True)}</div>'
    tr += f'<div class="trk"><div class="l"><span>Courage (Start {c["cou"]})</span></div>{boxes(9, 0, True, startfrom=1)}</div>'
    tr += f'<div class="trk"><div class="l"><span>Understanding (Start {c["und"]})</span></div>{boxes(9, 0, True, startfrom=1)}</div>'
    if c.get("track") == "Lebensjahre":
        tr += '<div class="trk"><div class="l"><span>Lebensjahre</span><span>2: −1 Mov · 4: −1 Str/Eva · 6: Staub</span></div>' + boxes(6, 0, True, True, 1) + '</div>'
    if c.get("track") == "Fesseln":
        tr += '<div class="trk"><div class="l"><span>Fesseln</span><span>3 = verschleppt</span></div>' + boxes(3, 0, True, True, 1) + '</div>'
        tr += '<div class="trk"><div class="l"><span>Bleeding Tokens</span><span>5 = tot</span></div>' + boxes(5, 0, True, True, 1) + '</div>'
    elif k != "witch" or True:
        tr += '<div class="trk"><div class="l"><span>Bleeding Tokens</span><span>5 = tot</span></div>' + boxes(5, 0, True, True, 1) + '</div>' if c.get("track") != "Fesseln" else ""
    hl = "".join(f'<tr><td>{n}</td><td><span class="ar"></span></td><td>{"<span class=bx></span>" if n=="Kopf" else "<span class=bx></span> L &nbsp;<span class=bx></span> H"}</td></tr>' for n in ["Kopf", "Arme", "Körper", "Taille", "Beine"])
    left = f'''
    <div class="sec"><h2>Hintergrund</h2><p class="it">{e(c["bg"])}</p></div>
    <div class="sec"><h2>So spielst du {e(c["n"])}</h2><p>{e(c["voice"])}</p></div>
    {('<div class="sec goal"><h2>Persönliches Ziel</h2><p>'+e(c["goal"])+'</p><div class="chk"><span class="bx"></span>erfüllt</div></div>') if c.get("goal") else ""}
    <div class="sec"><h2>Spezialregeln</h2><ul>{"".join(f"<li>{e(s)}</li>" for s in c["special"])}</ul></div>
'''
    fa = "".join(f'<div class="chk"><span class="bx"></span>{e(f)}</div>' for f in c["fa"]) or "<p>Keine.</p>"
    right = f'''
    <div class="sec"><h2>Weapon Proficiency</h2><p>{e(c["wp"])}</p></div>
    <div class="sec"><h2>Gear</h2><ul>{"".join(f"<li>{e(g)}</li>" for g in c["gear"])}</ul></div>
    <div class="sec"><h2>Fighting Arts</h2>{fa}</div>
    {('<div class="sec"><h2>Erinnerungen</h2>'+''.join(f'<div class="chk"><span class="bx"></span>{e(m)}</div>' for m in c["mem"])+'<p class="foot">Geopferte Erinnerung ankreuzen. Dein Survivor kann sich nie wieder daran erinnern.</p></div>') if c.get("mem") else ""}
    <div class="sec"><h2>Hit Locations</h2><table class="hl"><tr><th>Ort</th><th>Armor</th><th>Verletzung</th></tr>{hl}</table><p class="foot">Armor-Werte aus den Gear-Karten eintragen. L = Light, H = Heavy Injury.</p></div>
'''
    return f'''<section class="page">
    <div class="hd"><div><h1>{e(c["n"])}</h1><div class="role">{e(c["role"])}</div></div><div class="vig"><b>{e(title)}</b>Kingdom Death: Monster<br>Fan-Vignette, Charakterbogen</div></div>
    <div class="stats">{st}</div>
    <div class="tracks">{tr}</div>
    <div class="cols"><div>{left}</div><div>{right}</div></div>
    <div class="verlauf"><h2>Im Verlauf der Vignette (von Hand eintragen)</h2><div class="vg">{"".join(f'<div class="vl"><span>{x}</span></div>' for x in ["Gear erhalten","Gear verloren","Fighting Arts","Abilities","Disorders","Severe Injuries","Notizen","Notizen"])}</div></div>
    </section>'''

def slips(cs):
    cs=[c for c in cs if c.get("secret")]
    if not cs: return ""
    def one(c):
        x=f'<div class="slip"><div class="fold">Geheimnis von {e(c["n"])} · nur für diese Figur, gefaltet austeilen</div><h2>Dein Geheimnis</h2><p>{e(c["secret"])}</p>'
        if c.get("sw"): x+=f'<p><b>Wann du es sagen darfst:</b> {e(c["sw"])}</p><p><b>Was es bewirkt:</b> {e(c["sx"])}</p><p class="sm">Vorher kein Wort und keine Andeutung. Ob du es dann sagst, entscheidest du. Erwähnst du es zu früh, verliert die Gruppe den Vorteil, dein Preis bleibt.</p>'
        else: x+='<p class="sm">Nur für dich. Ob und wann du es teilst, entscheidest du.</p>'
        return x+'</div>'
    return '<section class="page slips">'+"".join(one(c) for c in cs)+'</section>'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page()
        for k, (title, mon) in VIG.items():
            doc = f"<!DOCTYPE html><html lang=de><head><meta charset=utf-8><style>{CSS}</style></head><body>{''.join(sheet(k, c) for c in D['chars'][k])}{slips(D['chars'][k])}</body></html>"
            if LANG == "en":
                for a_, b_ in REPL_EN: doc = doc.replace(a_, b_)
            open(f"/home/claude/kdm-gm/sheets_{k}_{LANG}.html", "w").write(doc)
            await pg.goto(f"file:///home/claude/kdm-gm/sheets_{k}_{LANG}.html")
            name = f"kdm-{SLUG[k]}-{LANG}.pdf"
            await pg.pdf(path=f"/home/claude/kdm-gm/out/{name}", format="A4", print_background=True, margin={"top": "12mm", "bottom": "12mm", "left": "12mm", "right": "12mm"})
            if k == "witch":
                await pg.set_viewport_size({"width": 800, "height": 1130})
                await pg.screenshot(path="/tmp/sheet.png", full_page=False)
        await b.close()

asyncio.run(main())
