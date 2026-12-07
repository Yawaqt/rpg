/* EDITOR START */
/* Scenario editor for every member: guided steps, autosave, preview in the GM tool, submit for review.
   Content uses the same bilingual format as the built-in vignettes ("Deutsch ¦ English"). */
const ET={
de:{mine:"Meine Szenarien",editorBtn:"Szenario-Editor",mineKick:"Hier baust du eigene Szenarien. Sie bleiben privat, bis du sie einreichst und ein Admin sie freigibt.",newH:"Neues Szenario",sysQ:"Für welches Spiel?",startQ:"Womit beginnen?",blank:"Leere Vorlage",copyOf:"Kopie von",create:"Anlegen",none:"Du hast noch kein eigenes Szenario.",st:{draft:"Entwurf",submitted:"Eingereicht",published:"Veröffentlicht"},edit:"Bearbeiten",del:"Löschen",delSure:"Wirklich löschen?",preview:"Im Werkzeug ansehen",back:"← Meine Szenarien",saved:"Gespeichert",saving:"Speichert …",unsaved:"Nicht gespeichert",note:"Hinweis vom Admin",locked:"Veröffentlicht. Änderungen macht jetzt ein Admin für dich.",
steps:{kdm:["Start","Figuren","Eigene Karten","Akte","Showdown","Prüfen"],daggerheart:["Start","Figuren","Gegner & Countdowns","Akte","Finale","Prüfen"]},
enToggle:"Englische Texte auch eintragen",title:"Titel",sub:"Untertitel",subK:"Monster und Level, z. B. „White Lion · Level 1“",subD:"Kurzbeschreibung, z. B. „4 Charaktere auf Stufe 1 · etwa 3 Stunden“",blurb:"Klappentext für die Bibliothek",tag:"Etikett (z. B. Einsteiger)",facts:"Eckdaten, durch Komma getrennt (z. B. 4 Spieler, Level 1, 3 Std.)",cover:"Titelbild",
chars:"Figuren",addChar:"+ Figur",name:"Name",role:"Rolle",bg:"Hintergrund",voice:"Stimme und Auftreten",goal:"Persönliches Ziel",stats:"Werte",gear:"Ausrüstung",fa:"Fighting Arts",special:"Sonderregeln (eine pro Zeile)",wp:"Waffenspezialisierung",addCard:"Karte hinzufügen …",remove:"Entfernen",up:"Nach oben",down:"Nach unten",
items:"Eigene Karten der Vignette",itemsK:"Gegenstände und Fähigkeiten, die es nur in deinem Szenario gibt. Danach kannst du sie Figuren geben oder in Entscheidungen verteilen.",addItem:"+ Eigene Karte",itemName:"Name",itemNameEn:"Englischer Name",itemText:"Kartentext",
acts:"Akte",addAct:"+ Akt",act:"Akt",actTitle:"Titel des Akts",read:"Vorlesetext (Absätze mit Leerzeile trennen)",gm:"Hinweise für die Spielleitung (einer pro Zeile)",steps2:"Ablauf für die Spielleitung (ein Schritt pro Zeile)",npcs:"Nichtspielerfiguren",addNpc:"+ NSC",npcDesc:"Beschreibung",
choices:"Entscheidungen",addChoice:"+ Entscheidung",q:"Frage an die Gruppe",req:"Nur wenn",when:"Nur wenn vorher",whenAny:"immer",whenAns:"geantwortet wurde mit:",whenSpecial:"Sonderbedingung",reqNone:"immer",reqHas:"hat",opt:"Antwort",addOpt:"+ Antwort",optL:"Antwort",optE:"Was dann passiert (kurz)",fx:"Folgen",addFx:"+ Folge",
fxk:{kdm:{"+gear":"bekommt Karte","-gear":"verliert Karte","+fa":"bekommt Fighting Art","+dis":"bekommt Disorder","+ab":"bekommt Fähigkeit",surv:"Survival",ins:"Insanity",cou:"Courage",und:"Understanding",years:"Lebensjahre",stat:"Wert ändern",trk:"Tracker ändern",holder:"trägt das Bündel",mod:"Regel für den Showdown"},daggerheart:{"+item":"bekommt Gegenstand",hope:"Hope",stress:"Stress",hp:"Hit Points markieren",fear:"Fear der Spielleitung",cd:"Countdown ändern",foe:"Gegner im Finale",mod:"Regel für das Finale"}},
all:"Alle",groupPick:"Wahl der Gruppe",who:"Wer",val:"Wert",ruleText:"Regel",foeAdd:"+ dazu",foeRem:"− weg",
wenn:"Wenn die Spieler …",wennA:"… dann",addWenn:"+ Tipp",help:"Hilfe für die Spielleitung (optional)",
sd:"Showdown",sdTitle:"Titel",setup:"Aufbau und Hinweise (einer pro Zeile)",events:"Story-Ereignisse",addEvent:"+ Ereignis",evTr:"Auslöser",evN:"Name",evR:"Vorlesen",evX:"Wirkung",win:"Sieg (vorlesen)",lose:"Niederlage (vorlesen)",big:"Großer Sieg: Bedingung und Belohnung",camp:"Danach in der Kampagne (eine Zeile pro Punkt)",endQ:"Abschlussfrage an die Gruppe",
trackers:"Tracker (z. B. Laternenglut)",addTrk:"+ Tracker",tName:"Name",tStart:"Start",tMin:"Min",tMax:"Max",tLose:"Verloren ab (leer = nie)",tTick:"Pro Monster Phase ändern um",tHelp:"Erklärung",
pool:"Figur aus dem Vorrat wählen",poolK:"Optional. Ohne vorgefertigte Figuren bringen die Spieler eigene Charaktere mit und tragen sie zu Spielbeginn ein. Wenn du Figuren vorgeben willst, wähle fertige aus dem Vorrat und passe Namen und Geschichte an.",ownHint:"Tipp für mitgebrachte Charaktere: Gib Folgen an „Alle“ oder „Wahl der Gruppe“ statt an eine bestimmte Figur.",addPc:"Hinzufügen",pron:"Pronomen",look:"Aussehen",play:"So spielst du sie",conn:"Verbindung zu den anderen",
foes:"Gegner",addFoePool:"Gegner aus dem Vorrat",addFoeOwn:"+ Eigener Gegner",fType:"Typ",fDiff:"Difficulty",fHp:"HP",fStress:"Stress",fThr:"Schwellen (z. B. 7/13)",fAtk:"Angriffsbonus",fAtt:"Angriff (Name · Reichweite · Schaden)",fBp:"Battle Points",fDesc:"Beschreibung",fMot:"Motive",fF:"Fähigkeiten (eine pro Zeile)",
cds:"Countdowns",addCd:"+ Countdown",cKind:"Art",cStd:"Standard (läuft runter)",cProg:"Progress (die Gruppe arbeitet daran)",cAuto:"Sinkt automatisch bei jedem Aktionswurf",activeCds:"In diesem Akt aktive Countdowns",
fin:"Finale",enc:"Begegnung",encName:"Name der Begegnung",encFoes:"Gegner und Anzahl",encNote:"Hinweis zur Begegnung",reinf:"Verstärkung, die dazukommen kann",outWin:"Sieg",outCrack:"Teilerfolg",outLose:"Niederlage",outName:"Bezeichnung",outText:"Vorlesetext",after:"Danach (Frage an die Gruppe)",
check:"Prüfen",okAll:"Keine Probleme gefunden.",errs:"Muss behoben werden",warns:"Hinweise",submit:"Zur Freigabe einreichen",unsubmit:"Einreichung zurückziehen",submitted:"Eingereicht. Ein Admin schaut es sich an.",cantSubmit:"Erst die roten Punkte beheben.",
v:{title:"Titel fehlt.",noChar:"Mindestens eine Figur anlegen.",charName:"Eine Figur hat keinen Namen.",dupChar:n=>`Zwei Figuren heißen „${n}“.`,noAct:"Mindestens einen Akt anlegen.",actTitle:i=>`Akt ${i}: Titel fehlt.`,actRead:i=>`Akt ${i}: Vorlesetext fehlt.`,q:(i,j)=>`Akt ${i}, Entscheidung ${j}: Frage fehlt.`,opts:(i,j)=>`Akt ${i}, Entscheidung ${j}: mindestens zwei Antworten.`,optL:(i,j)=>`Akt ${i}, Entscheidung ${j}: eine Antwort ist leer.`,who:(w,where)=>`${where}: „${w}“ gibt es nicht mehr.`,lost:(w,c,where)=>`${where}: ${w} soll „${c}“ verlieren, bekommt die Karte aber vorher nie.`,noText:(c)=>`„${c}“ hat keinen Kartentext. Lege sie unter „Eigene Karten“ an oder bitte einen Admin, sie in die Kartensammlung aufzunehmen.`,win:"Sieg-Text fehlt.",lose:"Niederlage-Text fehlt.",sdRead:"Vorlesetext im Showdown fehlt.",noFoe:"Im Finale kämpfen noch keine Gegner.",trk:n=>`Tracker „${n}“: Start liegt nicht zwischen Min und Max.`,foeGone:(f,where)=>`${where}: Gegner „${f}“ gibt es nicht.`,cdGone:(f,where)=>`${where}: Countdown „${f}“ gibt es nicht.`,blurb:"Klappentext fehlt (für die Bibliothek).",whenGone:w=>`${w}: Die Bedingung verweist auf eine gelöschte Entscheidung.`,whenEmpty:w=>`${w}: Bei der Bedingung ist keine Antwort angehakt.`},
review:"Prüfung",publish:"Veröffentlichen",giveBack:"Zurück an Autor",giveBackPh:"Was soll noch geändert werden?",subH:"Von Mitgliedern eingereicht",draftsH:"Entwürfe von Mitgliedern",by:"von",wipOn:"Auf WIP",wipOff:"WIP aufheben",wipBadge:"WIP",openEd:"Im Editor öffnen"},
en:{mine:"My scenarios",editorBtn:"Scenario editor",mineKick:"Build your own scenarios here. They stay private until you submit them and an admin approves them.",newH:"New scenario",sysQ:"Which game?",startQ:"Start from",blank:"Blank template",copyOf:"Copy of",create:"Create",none:"You don't have a scenario of your own yet.",st:{draft:"Draft",submitted:"Submitted",published:"Published"},edit:"Edit",del:"Delete",delSure:"Really delete?",preview:"View in the tool",back:"← My scenarios",saved:"Saved",saving:"Saving…",unsaved:"Not saved",note:"Note from the admin",locked:"Published. An admin makes changes for you now.",
steps:{kdm:["Start","Characters","Own cards","Acts","Showdown","Check"],daggerheart:["Start","Characters","Adversaries & countdowns","Acts","Finale","Check"]},
enToggle:"Also enter English texts",title:"Title",sub:"Subtitle",subK:"Monster and level, e.g. “White Lion · Level 1”",subD:"Short description, e.g. “4 level-1 characters · about 3 hours”",blurb:"Blurb for the library",tag:"Label (e.g. Beginner)",facts:"Key facts, separated by commas (e.g. 4 players, Level 1, 3 h)",cover:"Cover",
chars:"Characters",addChar:"+ Character",name:"Name",role:"Role",bg:"Background",voice:"Voice and manner",goal:"Personal goal",stats:"Stats",gear:"Gear",fa:"Fighting arts",special:"Special rules (one per line)",wp:"Weapon proficiency",addCard:"Add card…",remove:"Remove",up:"Move up",down:"Move down",
items:"The vignette's own cards",itemsK:"Items and abilities that only exist in your scenario. You can then give them to characters or hand them out in decisions.",addItem:"+ Own card",itemName:"Name",itemNameEn:"English name",itemText:"Card text",
acts:"Acts",addAct:"+ Act",act:"Act",actTitle:"Act title",read:"Read-aloud text (separate paragraphs with a blank line)",gm:"Notes for the GM (one per line)",steps2:"Steps for the GM (one per line)",npcs:"Non-player characters",addNpc:"+ NPC",npcDesc:"Description",
choices:"Decisions",addChoice:"+ Decision",q:"Question to the group",req:"Only if",when:"Only if earlier",whenAny:"always",whenAns:"was answered with:",whenSpecial:"Special condition",reqNone:"always",reqHas:"has",opt:"Answer",addOpt:"+ Answer",optL:"Answer",optE:"What happens (short)",fx:"Effects",addFx:"+ Effect",
fxk:{kdm:{"+gear":"gains card","-gear":"loses card","+fa":"gains fighting art","+dis":"gains disorder","+ab":"gains ability",surv:"Survival",ins:"Insanity",cou:"Courage",und:"Understanding",years:"Years",stat:"Change stat",trk:"Change tracker",holder:"carries the bundle",mod:"Rule for the showdown"},daggerheart:{"+item":"gains item",hope:"Hope",stress:"Stress",hp:"Mark hit points",fear:"GM Fear",cd:"Change countdown",foe:"Adversary in the finale",mod:"Rule for the finale"}},
all:"All",groupPick:"Group's choice",who:"Who",val:"Value",ruleText:"Rule",foeAdd:"+ add",foeRem:"− remove",
wenn:"If the players…",wennA:"…then",addWenn:"+ Tip",help:"Help for the GM (optional)",
sd:"Showdown",sdTitle:"Title",setup:"Setup and notes (one per line)",events:"Story events",addEvent:"+ Event",evTr:"Trigger",evN:"Name",evR:"Read aloud",evX:"Effect",win:"Victory (read aloud)",lose:"Defeat (read aloud)",big:"Great victory: condition and reward",camp:"Afterwards in the campaign (one line per point)",endQ:"Closing question to the group",
trackers:"Trackers (e.g. lantern glow)",addTrk:"+ Tracker",tName:"Name",tStart:"Start",tMin:"Min",tMax:"Max",tLose:"Lost at (empty = never)",tTick:"Change per monster phase",tHelp:"Explanation",
pool:"Pick a character from the pool",poolK:"Optional. Without ready-made characters, the players bring their own and enter them when the game starts. If you want to provide characters, pick ready-made ones from the pool and adapt name and story.",ownHint:"Tip for brought characters: give effects to “All” or “Group's choice” instead of a specific character.",addPc:"Add",pron:"Pronouns",look:"Look",play:"How to play them",conn:"Connection to the others",
foes:"Adversaries",addFoePool:"Adversary from the pool",addFoeOwn:"+ Own adversary",fType:"Type",fDiff:"Difficulty",fHp:"HP",fStress:"Stress",fThr:"Thresholds (e.g. 7/13)",fAtk:"Attack bonus",fAtt:"Attack (name · range · damage)",fBp:"Battle points",fDesc:"Description",fMot:"Motives",fF:"Features (one per line)",
cds:"Countdowns",addCd:"+ Countdown",cKind:"Kind",cStd:"Standard (runs down)",cProg:"Progress (the group works on it)",cAuto:"Ticks down on every action roll",activeCds:"Countdowns active in this act",
fin:"Finale",enc:"Encounter",encName:"Encounter name",encFoes:"Adversaries and number",encNote:"Note on the encounter",reinf:"Reinforcements that can join",outWin:"Victory",outCrack:"Partial success",outLose:"Defeat",outName:"Label",outText:"Read-aloud text",after:"Afterwards (question to the group)",
check:"Check",okAll:"No problems found.",errs:"Must be fixed",warns:"Notes",submit:"Submit for review",unsubmit:"Withdraw submission",submitted:"Submitted. An admin will take a look.",cantSubmit:"Fix the red points first.",
v:{title:"Title is missing.",noChar:"Add at least one character.",charName:"A character has no name.",dupChar:n=>`Two characters are called “${n}”.`,noAct:"Add at least one act.",actTitle:i=>`Act ${i}: title is missing.`,actRead:i=>`Act ${i}: read-aloud text is missing.`,q:(i,j)=>`Act ${i}, decision ${j}: question is missing.`,opts:(i,j)=>`Act ${i}, decision ${j}: needs at least two answers.`,optL:(i,j)=>`Act ${i}, decision ${j}: an answer is empty.`,who:(w,where)=>`${where}: “${w}” no longer exists.`,lost:(w,c,where)=>`${where}: ${w} should lose “${c}” but never gets the card before.`,noText:(c)=>`“${c}” has no card text. Add it under “Own cards” or ask an admin to add it to the card library.`,win:"Victory text is missing.",lose:"Defeat text is missing.",sdRead:"Read-aloud text in the showdown is missing.",noFoe:"No adversaries fight in the finale yet.",trk:n=>`Tracker “${n}”: start is not between min and max.`,foeGone:(f,where)=>`${where}: adversary “${f}” doesn't exist.`,cdGone:(f,where)=>`${where}: countdown “${f}” doesn't exist.`,blurb:"Blurb is missing (for the library).",whenGone:w=>`${w}: the condition points to a deleted decision.`,whenEmpty:w=>`${w}: no answer is ticked in the condition.`},
review:"Review",publish:"Publish",giveBack:"Return to author",giveBackPh:"What should still change?",subH:"Submitted by members",draftsH:"Members' drafts",by:"by",wipOn:"Set WIP",wipOff:"Clear WIP",wipBadge:"WIP",openEd:"Open in editor"}};
const et=()=>ET[lang];
const SEP2=" ¦ ";
const Ls=(s,i)=>RPGVG.sp(s||"")[i]||"";
const Lj=(de,en)=>(en&&en.trim()&&en.trim()!==de.trim())?de.trim()+SEP2+en.trim():de.trim();
const slug=s=>(s||"").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"").replace(/ß/g,"ss").replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"").slice(0,40)||"szenario";
const rid=()=>Math.random().toString(36).slice(2,6);
const KSTATS=["Movement","Accuracy","Strength","Evasion","Luck","Speed"];
const DHTYPES=["Bruiser","Standard","Minion (4)","Leader","Ranged","Skulk","Solo","Horde (2)","Support","Social"];
let E=null,POOL=null,MINE=[];
// ---------- templates ----------
const gmx0=()=>({wenn:[],dial:{leichter:[],haerter:[]},desc:[]});
function kdmChar(n){return {n,role:"",bg:"",voice:"",goal:"",stats:{Movement:5,Accuracy:0,Strength:0,Evasion:0,Luck:0,Speed:0},surv:1,ins:0,cou:0,und:0,wp:"–",gear:["Founding Stone","Cloth"],fa:[],special:["Survival-Aktionen: Dodge, Encourage. ¦ Survival actions: Dodge, Encourage."]}}
function kdmBlank(id){return {id,name:"",sub:"",trackers:[],items:{},tips:{},
  chars:["Survivor 1","Survivor 2","Survivor 3","Survivor 4"].map(kdmChar),
  acts:[{t:"",read:[""],gm:[],choices:[{q:"",opts:[{l:"",e:"",fx:[]},{l:"",e:"",fx:[]}]}],gmx:gmx0()},
        {t:"",show:true,final:true,read:[""],gm:[],events:[],win:[""],lose:[""],big:"",camp:[],name:"",gmx:gmx0()}]}}
function dhBlank(pool){const pcs=[];const c={title:"",sub:"",pcs:[],feat:{},cards:{},items:{},acts:[],gmx:[],cds:{},foes:{}};
  pcs.forEach(p=>addPoolPc(c,p));
  const f=pool.foes[0];if(f)c.foes[f.k]=JSON.parse(JSON.stringify(f.o));
  c.acts=[{t:"",kind:"story",read:[""],steps:[],npcs:[],choices:[],cds:[]},
          {t:"",kind:"final",read:[""],steps:[],npcs:[],enc:{name:"",foes:f?[[f.k,1]]:[],note:""},events:[],win:[""],cracked:[""],lose:[""],outs:{win:"Sieg ¦ Victory",cracked:"Teilerfolg ¦ Partial success",lose:"Niederlage ¦ Defeat"},after:"",cds:[],addFoes:[]}];
  c.gmx=[gmx0(),gmx0()];return c}
async function loadPool(){if(POOL)return POOL;const ids=["hollowmere","ashgrove","saltmarrow"];const srcs=await Promise.all(ids.map(id=>fetch(`../src/dh/sc/${id}.json`).then(r=>r.json()).catch(()=>null)));
  POOL={pcs:[],foes:[]};const seenF=new Set();
  srcs.forEach((s,k)=>{if(!s)return;const from=Ls(s.title,lang==="de"?0:1);
    s.pcs.forEach(p=>POOL.pcs.push({p,from,src:s,base:srcs[0]}));
    Object.entries(s.foes||{}).forEach(([fk,o])=>{if(seenF.has(fk))return;seenF.add(fk);POOL.foes.push({k:fk,o,from})})});
  return POOL}
function addPoolPc(c,entry){const p=JSON.parse(JSON.stringify(entry.p));let n=p.n,i=2;while(c.pcs.some(x=>x.n===n))n=p.n+" "+(i++);p.n=n;c.pcs.push(p);
  const copy=d=>{for(const k of (d==="feat"?p.features:d==="cards"?p.cards:p.items)||[]){const t=(entry.src[d]||{})[k]||(entry.base&&(entry.base[d]||{})[k]);if(t&&!c[d][k])c[d][k]=t}};copy("feat");copy("cards");copy("items")}
// ---------- path helpers ----------
const getP=(o,p)=>p.split(".").reduce((a,k)=>a==null?a:a[k],o);
function setP(o,p,v){const ks=p.split(".");const last=ks.pop();const t=ks.reduce((a,k)=>a[k],o);t[last]=v}
// ---------- list / routing ----------
async function viewMine(){const tt=et();$("view").innerHTML=`<p class="loading">…</p>`;
  const {data,error}=await sb.from("vignettes").select("id,system,status,meta,updated_at,review_note,owner").eq("owner",ME.id).order("updated_at",{ascending:false});
  if(error){$("view").innerHTML=`<p class="msg err">${esc(errText(error))}</p>`;return}MINE=data||[];if(!VIG.length)await loadVig();
  const tpl=VIG.filter(v=>v.status!=="draft"&&v.status!=="submitted");
  $("view").innerHTML=`<p><a class="btn sm" href="#">${t().back}</a></p><h1>${tt.mine}</h1><p class="kick">${tt.mineKick}</p>
  <div class="atable" style="margin-top:16px">${MINE.length?MINE.map(r=>`<div class="arow"><div class="acell grow"><b>${esc((r.meta.title||{})[lang]||r.id)}</b> <span class="role ${r.status==="published"?"gm":""}">${tt.st[r.status]}</span> <small>${r.system==="kdm"?"KDM":"Daggerheart"}</small>${r.review_note?`<br><small><b>${tt.note}:</b> ${esc(r.review_note)}</small>`:""}</div>
   <div class="acell"><small>${fmtD(r.updated_at)}</small></div><div class="acell acts">${r.status!=="published"?`<a class="btn sm gold" href="#edit=${r.id}">${tt.edit}</a>`:""}<a class="btn sm" target="_blank" rel="noopener" href="${previewHref(r)}">${tt.preview}</a>${r.status!=="published"?`<button class="btn sm red" data-edel="${r.id}">${E&&E.arm===r.id?tt.delSure:tt.del}</button>`:""}</div></div>`).join(""):`<p class="empty">${tt.none}</p>`}</div>
  <form class="panel form" id="newScen" style="margin-top:22px;max-width:620px"><h3>${tt.newH}</h3>
   <label>${tt.sysQ}<select id="nsSys"><option value="kdm">Kingdom Death: Monster</option><option value="daggerheart">Daggerheart</option></select></label>
   <label>${tt.startQ}<select id="nsFrom"></select></label><button class="btn gold" type="submit">${tt.create}</button><p class="kick" id="nsMsg"></p></form>`;
  const fill=()=>{const sys=$("nsSys").value;$("nsFrom").innerHTML=`<option value="">${tt.blank}</option>`+tpl.filter(v=>v.system===sys).map(v=>`<option value="${esc(v.id)}">${tt.copyOf} ${esc(v.title[lang])}</option>`).join("")};fill();$("nsSys").onchange=fill}
const previewHref=r=>r.system==="kdm"?`../kdm/?draft=${r.id}#${r.id}`:`../daggerheart/?draft=${r.id}&s=${r.id}`;
async function createScenario(){const tt=et(),sys=$("nsSys").value,from=$("nsFrom").value;$("nsMsg").textContent=tt.saving;
  let content,meta,title="";
  if(from){const v=vig(from);try{content=JSON.parse(JSON.stringify(await vgContent(v)))}catch(e){$("nsMsg").textContent=errText(e);return}title=v.title.de;
    meta={title:{de:`${v.title.de} (Kopie)`,en:`${v.title.en} (copy)`},blurb:v.blurb||{de:"",en:""},tag:{de:"",en:""},meta:v.meta||{de:[],en:[]},cover:v.cover||"grave"}}
  else meta={title:{de:"",en:""},blurb:{de:"",en:""},tag:{de:"",en:""},meta:{de:[],en:[]},cover:sys==="kdm"?"lion":"bell"};
  const id="u-"+slug(title||(lang==="de"?"szenario":"scenario"))+"-"+rid();
  if(!from)content=sys==="kdm"?kdmBlank(id):dhBlank(await loadPool());
  if(sys==="kdm"){content.id=id;if(from)content.name=Lj(meta.title.de,meta.title.en)}else if(from)content.title=Lj(meta.title.de,meta.title.en);
  meta.href=sys==="kdm"?`kdm/#${id}`:`daggerheart/?s=${id}`;
  const {error}=await sb.from("vignettes").insert({id,system:sys,owner:ME.id,hidden:true,status:"draft",position:1000,meta,content});
  if(error){$("nsMsg").textContent=errText(error);return}location.hash="#edit="+id}
async function viewEdit(id){const tt=et();$("view").innerHTML=`<p class="loading">…</p>`;
  const {data,error}=await sb.from("vignettes").select("*").eq("id",id).maybeSingle();
  if(error||!data){$("view").innerHTML=`<p class="msg err">${esc(errText(error||"not found"))}</p><p><a class="btn" href="#mine">${tt.back}</a></p>`;return}
  if(data.system==="daggerheart")await loadPool();
  E={row:data,c:data.content,meta:data.meta,step:E&&E.row&&E.row.id===id?E.step:0,en:E?E.en:false,saveState:"saved",arm:null};
  if(data.system==="daggerheart"){while(E.c.gmx.length<E.c.acts.length)E.c.gmx.push(gmx0())}
  setWorld(data.system);renderEdit()}
const canEdit=()=>E&&(E.row.status!=="published"||ADMIN);
// ---------- field builders ----------
function fT(label,path,opt={}){// bilingual text; path into content (or "meta:" prefix)
  const tt=et(),v=readV(path),de=Ls(v,opt.swap?1:0),en=Ls(v,opt.swap?0:1),isEn=E.en&&!opt.mono,area=opt.area;
  const one=(lv,val,suffix)=>area?`<textarea data-ep="${esc(path)}" data-el="${lv}" ${opt.swap?'data-swap="1"':""} rows="${opt.rows||3}" maxlength="${opt.max||4000}">${esc(val)}</textarea>`:`<input type="text" data-ep="${esc(path)}" data-el="${lv}" ${opt.swap?'data-swap="1"':""} value="${esc(val)}" maxlength="${opt.max||300}" ${opt.ph?`placeholder="${esc(opt.ph)}"`:""}>`;
  return `<label class="ef">${esc(label)}${opt.hint?`<small>${esc(opt.hint)}</small>`:""}${one(0,de)}${isEn?`<span class="enl">EN</span>${one(1,en)}`:""}</label>`}
function fLines(label,path,opt={}){// array of bilingual strings, one per line (or paragraph)
  const arr=readV(path)||[],sepr=opt.para?"\n\n":"\n";const de=arr.map(x=>Ls(x,0)).join(sepr),en=arr.map(x=>Ls(x,1)===Ls(x,0)?"":Ls(x,1)).join(sepr);
  return `<label class="ef">${esc(label)}<textarea data-ep="${esc(path)}" data-el="0" data-lines="${opt.para?"p":"l"}" rows="${opt.rows||4}">${esc(de)}</textarea>${E.en?`<span class="enl">EN</span><textarea data-ep="${esc(path)}" data-el="1" data-lines="${opt.para?"p":"l"}" rows="${opt.rows||4}">${esc(en)}</textarea>`:""}</label>`}
function fNum(label,path,opt={}){const v=readV(path);return `<label class="ef num">${esc(label)}<input type="number" data-ep="${esc(path)}" data-num="1" value="${v==null?"":v}" ${opt.min!=null?`min="${opt.min}"`:""} ${opt.max!=null?`max="${opt.max}"`:""} ${opt.empty?'data-empty="1"':""}></label>`}
function fRaw(label,path,opt={}){const v=readV(path);return `<label class="ef">${esc(label)}<input type="text" data-ep="${esc(path)}" data-raw="1" value="${esc(v==null?"":v)}" maxlength="${opt.max||120}" ${opt.list?`list="${opt.list}"`:""}></label>`}
const readV=p=>p.startsWith("meta:")?metaGet(p.slice(5)):getR(p);
function metaGet(k){const m=E.meta;if(k==="facts")return Lj((m.meta&&m.meta.de||[]).join(", "),(m.meta&&m.meta.en||[]).join(", "));const o=m[k]||{};return Lj(o.de||"",o.en||"")}
function metaSet(k,i,val){const m=E.meta;if(k==="facts"){m.meta=m.meta||{de:[],en:[]};m.meta[i?"en":"de"]=val.split(",").map(s=>s.trim()).filter(Boolean);if(!i&&!E.en)m.meta.en=m.meta.de.slice();return}
  m[k]=m[k]||{de:"",en:""};const oldDe=m[k].de||"";m[k][i?"en":"de"]=val;if(!i&&(!m[k].en||m[k].en===oldDe))m[k].en=val;
  if(k==="title"){const t=Lj(m.title.de,m.title.en);if(E.row.system==="kdm")E.c.name=t;else E.c.title=t}}
const btn=(lab,attrs,cls="")=>`<button type="button" class="btn sm ${cls}" ${attrs}>${lab}</button>`;
const ctrl=(arrPath,i,len)=>`<span class="ectl">${btn("↑",`data-ea="up" data-p="${arrPath}" data-i="${i}" aria-label="${et().up}" ${i===0?"disabled":""}`)}${btn("↓",`data-ea="down" data-p="${arrPath}" data-i="${i}" aria-label="${et().down}" ${i===len-1?"disabled":""}`)}${btn("✕",`data-ea="del" data-p="${arrPath}" data-i="${i}" aria-label="${et().remove}"`,"red")}</span>`;
// ---------- render ----------
function renderEdit(){const tt=et(),sys=E.row.system,steps=tt.steps[sys];
  const title=E.meta.title&&E.meta.title[lang]||E.meta.title&&E.meta.title.de||E.row.id;
  let h=`<p class="ehead"><a class="btn sm" href="${ADMIN&&E.row.owner!==ME.id?"#admin/vg":"#mine"}">${tt.back}</a><span class="esave" id="esave">${tt[E.saveState]}</span></p>
  <h1>${esc(title)}</h1><p class="kick">${sys==="kdm"?"Kingdom Death: Monster":"Daggerheart"} · <span class="role ${E.row.status==="published"?"gm":""}">${tt.st[E.row.status]}</span>${E.row.review_note?` · <b>${tt.note}:</b> ${esc(E.row.review_note)}`:""}</p>
  ${!canEdit()?`<p class="msg">${tt.locked}</p>`:""}
  <nav class="esteps" aria-label="Steps">${steps.map((s,i)=>`<button type="button" class="${i===E.step?"on":""}" data-estep="${i}" aria-current="${i===E.step?"step":"false"}"><span>${i+1}</span>${esc(s)}</button>`).join("")}</nav>
  <label class="entog"><input type="checkbox" id="enTog" ${E.en?"checked":""}> ${tt.enToggle}</label>
  <div class="ebody ${canEdit()?"":"ro"}" id="ebody">${stepHtml()}</div>
  <div class="enav">${E.step>0?btn("← "+steps[E.step-1],`data-estep="${E.step-1}"`):"<span></span>"}${E.step<steps.length-1?btn(steps[E.step+1]+" →",`data-estep="${E.step+1}"`,"gold"):""}</div>
  <datalist id="kcards">${cardNames().map(n=>`<option value="${esc(n)}">`).join("")}</datalist>`;
  $("view").innerHTML=h}
function cardNames(){if(E.row.system!=="kdm")return [];const s=new Set([...Object.keys(KD.tips.de||{}),...CARDS.filter(c=>c.system==="kdm").map(c=>c.name),...Object.keys(E.c.items||{}).map(k=>Ls(k,0))]);return [...s].sort()}
function stepHtml(){const sys=E.row.system,s=E.step;
  if(s===0)return stepStart();if(s===5)return stepCheck();
  if(sys==="kdm")return [null,kdmChars,kdmItems,()=>actsHtml(false),kdmShowdown][s]();
  return [null,dhChars,dhFoes,()=>actsHtml(false),dhFinale][s]()}
function stepStart(){const tt=et(),sys=E.row.system;
  return `<section class="panel eform">${fT(tt.title,"meta:title",{max:120})}${fT(tt.sub,sys==="kdm"?"sub":"sub",{hint:sys==="kdm"?tt.subK:tt.subD,max:160})}
  ${fT(tt.blurb,"meta:blurb",{area:true,rows:3,max:600})}<div class="pair">${fT(tt.tag,"meta:tag",{max:40})}${fT(tt.facts,"meta:facts",{max:200})}</div>
  <label class="ef">${tt.cover}<div class="covers">${COVERS.map(c=>`<button type="button" data-cover="${c}" class="${E.meta.cover===c?"on":""}">${c}</button>`).join("")}</div></label></section>`}
// ----- KDM -----
function kdmChars(){const tt=et(),cs=E.c.chars;
  return `<p class="kick">${tt.chars}: ${cs.length}</p>`+cs.map((c,i)=>`<section class="panel eform"><div class="erow"><h3>${esc(c.n||"?")}</h3>${ctrl("chars",i,cs.length)}</div>
   <div class="pair"><label class="ef">${tt.name}<input type="text" data-rename="${i}" value="${esc(c.n)}" maxlength="40"></label>${fT(tt.role,`chars.${i}.role`,{max:120})}</div>
   ${fT(tt.bg,`chars.${i}.bg`,{area:true,rows:3})}<div class="pair">${fT(tt.voice,`chars.${i}.voice`,{area:true,rows:2})}${fT(tt.goal,`chars.${i}.goal`,{area:true,rows:2})}</div>
   <div class="ef"><span>${tt.stats}</span><div class="stats6">${KSTATS.map(k=>fNum(k,`chars.${i}.stats.${k}`)).join("")}${fNum("Survival",`chars.${i}.surv`,{min:0})}${fNum("Insanity",`chars.${i}.ins`,{min:0})}${fNum("Courage",`chars.${i}.cou`,{min:0})}${fNum("Underst.",`chars.${i}.und`,{min:0})}</div></div>
   ${chipList(tt.gear,`chars.${i}.gear`)}${chipList(tt.fa,`chars.${i}.fa`)}
   <div class="pair">${fRaw(tt.wp,`chars.${i}.wp`)}<span></span></div>${fLines(tt.special,`chars.${i}.special`,{rows:3})}</section>`).join("")+
   (cs.length<6?btn(tt.addChar,`data-ea="add" data-p="chars" data-tpl="kchar"`,"gold"):"")}
function chipList(label,path){const tt=et(),arr=getP(E.c,path)||[];
  return `<div class="ef"><span>${esc(label)}</span><div class="chips">${arr.map((x,j)=>`<span class="chip on">${esc(x)}${cardText(x)?"":" ⚠"}<button type="button" data-ea="del" data-p="${path}" data-i="${j}" aria-label="${tt.remove} ${esc(x)}">✕</button></span>`).join("")}
   <input type="text" list="kcards" data-chipadd="${path}" placeholder="${tt.addCard}" maxlength="60" style="min-width:180px"></div></div>`}
function cardText(n){if(E.row.system!=="kdm")return "x";if(KD.tips.de[n])return KD.tips.de[n];const c=CARDS.find(c=>c.system==="kdm"&&c.name===n&&c.text_de);if(c)return c.text_de;
  const k=Object.keys(E.c.items||{}).find(k=>Ls(k,0)===n);if(k)return E.c.items[k];return (E.c.tips||{})[n]||""}
function kdmItems(){const tt=et(),it=Object.entries(E.c.items||{});
  return `<p class="kick">${tt.itemsK}</p>`+it.map(([k,v],i)=>`<section class="panel eform"><div class="erow"><h3>${esc(Ls(k,0)||"?")}</h3>${btn("✕",`data-itemdel="${i}" aria-label="${tt.remove}"`,"red")}</div>
   <div class="pair"><label class="ef">${tt.itemName}<input type="text" data-itemname="${i}" data-el="0" value="${esc(Ls(k,0))}" maxlength="60"></label>${E.en?`<label class="ef">${tt.itemNameEn}<input type="text" data-itemname="${i}" data-el="1" value="${esc(Ls(k,1)===Ls(k,0)?"":Ls(k,1))}" maxlength="60"></label>`:"<span></span>"}</div>
   ${fT(tt.itemText,`items.${cssPath(k)}`,{area:true,rows:2})}</section>`).join("")+btn(tt.addItem,`data-itemadd="1"`,"gold")}
const PK=new Map();let pkN=0;const cssPath=k=>{for(const [a,b] of PK)if(b===k)return "§"+a;const id=++pkN;PK.set(id,k);return "§"+id};
function actsHtml(){const tt=et(),sys=E.row.system,acts=E.c.acts;const story=acts.map((a,i)=>[a,i]).filter(([a])=>sys==="kdm"?!a.show:a.kind!=="final");
  const lastStory=story.length?story[story.length-1][1]:-1;
  return story.map(([a,i],k)=>`<section class="panel eform eact"><div class="erow"><h3>${tt.act} ${k+1}${Ls(a.t,0)?": "+esc(Ls(a.t,0)):""}</h3>${actCtl(i,k,story.length)}</div>
    ${fT(tt.actTitle,`acts.${i}.t`,{max:120})}${fLines(tt.read,`acts.${i}.read`,{para:true,rows:5})}
    ${sys==="kdm"?fLines(tt.gm,`acts.${i}.gm`,{rows:3}):fLines(tt.steps2,`acts.${i}.steps`,{rows:3})+npcsHtml(i)+cdPick(i)}
    ${choicesHtml(i)}${wennHtml(i)}</section>`).join("")+btn(tt.addAct,`data-ea="addact" data-at="${lastStory+1}"`,"gold")}
function actCtl(i,k,n){const tt=et();return `<span class="ectl">${btn("↑",`data-ea="actup" data-i="${i}" ${k===0?"disabled":""} aria-label="${tt.up}"`)}${btn("↓",`data-ea="actdown" data-i="${i}" ${k===n-1?"disabled":""} aria-label="${tt.down}"`)}${n>1?btn("✕",`data-ea="actdel" data-i="${i}" aria-label="${tt.remove}"`,"red"):""}</span>`}
function choicesHtml(i){const tt=et(),cs=E.c.acts[i].choices=E.c.acts[i].choices||[];const p=`acts.${i}.choices`;
  return `<h4>${tt.choices}</h4>`+cs.map((c,j)=>`<div class="echoice"><div class="erow"><b>${j+1}.</b>${ctrl(p,j,cs.length)}</div>${fT(tt.q,`${p}.${j}.q`,{max:300})}${reqHtml(`${p}.${j}`)}${whenHtml(`${p}.${j}`,i,j)}
    ${c.opts.map((o,k)=>`<div class="eopt"><div class="erow"><span class="kick" style="margin:0">${tt.opt} ${String.fromCharCode(65+k)}</span>${ctrl(`${p}.${j}.opts`,k,c.opts.length)}</div>
      <div class="pair">${fT(tt.optL,`${p}.${j}.opts.${k}.l`,{max:160})}${fT(tt.optE,`${p}.${j}.opts.${k}.e`,{max:400})}</div>${whenHtml(`${p}.${j}.opts.${k}`,i,j)}${fxHtml(`${p}.${j}.opts.${k}.fx`)}</div>`).join("")}
    ${c.opts.length<5?btn(tt.addOpt,`data-ea="add" data-p="${p}.${j}.opts" data-tpl="opt"`):""}</div>`).join("")+btn(tt.addChoice,`data-ea="add" data-p="${p}" data-tpl="choice"`)}
function earlierChoices(ai,ci){const out=[];E.c.acts.forEach((a,x)=>(a.choices||[]).forEach((c,y)=>{if(x<ai||(x===ai&&y<ci))out.push({a:x,c:y,ch:c})}));return out}
function whenHtml(p,ai,ci){const tt=et(),o=getR(p),w=(o.when||[]);const first=w[0]||"";const [cid,ls]=first.includes(":")?first.split(":"):["",""];const neg=ls.startsWith("!");
  const list=earlierChoices(ai,ci);const src=list.find(x=>x.ch.id===cid);
  const sel=`<select data-whenc="${p}" data-ai="${ai}" data-ci="${ci}" aria-label="${tt.when}"><option value="">${tt.whenAny}</option>${list.map(x=>`<option value="${x.a}-${x.c}" ${src&&src===x?"selected":""}>${tt.act} ${x.a+1} · ${esc(Ls(x.ch.q,0).slice(0,60)||"?")}</option>`).join("")}</select>`;
  let ans="";if(src){const allowed=(neg?ls.slice(1):ls).split("|");ans=`<span>${tt.whenAns}</span>${src.ch.opts.map((op,k)=>`<label class="chip ck"><input type="checkbox" data-whenv="${p}" value="${esc(op.id||"")}" data-k="${k}" ${op.id&&allowed.includes(op.id)?"checked":""}> ${esc(Ls(op.l,0)||String.fromCharCode(65+k))}</label>`).join("")}`}
  return `<div class="ereq"><span>${tt.when}</span>${sel}${ans}${neg||w.length>1?` <small>(${tt.whenSpecial}: ${esc(w.join(", "))})</small>`:""}</div>`}
function figs(){return E.row.system==="kdm"?E.c.chars.map(c=>c.n):E.c.pcs.map(p=>p.n)}
function reqHtml(p){const tt=et(),r=getP(E.c,p).req;if(E.row.system!=="kdm")return "";
  return `<div class="ereq"><span>${tt.req}</span><select data-req="${p}" data-f="who"><option value="">${tt.reqNone}</option>${figs().map(n=>`<option ${r&&r[0]===n?"selected":""}>${esc(n)}</option>`).join("")}</select>${r?`<span>${tt.reqHas}</span><input type="text" list="kcards" data-req="${p}" data-f="item" value="${esc(r[1]||"")}" maxlength="60">`:""}</div>`}
const FXK={kdm:["+gear","-gear","+fa","+dis","+ab","surv","ins","cou","und","years","stat","trk","holder","mod"],daggerheart:["+item","hope","stress","hp","fear","cd","foe","mod"]};
function fxKind(f,sys){if(f[0]==="mod")return "mod";if(f[0]==="holder")return "holder";if(f[0]==="trk")return "trk";if(f[0]==="fear")return "fear";if(f[0]==="cd")return "cd";if(f[0]==="foe")return "foe";if(sys==="kdm"&&KSTATS.includes(f[1]))return "stat";return f[1]}
function fxHtml(p){const tt=et(),sys=E.row.system,list=getP(E.c,p)||[];const K=tt.fxk[sys];
  return `<div class="efx"><span class="kick" style="margin:0">${tt.fx}</span>${list.map((f,j)=>{const k=fxKind(f,sys),fp=`${p}.${j}`;
    const kindSel=`<select data-fxk="${fp}" aria-label="${tt.fx}">${FXK[sys].map(x=>`<option value="${x}" ${x===k?"selected":""}>${esc(K[x])}</option>`).join("")}</select>`;
    const whoSel=`<select data-fxw="${fp}" aria-label="${tt.who}"><option value="?" ${f[0]==="?"?"selected":""}>${tt.groupPick}</option><option value="all" ${f[0]==="all"?"selected":""}>${tt.all}</option>${figs().map(n=>`<option ${f[0]===n?"selected":""}>${esc(n)}</option>`).join("")}</select>`;
    let rest="";
    if(k==="mod")rest=`<input type="text" class="grow" data-fxmod="${fp}" ${sys==="daggerheart"?'data-swap="1"':""} data-el="0" value="${esc(Ls(f[1],sys==="daggerheart"?1:0))}" placeholder="${tt.ruleText}" maxlength="400">${E.en?`<input type="text" class="grow" data-fxmod="${fp}" ${sys==="daggerheart"?'data-swap="1"':""} data-el="1" value="${esc(Ls(f[1],sys==="daggerheart"?0:1))}" placeholder="EN" maxlength="400">`:""}`;
    else if(k==="holder")rest=`<select data-fxv="${fp}" data-pos="1"><option value="?" ${f[1]==="?"?"selected":""}>${tt.groupPick}</option><option value="" ${!f[1]?"selected":""}>${lang==="de"?"niemand":"nobody"}</option>${figs().map(n=>`<option ${f[1]===n?"selected":""}>${esc(n)}</option>`).join("")}</select>`;
    else if(k==="trk")rest=`<select data-fxv="${fp}" data-pos="1">${(E.c.trackers||[]).map(t=>`<option value="${esc(t.id)}" ${f[1]===t.id?"selected":""}>${esc(Ls(t.n,0))}</option>`).join("")}</select><input type="number" data-fxv="${fp}" data-pos="2" value="${f[2]}">`;
    else if(k==="cd")rest=`<select data-fxv="${fp}" data-pos="1">${Object.entries(E.c.cds||{}).map(([id,c])=>`<option value="${esc(id)}" ${f[1]===id?"selected":""}>${esc(Ls(c.n,0))}</option>`).join("")}</select><input type="number" data-fxv="${fp}" data-pos="2" value="${f[2]}">`;
    else if(k==="fear")rest=`<input type="number" data-fxv="${fp}" data-pos="1" value="${f[1]}">`;
    else if(k==="foe")rest=`<select data-fxv="${fp}" data-pos="1"><option value="+" ${f[1]==="+"?"selected":""}>${tt.foeAdd}</option><option value="-" ${f[1]==="-"?"selected":""}>${tt.foeRem}</option></select><select data-fxv="${fp}" data-pos="2">${Object.keys(E.c.foes||{}).map(n=>`<option ${f[2]===n?"selected":""}>${esc(n)}</option>`).join("")}</select>`;
    else if(k==="stat")rest=whoSel+`<select data-fxv="${fp}" data-pos="1">${KSTATS.map(s=>`<option ${f[1]===s?"selected":""}>${s}</option>`).join("")}</select><input type="number" data-fxv="${fp}" data-pos="2" value="${f[2]}">`;
    else if(["surv","ins","cou","und","years","hope","stress","hp"].includes(k))rest=whoSel+`<input type="number" data-fxv="${fp}" data-pos="2" value="${f[2]}">`;
    else rest=whoSel+`<input type="text" class="grow" ${sys==="kdm"?'list="kcards"':""} data-fxv="${fp}" data-pos="2" value="${esc(f[2]||"")}" maxlength="60">`;
    return `<div class="efxrow">${kindSel}${rest}${btn("✕",`data-ea="del" data-p="${p}" data-i="${j}" aria-label="${tt.remove}"`,"red")}</div>`}).join("")}${btn(tt.addFx,`data-ea="add" data-p="${p}" data-tpl="fx"`)}</div>`}
function fxTemplate(kind){const sys=E.row.system,w=figs()[0]||"?";
  switch(kind){case "mod":return ["mod",""];case "holder":return ["holder",figs()[0]||""];case "years":return [w,"years",1];case "trk":return ["trk",(E.c.trackers[0]||{}).id||"",-1];case "fear":return ["fear",1];case "cd":return ["cd",Object.keys(E.c.cds||{})[0]||"",-1];
    case "foe":return ["foe","+",Object.keys(E.c.foes||{})[0]||""];case "stat":return [w,"Strength",1];
    case "surv":case "ins":case "cou":case "und":case "hope":return [w,kind,1];case "stress":case "hp":return [w,kind,1];default:return [w,kind,""]}}
function wennHtml(i){const tt=et(),sys=E.row.system;const g=sys==="kdm"?(E.c.acts[i].gmx=E.c.acts[i].gmx||gmx0()):E.c.gmx[i];const p=sys==="kdm"?`acts.${i}.gmx.wenn`:`gmx.${i}.wenn`;
  return `<details class="ehelp" ${g.wenn.length?"open":""}><summary>${tt.help}</summary>${g.wenn.map((w,j)=>`<div class="pair">${fT(tt.wenn,`${p}.${j}.0`)}${fT(tt.wennA,`${p}.${j}.1`)}</div>${btn("✕",`data-ea="del" data-p="${p}" data-i="${j}" aria-label="${tt.remove}"`,"red")}`).join("")}${btn(tt.addWenn,`data-ea="add" data-p="${p}" data-tpl="wenn"`)}</details>`}
function kdmShowdown(){const tt=et(),acts=E.c.acts;if(acts.findIndex(a=>a.show&&a.final)<0)acts.push({t:"",show:true,final:true,read:[""],gm:[],events:[],win:[""],lose:[""],big:"",camp:[],name:"",gmx:gmx0()});const i=acts.findIndex(a=>a.show&&a.final),a=acts[i],p=`acts.${i}`,trk=E.c.trackers=E.c.trackers||[];
  return `<section class="panel eform">${fT(tt.sdTitle,`${p}.t`,{max:120})}${fLines(tt.read,`${p}.read`,{para:true,rows:5})}${fLines(tt.setup,`${p}.gm`,{rows:4})}</section>
  <section class="panel eform"><h3>${tt.trackers}</h3>${trk.map((t,j)=>`<div class="echoice"><div class="erow"><b>${esc(Ls(t.n,0)||"?")}</b>${ctrl("trackers",j,trk.length)}</div>${fT(tt.tName,`trackers.${j}.n`,{max:60})}
    <div class="stats6">${fNum(tt.tStart,`trackers.${j}.start`)}${fNum(tt.tMin,`trackers.${j}.min`)}${fNum(tt.tMax,`trackers.${j}.max`)}${fNum(tt.tLose,`trackers.${j}.lose`,{empty:true})}${fNum(tt.tTick,`trackers.${j}.tick`,{empty:true})}</div>${fT(tt.tHelp,`trackers.${j}.h`,{area:true,rows:2})}</div>`).join("")}${btn(tt.addTrk,`data-ea="add" data-p="trackers" data-tpl="trk"`)}</section>
  <section class="panel eform"><h3>${tt.events}</h3>${(a.events||[]).map((e,j)=>`<div class="echoice"><div class="erow"><b>${esc(Ls(e.n,0)||"?")}</b>${ctrl(`${p}.events`,j,a.events.length)}</div><div class="pair">${fT(tt.evTr,`${p}.events.${j}.tr`)}${fT(tt.evN,`${p}.events.${j}.n`)}</div>${fT(tt.evR,`${p}.events.${j}.r`,{area:true,rows:2})}${fT(tt.evX,`${p}.events.${j}.x`,{area:true,rows:2})}</div>`).join("")}${btn(tt.addEvent,`data-ea="add" data-p="${p}.events" data-tpl="event"`)}</section>
  <section class="panel eform">${fLines(tt.win,`${p}.win`,{para:true,rows:3})}${fLines(tt.lose,`${p}.lose`,{para:true,rows:3})}${fT(tt.big,`${p}.big`,{area:true,rows:2})}${fLines(tt.camp,`${p}.camp`,{rows:3})}${fT(tt.endQ,`${p}.name`)}</section>${wennHtml(i)}`}
// ----- Daggerheart -----
function dhChars(){const tt=et(),ps=E.c.pcs;
  return `<p class="kick">${tt.poolK}</p>${!ps.length?`<p class="msg">${tt.ownHint}</p>`:""}`+ps.map((pc,i)=>`<section class="panel eform"><div class="erow"><h3>${esc(pc.n)} <small>${esc(pc.cls)} (${esc(pc.sub)}) · ${esc(pc.anc)} · ${esc(pc.com)}</small></h3>${ctrl("pcs",i,ps.length)}</div>
   <div class="pair"><label class="ef">${tt.name}<input type="text" data-rename="${i}" value="${esc(pc.n)}" maxlength="40"></label>${fT(tt.role,`pcs.${i}.txt.role`)}</div>
   <div class="pair">${fT(tt.pron,`pcs.${i}.txt.pron`,{max:40})}${fT(tt.look,`pcs.${i}.txt.look`)}</div>${fT(tt.bg,`pcs.${i}.txt.bg`,{area:true,rows:3})}
   <div class="pair">${fT(tt.play,`pcs.${i}.txt.play`,{area:true,rows:2})}${fT(tt.goal,`pcs.${i}.txt.goal`,{area:true,rows:2})}</div>${fT(tt.conn,`pcs.${i}.txt.conn`,{area:true,rows:2})}</section>`).join("")+
   (ps.length<6?`<div class="panel eform"><label class="ef">${tt.pool}<select id="pcPool">${POOL.pcs.map((x,k)=>`<option value="${k}">${esc(x.p.n)} · ${esc(x.p.cls)} (${esc(x.p.sub)}) · ${esc(x.p.anc)} · ${esc(x.from)}</option>`).join("")}</select></label>${btn(tt.addPc,`data-pcadd="1"`,"gold")}</div>`:"")}
function dhFoes(){const tt=et(),fs=Object.entries(E.c.foes||{});const cds=Object.entries(E.c.cds||{});
  return `<h2 class="eh2">${tt.foes}</h2>`+fs.map(([k,f])=>`<section class="panel eform"><div class="erow"><h3>${esc(k)} <small>${esc(f.type)} · Difficulty ${f.diff} · HP ${f.hp}</small></h3>${btn("✕",`data-foedel="${esc(k)}" aria-label="${tt.remove}"`,"red")}</div>
    <details ${f._own?"open":""}><summary>${tt.edit}</summary><div class="stats6"><label class="ef num">${tt.fType}<select data-foetype="${esc(k)}">${[...new Set([...DHTYPES,f.type])].map(x=>`<option ${x===f.type?"selected":""}>${esc(x)}</option>`).join("")}</select></label>${fNum(tt.fDiff,`foes.${cssPath(k)}.diff`)}${fNum(tt.fHp,`foes.${cssPath(k)}.hp`)}${fNum(tt.fStress,`foes.${cssPath(k)}.stress`)}${fNum(tt.fAtk,`foes.${cssPath(k)}.atk`)}${fNum(tt.fBp,`foes.${cssPath(k)}.bp`)}</div>
    <div class="pair">${fRaw(tt.fThr,`foes.${cssPath(k)}.thr`)}${fRaw(tt.fAtt,`foes.${cssPath(k)}.att`,{max:160})}</div>${fT(tt.fDesc,`foes.${cssPath(k)}.desc`,{area:true,rows:2})}${fT(tt.fMot,`foes.${cssPath(k)}.mot`)}${fLines(tt.fF,`foes.${cssPath(k)}.f`,{rows:4})}</details></section>`).join("")+
  `<div class="panel eform"><label class="ef">${tt.addFoePool}<select id="foePool">${POOL.foes.filter(x=>!E.c.foes[x.k]).map(x=>`<option value="${esc(x.k)}">${esc(x.k)} · ${esc(x.o.type)} · ${esc(x.from)}</option>`).join("")}</select></label><div class="row" style="gap:8px">${btn(et().addPc,`data-foeadd="1"`,"gold")}<input type="text" id="foeOwn" placeholder="${tt.name}" maxlength="60">${btn(tt.addFoeOwn,`data-foeown="1"`)}</div></div>
  <h2 class="eh2">${tt.cds}</h2>`+cds.map(([id,c])=>`<section class="panel eform"><div class="erow"><h3>${esc(Ls(c.n,0)||"?")}</h3>${btn("✕",`data-cddel="${esc(id)}" aria-label="${tt.remove}"`,"red")}</div>${fT(tt.name,`cds.${cssPath(id)}.n`)}
    <div class="stats6"><label class="ef num">${tt.cKind}<select data-cdkind="${esc(id)}"><option value="standard" ${c.kind!=="progress"?"selected":""}>${tt.cStd}</option><option value="progress" ${c.kind==="progress"?"selected":""}>${tt.cProg}</option></select></label>${fNum(tt.tStart,`cds.${cssPath(id)}.start`,{min:1,max:12})}<label class="ef num"><span>${tt.cAuto}</span><input type="checkbox" data-cdauto="${esc(id)}" ${c.auto?"checked":""}></label></div>${fT(tt.tHelp,`cds.${cssPath(id)}.h`,{area:true,rows:2})}</section>`).join("")+btn(tt.addCd,`data-cdadd="1"`,"gold")}
function npcsHtml(i){const tt=et(),a=E.c.acts[i];a.npcs=a.npcs||[];const p=`acts.${i}.npcs`;
  return `<div class="ef"><span>${tt.npcs}</span>${a.npcs.map((n,j)=>`<div class="pair">${fT(tt.name,`${p}.${j}.0`,{max:60})}${fT(tt.npcDesc,`${p}.${j}.1`,{area:true,rows:2})}</div>${btn("✕",`data-ea="del" data-p="${p}" data-i="${j}" aria-label="${tt.remove}"`,"red")}`).join("")}${btn(tt.addNpc,`data-ea="add" data-p="${p}" data-tpl="npc"`)}</div>`}
function cdPick(i){const tt=et(),a=E.c.acts[i];a.cds=a.cds||[];const cds=Object.entries(E.c.cds||{});if(!cds.length)return "";
  return `<div class="ef"><span>${tt.activeCds}</span><div class="chips">${cds.map(([id,c])=>`<label class="chip ck"><input type="checkbox" data-actcd="${i}" value="${esc(id)}" ${a.cds.includes(id)?"checked":""}> ${esc(Ls(c.n,0))}</label>`).join("")}</div></div>`}
function dhFinale(){const tt=et();if(E.c.acts.findIndex(a=>a.kind==="final")<0){E.c.acts.push({t:"",kind:"final",read:[""],steps:[],npcs:[],enc:{name:"",foes:[],note:""},events:[],win:[""],cracked:[""],lose:[""],outs:{},after:"",cds:[],addFoes:[]});E.c.gmx.push(gmx0())}const i=E.c.acts.findIndex(a=>a.kind==="final"),a=E.c.acts[i],p=`acts.${i}`;a.enc=a.enc||{name:"",foes:[],note:""};a.outs=a.outs||{};a.addFoes=a.addFoes||[];
  const foes=Object.keys(E.c.foes||{});
  return `<section class="panel eform">${fT(tt.actTitle,`${p}.t`,{max:120})}${fLines(tt.read,`${p}.read`,{para:true,rows:5})}${fLines(tt.steps2,`${p}.steps`,{rows:4})}${npcsHtml(i)}${cdPick(i)}</section>
  <section class="panel eform"><h3>${tt.enc}</h3>${fT(tt.encName,`${p}.enc.name`)}<div class="ef"><span>${tt.encFoes}</span>${foes.map(k=>{const row=a.enc.foes.find(x=>x[0]===k);return `<div class="erow" style="justify-content:flex-start;gap:10px"><input type="number" min="0" max="20" data-encn="${esc(k)}" value="${row?row[1]:0}" style="width:80px" aria-label="${esc(k)}"> <span>${esc(k)}</span></div>`}).join("")||`<p class="kick">${tt.v.noFoe}</p>`}</div>
   ${fT(tt.encNote,`${p}.enc.note`,{area:true,rows:2})}<div class="ef"><span>${tt.reinf}</span><div class="chips">${foes.map(k=>`<label class="chip ck"><input type="checkbox" data-addfoe="${esc(k)}" ${a.addFoes.includes(k)?"checked":""}> ${esc(k)}</label>`).join("")}</div></div></section>
  <section class="panel eform"><h3>${tt.events}</h3>${(a.events||[]).map((e,j)=>`<div class="echoice"><div class="erow"><b>${esc(Ls(e.n,0)||"?")}</b>${ctrl(`${p}.events`,j,a.events.length)}</div><div class="pair">${fT(tt.evTr,`${p}.events.${j}.tr`)}${fT(tt.evN,`${p}.events.${j}.n`)}</div>${fT(tt.evR,`${p}.events.${j}.r`,{area:true,rows:2})}${fT(tt.evX,`${p}.events.${j}.x`,{area:true,rows:2})}</div>`).join("")}${btn(tt.addEvent,`data-ea="add" data-p="${p}.events" data-tpl="event"`)}</section>
  <section class="panel eform">${[["win",tt.outWin],["cracked",tt.outCrack],["lose",tt.outLose]].map(([k,l])=>`<h3>${l}</h3>${fT(tt.outName,`${p}.outs.${k}`,{max:80})}${fLines(tt.outText,`${p}.${k}`,{para:true,rows:3})}`).join("")}${fT(tt.after,`${p}.after`,{area:true,rows:2})}</section>${wennHtml(i)}`}
// ---------- validation ----------
function validate(){const tt=et(),V=tt.v,sys=E.row.system,c=E.c,errs=[],warns=[];const de=x=>Ls(x,0).trim();
  if(!(E.meta.title&&E.meta.title.de||"").trim())errs.push([V.title,0]);if(!(E.meta.blurb&&E.meta.blurb.de||"").trim())warns.push([V.blurb,0]);
  const names=figs();if(!names.length&&sys==="kdm")errs.push([V.noChar,1]);if(names.some(n=>!n.trim()))errs.push([V.charName,1]);
  names.forEach((n,i)=>{if(names.indexOf(n)!==i)errs.push([V.dupChar(n),1])});
  const story=c.acts.filter(a=>sys==="kdm"?!a.show:a.kind!=="final");if(!story.length)errs.push([V.noAct,3]);
  const have={};names.forEach(n=>have[n]=new Set(sys==="kdm"?[...(c.chars.find(x=>x.n===n).gear||[])]:(c.pcs.find(x=>x.n===n).items||[])));
  const missing=new Set();
  if(sys==="kdm")c.chars.forEach(ch=>[...ch.gear,...ch.fa].forEach(g=>{if(!cardText(g))missing.add(g)}));
  let k=0;c.acts.forEach((a,ai)=>{const isStory=sys==="kdm"?!a.show:a.kind!=="final";if(!isStory)return;k++;
    if(!de(a.t))errs.push([V.actTitle(k),3]);if(!(a.read||[]).some(x=>de(x)))errs.push([V.actRead(k),3]);
    (a.choices||[]).forEach((ch,ci)=>{if(!de(ch.q))errs.push([V.q(k,ci+1),3]);if(ch.opts.length<2)errs.push([V.opts(k,ci+1),3]);if(ch.opts.some(o=>!de(o.l)))errs.push([V.optL(k,ci+1),3]);
      if(ch.req&&ch.req[0]&&!names.includes(ch.req[0]))errs.push([V.who(ch.req[0],`${et().act} ${k}`),3]);
      const allIds=new Set(c.acts.flatMap(a=>(a.choices||[]).map(x=>x.id).filter(Boolean)));
      [ch,...ch.opts].forEach(x=>(x.when||[]).forEach(cd=>{const [cid,l]=cd.split(":");if(!allIds.has(cid))errs.push([V.whenGone(`${et().act} ${k} · ${de(ch.q)||"?"}`),3]);else if(l==="-")errs.push([V.whenEmpty(`${et().act} ${k} · ${de(ch.q)||"?"}`),3])}));
      ch.opts.forEach(o=>(o.fx||[]).forEach(f=>{const where=`${et().act} ${k} · ${de(ch.q)||"?"} → ${de(o.l)||"?"}`;const kd=fxKind(f,sys);
        if(!["mod","trk","fear","cd","foe","holder"].includes(kd)&&f[0]!=="all"&&f[0]!=="?"&&!names.includes(f[0]))errs.push([V.who(f[0],where),3]);
        if(kd==="holder"&&f[1]&&f[1]!=="?"&&!names.includes(f[1]))errs.push([V.who(f[1],where),3]);
        if(kd==="trk"&&!(c.trackers||[]).some(t=>t.id===f[1]))errs.push([V.who(f[1]||"?",where),3]);
        if(kd==="cd"&&!(c.cds||{})[f[1]])errs.push([V.cdGone(f[1]||"?",where),3]);
        if(kd==="foe"&&!(c.foes||{})[f[2]])errs.push([V.foeGone(f[2]||"?",where),3]);
        if(sys==="kdm"&&["+gear","+fa","+dis","+ab","-gear"].includes(kd)&&f[2]&&!cardText(f[2]))missing.add(f[2]);
        if(kd==="+gear"||kd==="+item"){(f[0]==="all"||f[0]==="?"?names:[f[0]]).forEach(n=>have[n]&&have[n].add(f[2]))}
        if(kd==="-gear"){if(f[0]==="?"){if(!names.some(n=>have[n]&&have[n].has(f[2])))warns.push([V.lost(tt.groupPick,f[2],where),3])}else{const ws=f[0]==="all"?names:[f[0]];ws.forEach(n=>{if(have[n]&&!have[n].has(f[2]))warns.push([V.lost(n,f[2],where),3])})}}}))})});
  if(sys==="kdm"){const sd=c.acts.find(a=>a.show&&a.final);if(sd){if(!(sd.read||[]).some(x=>de(x)))errs.push([V.sdRead,4]);if(!(sd.win||[]).some(x=>de(x)))errs.push([V.win,4]);if(!(sd.lose||[]).some(x=>de(x)))errs.push([V.lose,4]);}
    (c.trackers||[]).forEach(t=>{if(!(t.start>=t.min&&t.start<=t.max))errs.push([V.trk(de(t.n)),4])})}
  else{const fin=c.acts.find(a=>a.kind==="final");if(fin){if(!(fin.read||[]).some(x=>de(x)))errs.push([V.sdRead,4]);if(!(fin.enc&&fin.enc.foes||[]).some(x=>x[1]>0))errs.push([V.noFoe,4]);
    if(!(fin.win||[]).some(x=>de(x)))errs.push([V.win,4]);if(!(fin.lose||[]).some(x=>de(x)))errs.push([V.lose,4]);(fin.enc.foes||[]).forEach(([f])=>{if(!c.foes[f])errs.push([V.foeGone(f,et().fin),4])})}}
  missing.forEach(m=>warns.push([V.noText(m),sys==="kdm"?2:1]));
  return {errs,warns}}
function stepCheck(){const tt=et(),{errs,warns}=validate(),st=E.row.status;
  const li=([m,s])=>`<li><button type="button" class="linkish" data-estep="${s}">${esc(tt.steps[E.row.system][s])}</button> ${esc(m)}</li>`;
  return `<section class="panel eform"><h3>${tt.check}</h3>${!errs.length&&!warns.length?`<p class="msg ok">${tt.okAll}</p>`:""}
   ${errs.length?`<h4 class="bad">${tt.errs} (${errs.length})</h4><ul class="evlist bad">${errs.map(li).join("")}</ul>`:""}
   ${warns.length?`<h4>${tt.warns} (${warns.length})</h4><ul class="evlist">${warns.map(li).join("")}</ul>`:""}
   <div class="row" style="gap:8px;flex-wrap:wrap;margin-top:14px"><a class="btn" target="_blank" rel="noopener" href="${previewHref(E.row)}" id="prevBtn">${tt.preview}</a>
   ${st==="draft"?`<button type="button" class="btn gold" id="eSubmit" ${errs.length?"disabled":""}>${tt.submit}</button>`:st==="submitted"?`<button type="button" class="btn" id="eUnsubmit">${tt.unsubmit}</button>`:""}</div>
   ${errs.length&&st==="draft"?`<p class="kick">${tt.cantSubmit}</p>`:""}${st==="submitted"?`<p class="msg ok">${tt.submitted}</p>`:""}</section>`}
// ---------- saving ----------
let saveT=null;
function dirty(){if(!canEdit())return;E.saveState="unsaved";const s=$("esave");if(s)s.textContent=et().unsaved;clearTimeout(saveT);saveT=setTimeout(save,1200)}
async function save(){if(!E||!canEdit())return;clearTimeout(saveT);const s=$("esave");E.saveState="saving";if(s)s.textContent=et().saving;
  const meta={...E.meta};
  const {error}=await sb.from("vignettes").update({content:E.c,meta}).eq("id",E.row.id);
  E.saveState=error?"unsaved":"saved";const s2=$("esave");if(s2){s2.textContent=error?errText(error):et().saved}}
window.addEventListener("beforeunload",e=>{if(E&&E.saveState==="unsaved"){save();e.preventDefault()}});
// ---------- renames keep references ----------
function renameFig(i,nv){const sys=E.row.system,arr=sys==="kdm"?E.c.chars:E.c.pcs,old=arr[i].n;if(!nv||old===nv)return;arr[i].n=nv;
  E.c.acts.forEach(a=>(a.choices||[]).forEach(ch=>{if(ch.req&&ch.req[0]===old)ch.req[0]=nv;ch.opts.forEach(o=>{if(o.req&&o.req[0]===old)o.req[0]=nv;(o.fx||[]).forEach(f=>{if(f[0]===old)f[0]=nv;if(f[0]==="holder"&&f[1]===old)f[1]=nv})})}))}
function resolvePath(p){return p.split(".").map(x=>x.startsWith("§")?PK.get(+x.slice(1)):x).join("\u0000")}
function getR(p){return resolvePath(p).split("\u0000").reduce((a,k)=>a==null?a:a[k],E.c)}
function setR(p,v){const ks=resolvePath(p).split("\u0000");const last=ks.pop();const t=ks.reduce((a,k)=>a[k],E.c);t[last]=v}
// ---------- events ----------
document.addEventListener("input",e=>{if(!E||!$("ebody"))return;const el=e.target;
  if(el.dataset.ep){const p=el.dataset.ep,i=+el.dataset.el||0;
    if(p.startsWith("meta:")){metaSet(p.slice(5),i,el.value);dirty();return}
    if(el.dataset.num){const v=el.value===""?(el.dataset.empty?undefined:0):+el.value;if(v===undefined){const ks=resolvePath(p).split("\u0000"),last=ks.pop(),t=ks.reduce((a,k)=>a[k],E.c);delete t[last]}else setR(p,v);dirty();return}
    if(el.dataset.raw){setR(p,el.value);dirty();return}
    if(el.dataset.lines){const sepr=el.dataset.lines==="p"?/\n\s*\n/:/\n/;const old=getR(p)||[];const lines=el.value.split(sepr).map(x=>x.trim());const enOf=o=>Ls(o,1)===Ls(o,0)?"":Ls(o,1);
      const out=i?old.map((o,j)=>Lj(Ls(o,0),lines[j]||"")):lines.map((d,j)=>Lj(d,enOf(old[j]||"")));
      setR(p,out.filter(x=>x!==""));dirty();return}
    const old=getR(p)||"";const sw=!!el.dataset.swap;const a0=Ls(old,0),a1=Ls(old,1);let de=sw?a1:a0,en=a1===a0?"":(sw?a0:a1);
    if(i)en=el.value;else de=el.value;
    setR(p,sw?(en.trim()?Lj(en,de):de.trim()):Lj(de,en));dirty();return}
  if(el.dataset.fxmod){const f=getR(el.dataset.fxmod),sw=!!el.dataset.swap,i=+el.dataset.el;const a0=Ls(f[1],0),a1=Ls(f[1],1);let de=sw?a1:a0,en=a0===a1?"":(sw?a0:a1);if(i)en=el.value;else de=el.value;
    f[1]=sw?(en.trim()?Lj(en,de):de.trim()):Lj(de,en);dirty();return}
  if(el.dataset.fxv){const f=getR(el.dataset.fxv),pos=+el.dataset.pos;f[pos]=el.type==="number"?+el.value:el.value;dirty();return}
  if(el.dataset.rename!==undefined){const i=+el.dataset.rename;renameFig(i,el.value.trim());dirty();return}
  if(el.dataset.itemname!==undefined){const i=+el.dataset.itemname,lv=+el.dataset.el;const ents=Object.entries(E.c.items);const [k,v]=ents[i];
    let de=Ls(k,0),en=Ls(k,1)===de?"":Ls(k,1);if(lv)en=el.value.trim();else{const old=de;de=el.value.trim();if(old&&de&&old!==de)renameCard(old,de)}
    const nk=Lj(de,en);if(!de)return;ents[i]=[nk,v];E.c.items=Object.fromEntries(ents);for(const [a,b] of PK)if(b===k)PK.set(a,nk);dirty();return}
  if(el.dataset.req&&el.dataset.f==="item"){const o=getR(el.dataset.req);o.req=[o.req[0],el.value.trim()];dirty();return}
});
function renameCard(old,nv){const fix=arr=>arr.map(x=>x===old?nv:x);E.c.chars.forEach(c=>{c.gear=fix(c.gear);c.fa=fix(c.fa)});
  E.c.acts.forEach(a=>(a.choices||[]).forEach(ch=>{if(ch.req&&ch.req[1]===old)ch.req[1]=nv;ch.opts.forEach(o=>(o.fx||[]).forEach(f=>{if(f[2]===old)f[2]=nv}))}))}
document.addEventListener("change",e=>{if(!E||!$("ebody"))return;const el=e.target;
  if(el.id==="enTog"){E.en=el.checked;renderEdit();return}
  if(el.dataset.chipadd){const v=el.value.trim();if(!v)return;const arr=getR(el.dataset.chipadd);if(!arr.includes(v))arr.push(v);dirty();rerender();return}
  if(el.dataset.fxk){const p=el.dataset.fxk,ks=p.split(".");const j=+ks.pop();const list=getR(ks.join("."));list[j]=fxTemplate(el.value);dirty();rerender();return}
  if(el.dataset.fxw){const f=getR(el.dataset.fxw);f[0]=el.value;dirty();return}
  if(el.dataset.fxv&&el.tagName==="SELECT"){const f=getR(el.dataset.fxv);f[+el.dataset.pos]=el.value;dirty();return}
  if(el.dataset.req&&el.dataset.f==="who"){const o=getR(el.dataset.req);if(!el.value)delete o.req;else o.req=[el.value,(o.req&&o.req[1])||""];dirty();rerender();return}
  if(el.dataset.whenc){const o=getR(el.dataset.whenc);const rest=(o.when||[]).slice(1);if(!el.value){if(rest.length)o.when=rest;else delete o.when}else{const [x,y]=el.value.split("-").map(Number);const c=E.c.acts[x].choices[y];c.id=c.id||"c"+rid();c.opts.forEach(op=>op.id=op.id||"o"+rid());o.when=[c.id+":"+c.opts.map(op=>op.id).join("|"),...rest]}dirty();rerender();return}
  if(el.dataset.whenv){const p=el.dataset.whenv,o=getR(p);const cid=(o.when[0]||"").split(":")[0];const ids=[...document.querySelectorAll(`[data-whenv="${p}"]:checked`)].map(x=>x.value).filter(Boolean);o.when[0]=cid+":"+(ids.join("|")||"-");dirty();return}
  if(el.dataset.actcd!==undefined){const a=E.c.acts[+el.dataset.actcd];a.cds=[...document.querySelectorAll(`[data-actcd="${el.dataset.actcd}"]:checked`)].map(x=>x.value);dirty();return}
  if(el.dataset.encn!==undefined){const a=E.c.acts.find(x=>x.kind==="final");const k=el.dataset.encn,n=Math.max(0,+el.value||0);a.enc.foes=a.enc.foes.filter(x=>x[0]!==k);if(n)a.enc.foes.push([k,n]);dirty();return}
  if(el.dataset.addfoe!==undefined){const a=E.c.acts.find(x=>x.kind==="final");a.addFoes=[...document.querySelectorAll("[data-addfoe]:checked")].map(x=>x.dataset.addfoe);dirty();return}
  if(el.dataset.foetype!==undefined){E.c.foes[el.dataset.foetype].type=el.value;dirty();return}
  if(el.dataset.cdkind!==undefined){E.c.cds[el.dataset.cdkind].kind=el.value;dirty();return}
  if(el.dataset.cdauto!==undefined){const c=E.c.cds[el.dataset.cdauto];if(el.checked)c.auto=true;else delete c.auto;dirty();return}
});
document.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.dataset&&e.target.dataset.chipadd){e.preventDefault();e.target.dispatchEvent(new Event("change",{bubbles:true}))}});
function rerender(){const y=window.scrollY;const b=$("ebody");if(!b)return;b.innerHTML=stepHtml();const dl=document.getElementById("kcards");if(dl)dl.innerHTML=cardNames().map(n=>`<option value="${esc(n)}">`).join("");window.scrollTo(0,y)}
const TPL={kchar:()=>kdmChar(uniqName("Survivor")),opt:()=>({l:"",e:"",fx:[]}),choice:()=>({q:"",opts:[{l:"",e:"",fx:[]},{l:"",e:"",fx:[]}]}),fx:()=>fxTemplate(E.row.system==="kdm"?"+gear":"hope"),
  wenn:()=>["",""],event:()=>({tr:"",n:"",r:"",x:""}),npc:()=>["",""],trk:()=>{const id="t"+rid();return {id,n:"",min:0,max:6,start:3,h:""}}};
function uniqName(b){const ns=figs();let i=ns.length+1,n=b+" "+i;while(ns.includes(n))n=b+" "+(++i);return n}
function newAct(){return E.row.system==="kdm"?{t:"",read:[""],gm:[],choices:[],gmx:gmx0()}:{t:"",kind:"story",read:[""],steps:[],npcs:[],choices:[],cds:[]}}
document.addEventListener("click",async e=>{if(!E)return;const b=e.target.closest("button,[data-estep]");if(!b)return;const tt=et();
  if(b.dataset.estep!==undefined&&$("ebody")){if(E.saveState==="unsaved")save();E.step=+b.dataset.estep;renderEdit();window.scrollTo({top:0});return}
  if(!$("ebody")||!canEdit())return;
  if(b.dataset.cover){E.meta.cover=b.dataset.cover;dirty();rerender();return}
  const ea=b.dataset.ea;
  if(ea){const p=b.dataset.p,i=+b.dataset.i;
    if(ea==="add"){const arr=getR(p);arr.push(TPL[b.dataset.tpl]());}
    else if(ea==="del"){getR(p).splice(i,1)}
    else if(ea==="up"||ea==="down"){const arr=getR(p),j=ea==="up"?i-1:i+1;[arr[i],arr[j]]=[arr[j],arr[i]]}
    else if(ea==="addact"){const at=+b.dataset.at;E.c.acts.splice(at,0,newAct());if(E.row.system==="daggerheart")E.c.gmx.splice(at,0,gmx0())}
    else if(ea==="actdel"){E.c.acts.splice(i,1);if(E.row.system==="daggerheart")E.c.gmx.splice(i,1)}
    else if(ea==="actup"||ea==="actdown"){const j=ea==="actup"?i-1:i+1;const A=E.c.acts;[A[i],A[j]]=[A[j],A[i]];if(E.row.system==="daggerheart"){const G=E.c.gmx;[G[i],G[j]]=[G[j],G[i]]}}
    dirty();rerender();return}
  if(b.dataset.itemadd){let n=lang==="de"?"Neue Karte":"New card",k=2;while(E.c.items[n])n=(lang==="de"?"Neue Karte ":"New card ")+(k++);E.c.items[n]="";dirty();rerender();return}
  if(b.dataset.itemdel!==undefined){const ents=Object.entries(E.c.items);ents.splice(+b.dataset.itemdel,1);E.c.items=Object.fromEntries(ents);dirty();rerender();return}
  if(b.dataset.pcadd){const entry=POOL.pcs[+$("pcPool").value];addPoolPc(E.c,entry);dirty();rerender();return}
  if(b.dataset.foeadd){const k=$("foePool").value;const x=POOL.foes.find(f=>f.k===k);if(x)E.c.foes[k]=JSON.parse(JSON.stringify(x.o));dirty();rerender();return}
  if(b.dataset.foeown){const n=$("foeOwn").value.trim();if(!n||E.c.foes[n])return;E.c.foes[n]={type:"Standard",bp:2,diff:12,thr:"6/12",hp:4,stress:2,atk:1,att:"",exp:"",desc:"",mot:"",f:[],_own:true};dirty();rerender();return}
  if(b.dataset.foedel){delete E.c.foes[b.dataset.foedel];E.c.acts.forEach(a=>{if(a.enc)a.enc.foes=a.enc.foes.filter(x=>x[0]!==b.dataset.foedel);if(a.addFoes)a.addFoes=a.addFoes.filter(x=>x!==b.dataset.foedel)});dirty();rerender();return}
  if(b.dataset.cdadd){const id="c"+rid();E.c.cds[id]={n:"",kind:"standard",start:6,h:""};dirty();rerender();return}
  if(b.dataset.cddel){const id=b.dataset.cddel;delete E.c.cds[id];E.c.acts.forEach(a=>{if(a.cds)a.cds=a.cds.filter(x=>x!==id)});dirty();rerender();return}
  if(b.id==="eSubmit"){await save();const meta={...E.meta,author:PROF?PROF.display_name:""};const {error}=await sb.from("vignettes").update({status:"submitted",meta}).eq("id",E.row.id);if(!error){E.row.status="submitted";E.meta=meta}renderEdit();return}
  if(b.id==="eUnsubmit"){const {error}=await sb.from("vignettes").update({status:"draft"}).eq("id",E.row.id);if(!error)E.row.status="draft";renderEdit();return}
});
document.addEventListener("click",async e=>{const b=e.target.closest("[data-edel]");if(!b)return;const id=b.dataset.edel;E=E||{};if(E.arm!==id){E.arm=id;viewMine();return}E.arm=null;await sb.from("vignettes").delete().eq("id",id);viewMine()});
document.addEventListener("submit",e=>{if(e.target.id!=="newScen")return;e.preventDefault();e.stopImmediatePropagation();createScenario()},true);
// ---------- admin review ----------
function reviewSection(){const tt=et(),sub=VIG.filter(v=>v.status==="submitted"),dr=VIG.filter(v=>v.status==="draft");
  const row=v=>`<div class="arow"><div class="acell grow"><b>${esc(v.title[lang]||v.title.de||v.id)}</b> <span class="role">${tt.st[v.status]}</span> <small>${v.system==="kdm"?"KDM":"Daggerheart"}${v.author?` · ${tt.by} ${esc(v.author)}`:""}</small></div>
   <div class="acell acts"><a class="btn sm" target="_blank" rel="noopener" href="${previewHref(v)}">${tt.preview}</a><a class="btn sm" href="#edit=${v.id}">${tt.openEd}</a>${v.status==="submitted"?`<button class="btn sm gold" data-publish="${v.id}">${tt.publish}</button><input type="text" id="gb-${v.id}" placeholder="${tt.giveBackPh}" maxlength="500" style="min-width:200px"><button class="btn sm" data-giveback="${v.id}">${tt.giveBack}</button>`:""}</div></div>`;
  return (sub.length?`<h2 style="font-size:22px;margin:22px 0 10px">${tt.subH}</h2><div class="atable">${sub.map(row).join("")}</div>`:"")+(dr.length?`<details style="margin-top:18px"><summary>${tt.draftsH} (${dr.length})</summary><div class="atable">${dr.map(row).join("")}</div></details>`:"")}
document.addEventListener("click",async e=>{const b=e.target.closest("[data-publish],[data-giveback],[data-wip]");if(!b||!ADMIN)return;
  if(b.dataset.publish){const id=b.dataset.publish;const maxPos=Math.max(0,...VIG.filter(v=>v.status==="published").map(v=>v.position||0));
    await sb.from("vignettes").update({status:"published",hidden:false,review_note:"",position:maxPos+10}).eq("id",id)}
  else if(b.dataset.giveback){const id=b.dataset.giveback;const note=($("gb-"+id)||{}).value||"";await sb.from("vignettes").update({status:"draft",review_note:note}).eq("id",id)}
  else if(b.dataset.wip){const v=vig(b.dataset.wip);await sb.from("vignettes").update({wip:!v.wip}).eq("id",v.id)}
  await loadVig();renderVigList()});
/* EDITOR END */
