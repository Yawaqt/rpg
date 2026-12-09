"""Copy the built GM tools into the rpg site and add the site-only parts:
back link, Supabase scripts and campaign sync (?c=<campaign id>)."""
import re
GATE = r"""<style id="gatecss">body>*:not(#gate){visibility:hidden!important}#gate{position:fixed;inset:0;z-index:999;display:flex;align-items:center;justify-content:center;padding:20px;background:#0b0a09;color:#e9e2d2;font:16px/1.5 Inter,system-ui,sans-serif;text-align:center}#gate .box{max-width:460px}#gate h1{font:700 24px Cinzel,Georgia,serif;margin:0 0 10px}#gate a{display:inline-block;margin-top:14px;padding:10px 18px;border:1px solid #c9a35a;border-radius:10px;color:#e9e2d2;text-decoration:none;min-height:44px}#gateBadge{position:fixed;left:12px;bottom:12px;z-index:70;padding:4px 10px;border-radius:999px;background:#c9a35a;color:#1a1410;font:700 12px Inter,sans-serif}</style>
<script>
/* access gate: the GM screens are only for the game master of a campaign, or for admins (test mode) */
/* test links start completely fresh: own storage per link, wiped whenever the link is opened in a new tab (reloads keep progress) */
(function(){const t=new URLSearchParams(location.search).get("t");if(!t||!/^[0-9a-f-]{36}$/i.test(t))return;window.RPG_TL=t;
 try{if(!sessionStorage.getItem("tl-open-"+t)){Object.keys(localStorage).filter(k=>k.startsWith("tl-"+t+"-")).forEach(k=>localStorage.removeItem(k));sessionStorage.setItem("tl-open-"+t,"1")}}catch(e){}})();
(function(){const de=(navigator.language||"de").startsWith("de")||localStorage.getItem("rpg-lang")==="de";
 const T=de?{h:"Nur für die Spielleitung",chk:"Zugang wird geprüft …",login:"Melde dich an, um ein Szenario zu leiten. So bleibt die Geschichte für Spieler eine Überraschung.",noacc:"Dieses Szenario öffnest du als Spielleitung über deine Kampagne im Mitgliederbereich.",go:"Zum Mitgliederbereich",test:"Testmodus · Admin",link:"Testlink",bad:"Dieser Testlink ist abgelaufen oder ungültig. Frag die Person, die ihn dir geschickt hat, nach einem neuen."}:{h:"Game masters only",chk:"Checking access …",login:"Sign in to run a scenario. That keeps the story a surprise for players.",noacc:"Open this scenario as game master from your campaign in the member area.",go:"Go to the member area",test:"Test mode · admin",link:"Test link",bad:"This test link has expired or is invalid. Ask whoever sent it to you for a new one."};
 const show=(msg,link)=>{let g=document.getElementById("gate");if(!g){g=document.createElement("div");g.id="gate";document.body.prepend(g)}g.innerHTML=`<div class="box"><h1>${T.h}</h1><p>${msg}</p>${link?`<a href="../app/">${T.go}</a>`:""}</div>`};
 const open=badge=>{const g=document.getElementById("gate");if(g)g.remove();const c=document.getElementById("gatecss");if(c)c.remove();if(badge){const b=document.createElement("div");b.id="gateBadge";b.textContent=badge;document.body.appendChild(b)}};
 document.addEventListener("DOMContentLoaded",async()=>{show(T.chk);try{const sb=rpgClient();const q=new URLSearchParams(location.search),c=q.get("c"),dr=q.get("draft"),tk=q.get("t"),kdm=location.pathname.includes("/kdm/");
  const vid=()=>dr||(kdm?(location.hash.slice(1)||"lion"):(q.get("s")||"hollowmere"));
  const lock=()=>{const st=document.createElement("style");st.textContent="#tabs,.sctabs{display:none!important}";document.head.appendChild(st);const v0=vid();if(kdm)addEventListener("hashchange",()=>{if(vid()!==v0)show(T.noacc,true)})};
  if(tk){const {data:ok}=await sb.rpc("test_link_ok",{p_token:tk,p_vignette:vid()});if(ok){open(T.link);lock();return}show(T.bad,true);return}
  const {data:{session}}=await sb.auth.getSession();if(!session){show(T.login,true);return}
  const uid=session.user.id;
  const {data:p}=await sb.from("profiles").select("is_admin").eq("id",uid).maybeSingle();if(p&&p.is_admin){open(c?"":T.test);return}
  if(c){const {data}=await sb.from("campaign_gm").select("campaign_id").eq("campaign_id",c).maybeSingle();if(data){open();lock();return}}
  if(dr){const {data}=await sb.from("vignettes").select("owner").eq("id",dr).maybeSingle();if(data&&data.owner===uid){open();lock();return}}
  show(T.noacc,true)}catch(e){show(T.login,true)}})})();
</script>
"""
HEAD_JS = '<script src="../assets/vendor/supabase.min.js"></script>\n<script src="../assets/sb.js"></script>\n<script src="../assets/vg.js"></script>\n'+GATE+'</head>'
BACK = '<div style="margin:12px max(4vw,16px) 0;font:600 14px Inter,sans-serif"><a href="../" style="color:#a7a293;text-decoration:none;display:inline-flex;align-items:center;min-height:36px">← Monolith RPG</a></div>\n'
LEGAL = '<p class="legal" style="margin:6px 0 0;font-size:13px"><a href="../impressum.html" style="color:#9a9384">Impressum</a> · <a href="../datenschutz.html" style="color:#9a9384">Datenschutz / Privacy</a></p>'
BANNER = r'''
const campBar=(m,warn)=>{let b=document.getElementById("campBar");if(!b){b=document.createElement("div");b.id="campBar";document.body.prepend(b)}b.style.cssText="position:sticky;top:0;z-index:60;padding:8px max(4vw,16px);font:600 14px Inter,sans-serif;border-bottom:1px solid "+(warn?"#d0564b;background:#3a1d1a;color:#ffd9d4":"#e8b54a;background:#2b2615;color:#fbecc4");b.innerHTML=m};
const campT=(de,en)=>((typeof lang!=="undefined"&&lang==="en")?en:de);
'''

def common(s):
    import re as _re
    s = _re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\n?', '', s)
    s = _re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">', '<link href="../assets/fonts/fonts.css" rel="stylesheet">', s)
    s = s.replace('</head>', '<link rel="icon" href="../favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">\n<meta property="og:image" content="https://rpg.monolith40k.at/assets/og.png">\n<meta name="twitter:card" content="summary_large_image">\n' + HEAD_JS, 1)
    assert '<header class="top">' in s
    s = s.replace('<header class="top">', BACK + '<header class="top">', 1)
    if 'id="foot"></p>' in s: s = s.replace('id="foot"></p>', 'id="foot"></p>' + LEGAL, 1)
    elif 'id="foot">' in s: s = s.replace('</footer>', LEGAL + '</footer>', 1)
    s = s.replace('<script>\n{\n', '<script>\n{\nconst CAMP=new URLSearchParams(location.search).get("c");\n', 1)
    return s

def dh():
    s = open('/home/claude/dh/index.html').read()
    s = common(s)
    a = ';\nconst SIDS=Object.keys(SC);'
    assert a in s
    s = s.replace(a, ';\nconst __builtIn=Object.keys(SC);if(window.RPGVG){RPGVG.applyDh(SC);RPGVG.applyCards("daggerheart",SC)}\nconst SIDS=Object.keys(SC);const __wip=k=>(window.RPG_WIP||[]).includes(k)&&!window.RPG_WIPOK;', 1)
    a = "if(!SC[SID])SID='hollowmere';"
    assert a in s
    s = s.replace(a, "if(!SC[SID]||__wip(SID))SID=SIDS.find(k=>!__wip(k))||'hollowmere';", 1)
    a = '<button data-sc="${k}" aria-pressed="${k===SID}">${esc(SC[k].L[lang].title)}</button>'
    assert a in s
    s = s.replace(a, '<button data-sc="${k}" aria-pressed="${k===SID}" ${__wip(k)?"disabled":""}>${esc(SC[k].L[lang].title)}${__wip(k)?" · WIP":""}</button>', 1)
    a = 'let S=all.s||fresh();'
    assert a in s
    s = s.replace(a, 'let S=CAMP?fresh():(all.s||fresh());', 1)
    a = 'const save=()=>{all.s=S;'
    assert a in s
    s = s.replace(a, 'const save=()=>{if(CAMP){all.lang=lang;all.view=view;try{const o=JSON.parse(localStorage.getItem(KEY)||"{}");o.lang=lang;o.view=view;localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}window.__campSave&&window.__campSave();return}all.s=S;', 1)
    sync = BANNER + r'''
if(CAMP){
 if(!window.rpgClient){campBar(campT("Kampagnen-Verbindung nicht verfügbar.","Campaign connection unavailable."),1)}else{
 const sb=rpgClient();let ready=false,tm=null;const last={};
 const pick=p=>({hope:p.hope,hp:p.hp,stress:p.stress,armor:p.armor,items:p.items,conds:p.conds});
 const applySheets=rows=>{rows.forEach(r=>{const i=PCS.indexOf(r.pc);if(i<0)return;const d=r.data||{},p=S.pcs[i];["hope","hp","stress","armor"].forEach(k=>{if(typeof d[k]==="number")p[k]=d[k]});if(Array.isArray(d.items))p.items=[...d.items];if(Array.isArray(d.conds))p.conds=[...d.conds];last[r.pc]=JSON.stringify(pick(p))})};
 (async()=>{
  const {data:{session}}=await sb.auth.getSession();
  if(!session){campBar(campT('Für die Kampagne bitte zuerst <a href="../app/">anmelden</a>.','Please <a href="../app/">sign in</a> first to open the campaign.'),1);return}
  const [c,g,sh]=await Promise.all([sb.from("campaigns").select("name").eq("id",CAMP).maybeSingle(),sb.from("campaign_gm").select("state").eq("campaign_id",CAMP).maybeSingle(),sb.from("sheets").select("pc,data").eq("campaign_id",CAMP)]);
  if(!g.data){campBar(campT("Nur die Spielleitung dieser Kampagne kann das GM-Werkzeug öffnen.","Only this campaign's game master can open the GM tool."),1);return}
  (sh.data||[]).forEach(r=>{if(r.data&&r.data.own)injectPc({...r.data.own,n:r.pc,fromSheet:true})});const st=g.data.state||{};S=Object.assign(fresh(),st);initParty();S.pcs=fresh().pcs;applySheets(sh.data||[]);ready=true;
  campBar(campT("Kampagne: ","Campaign: ")+(c.data?c.data.name.replace(/[<>&]/g,""):"")+campT(" · wird live gespeichert · ",' · saved live · ')+'<a href="../app/#c='+CAMP+'">'+campT("zur Kampagne","back to campaign")+'</a>');
  render();
  sb.channel("gm-"+CAMP).on("postgres_changes",{event:"UPDATE",schema:"public",table:"sheets",filter:"campaign_id=eq."+CAMP},p=>{if(p.new){applySheets([p.new]);render()}}).on("postgres_changes",{event:"INSERT",schema:"public",table:"sheets",filter:"campaign_id=eq."+CAMP},p=>{const r=p.new;if(!r)return;if(r.data&&r.data.own&&!PCS.includes(r.pc)){const i=injectPc({...r.data.own,n:r.pc,fromSheet:true});S.pcs.push(pcState(C.pcs[i]))}applySheets([r]);render()}).subscribe();
 })();
 window.__campSave=()=>{if(!ready)return;clearTimeout(tm);tm=setTimeout(async()=>{const st={...S};delete st.pcs;await sb.from("campaign_gm").update({state:st}).eq("campaign_id",CAMP);{const pr={act:S.act,ch:S.ch||{},own:S.own||{},pick:S.pick||{},out:S.out||null,ended:S.ended||null,show:S.show||null,seen:S.seen||[]};const pj=JSON.stringify(pr);if(pj!==window.__lastPr){window.__lastPr=pj;await sb.from("campaigns").update({progress:pr}).eq("id",CAMP)}}
  for(let i=0;i<PCS.length;i++){const pk=pick(S.pcs[i]),js=JSON.stringify(pk);if(js===last[PCS[i]])continue;last[PCS[i]]=js;
   const cur=await sb.from("sheets").select("data").eq("campaign_id",CAMP).eq("pc",PCS[i]).maybeSingle();
   await sb.from("sheets").update({data:{...((cur.data&&cur.data.data)||{}),...pk}}).eq("campaign_id",CAMP).eq("pc",PCS[i])}},600)};
 }}
'''
    a = '\nrender();\n}\n</script>'
    assert s.count(a) == 1
    s = s.replace(a, '\n' + sync + 'render();\n}\n</script>', 1)
    s = s.replace('\nrender();\n}\n</script>', '\nrender();\nif(window.RPGVG)RPGVG.watch("daggerheart",__builtIn);\n}\n</script>', 1)
    s = s.replace('<a href="../" style="color:#a7a293', '<a href="../#daggerheart" style="color:#a7a293', 1)
    open('/home/claude/rpg/daggerheart/index.html', 'w').write(s)

def kdm():
    s = open('/home/claude/kdm-gm/index.html').read()
    s = common(s)
    a = '\nconst TIPS='
    assert a in s
    i = s.index(a); j = s.index(';\n', i) + 2
    s = s[:j] + 'const __builtIn=Object.keys(A.de);if(window.RPGVG){RPGVG.applyKdm(A,D,MODS,TIPS);RPGVG.applyCards("kdm",TIPS)}\n' + s[j:]
    a = 'let cur=all._cur&&A.de[all._cur]?all._cur:"lion";'
    assert a in s
    s = s.replace(a, 'let cur=all._cur&&A.de[all._cur]?all._cur:(A.de.lion?"lion":Object.keys(A.de)[0]);', 1)
    a = 'let cur=all._cur&&A.de[all._cur]?all._cur:(A.de.lion?"lion":Object.keys(A.de)[0]);'
    s = s.replace(a, a + '\nconst __wip=k=>(window.RPG_WIP||[]).includes(k)&&!window.RPG_WIPOK;if(__wip(cur))cur=Object.keys(A.de).find(k=>!__wip(k))||cur;\n{const h=(location.hash||"").slice(1);if(A.de[h]&&!__wip(h))cur=h;}\nif(CAMP){const keep={_lang:all._lang,_view:all._view};all=keep;}', 1)
    a = 'const save=()=>{all._cur=cur;'
    assert a in s
    s = s.replace(a, 'const save=()=>{if(CAMP){try{const o=JSON.parse(localStorage.getItem(KEY)||"{}");o._lang=lang;o._view=view;localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}window.__campSave&&window.__campSave();return}all._cur=cur;', 1)
    a = 'document.addEventListener("input",e=>{const s=S();'
    assert a in s
    s = s.replace(a, 'window.addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(A.de[h]&&!CAMP&&!__wip(h)){cur=h;render()}});\n' + a, 1)
    sync = BANNER + r'''
if(CAMP){
 const tb=document.getElementById("tabs");if(tb)tb.style.display="none";
 if(!window.rpgClient){campBar(campT("Kampagnen-Verbindung nicht verfügbar.","Campaign connection unavailable."),1)}else{
 const sb=rpgClient();let ready=false,tm=null;const last={};
 const F=["stats","surv","ins","cou","und","gear","fa","ab","dis","lost","dead","years","young","goal"];
 const pick=x=>{const o={};F.forEach(k=>o[k]=x[k]);return o};
 const names=()=>D.de[cur].map(c=>c.n);
 const applySheets=rows=>{const s=S();rows.forEach(r=>{const i=names().indexOf(r.pc);if(i<0)return;const d=r.data||{},x=s.sv[i];F.forEach(k=>{if(d[k]!==undefined)x[k]=JSON.parse(JSON.stringify(d[k]))});last[r.pc]=JSON.stringify(pick(x))})};
 (async()=>{
  const {data:{session}}=await sb.auth.getSession();
  if(!session){campBar(campT('Für die Kampagne bitte zuerst <a href="../app/">anmelden</a>.','Please <a href="../app/">sign in</a> first to open the campaign.'),1);return}
  const [c,g,sh]=await Promise.all([sb.from("campaigns").select("name,vignette").eq("id",CAMP).maybeSingle(),sb.from("campaign_gm").select("state").eq("campaign_id",CAMP).maybeSingle(),sb.from("sheets").select("pc,data").eq("campaign_id",CAMP)]);
  if(!g.data||!c.data){campBar(campT("Nur die Spielleitung dieser Kampagne kann das GM-Werkzeug öffnen.","Only this campaign's game master can open the GM tool."),1);return}
  if(A.de[c.data.vignette])cur=c.data.vignette;
  const st=g.data.state||{};all[cur]=Object.assign(fresh(cur),st);all[cur].sv=fresh(cur).sv;applySheets(sh.data||[]);ready=true;
  campBar(campT("Kampagne: ","Campaign: ")+c.data.name.replace(/[<>&]/g,"")+campT(" · wird live gespeichert · ",' · saved live · ')+'<a href="../app/#c='+CAMP+'">'+campT("zur Kampagne","back to campaign")+'</a>');
  render();
  sb.channel("gm-"+CAMP).on("postgres_changes",{event:"UPDATE",schema:"public",table:"sheets",filter:"campaign_id=eq."+CAMP},p=>{if(p.new){applySheets([p.new]);render()}}).subscribe();
 })();
 window.__campSave=()=>{if(!ready)return;clearTimeout(tm);tm=setTimeout(async()=>{const s=S(),st={...s};delete st.sv;await sb.from("campaign_gm").update({state:st}).eq("campaign_id",CAMP);
  {const pr={act:s.act,ch:s.ch||{},own:s.own||{},pick:s.pick||{},out:s.out||null,holder:s.holder==null?null:(s.holder>=0?(D.de[cur][s.holder]||{}).n||null:""),maps:Object.fromEntries(Object.entries(s.maps||{}).map(([k,v])=>[k,{rev:v.rev||[],vis:v.vis||[]}])),show:s.show||null,seen:s.seen||[],ended:s.ended||null};const pj=JSON.stringify(pr);if(pj!==window.__lastPr){window.__lastPr=pj;await sb.from("campaigns").update({progress:pr}).eq("id",CAMP)}}
  const nm=names();for(let i=0;i<nm.length;i++){const pk=pick(s.sv[i]),js=JSON.stringify(pk);if(js===last[nm[i]])continue;last[nm[i]]=js;
   const cr=await sb.from("sheets").select("data").eq("campaign_id",CAMP).eq("pc",nm[i]).maybeSingle();
   await sb.from("sheets").update({data:{...((cr.data&&cr.data.data)||{}),...pk}}).eq("campaign_id",CAMP).eq("pc",nm[i])}},600)};
 }}
'''
    a = '\nrender();\n}\n</script>'
    assert s.count(a) == 1
    s = s.replace(a, '\n' + sync + 'render();\n}\n</script>', 1)
    s = s.replace('\nrender();\n}\n</script>', '\nrender();\nif(window.RPGVG)RPGVG.watch("kdm",__builtIn);\n}\n</script>', 1)
    s = s.replace('<a href="../" style="color:#a7a293', '<a href="../#kdm" style="color:#a7a293', 1)
    open('/home/claude/rpg/kdm/index.html', 'w').write(s)

def sync_src():
    """Copy the editable sources into the site (the admin editor loads originals from there)."""
    import shutil, glob, os
    for src, dst in [('/home/claude/kdm-gm', '/home/claude/rpg/src/kdm-gm'), ('/home/claude/dh', '/home/claude/rpg/src/dh')]:
        for f in glob.glob(src + '/**/*', recursive=True):
            rel = os.path.relpath(f, src)
            if os.path.isdir(f) or rel.startswith('out') or '__pycache__' in rel or rel == 'index.html' or rel.startswith('sheets_'):
                continue
            os.makedirs(os.path.dirname(dst + '/' + rel), exist_ok=True); shutil.copy(f, dst + '/' + rel)
    for f in ['deploy.py', 'export_data.py']: shutil.copy('/home/claude/' + f, '/home/claude/rpg/src/' + f)

dh(); kdm(); sync_src(); print("deployed")
