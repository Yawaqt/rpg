/* Monolith RPG – vignette library from Supabase.
   Rows: id, system, position, hidden, meta, content (bilingual "Deutsch ¦ English" format, null = built-in version).
   The tools apply the cached list synchronously at start-up (no waiting), then refresh in the background
   and offer a reload when something changed. Only small columns are fetched unless content really changed. */
(function () {
  const SB = window.RPG_SB;
  const SEP = " ¦ ";
  const sp = s => { if (typeof s !== "string" || s.indexOf(SEP) < 0) return [s, s]; const i = s.indexOf(SEP); return [s.slice(0, i).trim(), s.slice(i + SEP.length).trim()]; };
  const L = (x, i) => typeof x === "string" ? sp(x)[i] : Array.isArray(x) ? x.map(y => L(y, i)) : (x && typeof x === "object") ? Object.fromEntries(Object.entries(x).map(([k, v]) => [k, L(v, i)])) : x;
  const clone = x => JSON.parse(JSON.stringify(x));

  // ---- converters (same rules as vgload.py / dhload.py) ----
  function kdm(V0) {
    const V = clone(V0), items_de = {}, items_en = {}, names = {}, mods = {};
    for (const [k, v] of Object.entries(V.items || {})) { const [kd, ke] = sp(k), [dd, de] = sp(v); items_de[kd] = dd; items_en[kd] = de; names[kd] = ke; }
    const ad = [], ae = [], gd = [], ge = [];
    for (const a0 of V.acts) {
      const a = { ...a0 }, g = a.gmx || {}; delete a.gmx;
      (a.choices || []).forEach(c => c.opts.forEach(o => { o.fx = (o.fx || []).map(f => { if (f[0] === "mod") { const [d, e] = sp(f[1]); mods[d] = e; return ["mod", d]; } return f; }); }));
      ad.push(L(a, 0)); ae.push(L(a, 1)); gd.push(L(g, 0)); ge.push(L(g, 1));
    }
    (V.chars || []).forEach(c => { if (c.sfx) c.sfx = c.sfx.map(f => { if (f[0] === "mod") { const [d, e] = sp(f[1]); mods[d] = e; return ["mod", d]; } return f; }); });
    const base = {}; for (const k in V) if (!["acts", "items", "chars", "tips", "name", "sub", "trackers", "id", "npcs"].includes(k)) base[k] = V[k];
    const tipsDe = {}, tipsEn = {}; for (const [k, v] of Object.entries(V.tips || {})) { const [d, e] = sp(v); tipsDe[k] = d; tipsEn[k] = e; }
    return {
      de: { name: sp(V.name)[0], sub: sp(V.sub)[0], trackers: L(V.trackers, 0), items: items_de, acts: ad, gmx: gd, npcs: L(V.npcs || [], 0), ...base },
      en: { name: sp(V.name)[1], sub: sp(V.sub)[1], trackers: L(V.trackers, 1), items: items_en, names, acts: ae, gmx: ge, npcs: L(V.npcs || [], 1), ...base },
      chDe: (V.chars || []).map(c => L(c, 0)), chEn: (V.chars || []).map(c => L(c, 1)), mods, tipsDe, tipsEn
    };
  }
  function dh(V0, baseEn, baseDe) {
    const V = clone(V0), mods = {};
    V.acts.forEach(a => (a.choices || []).forEach(c => c.opts.forEach(o => { o.fx = (o.fx || []).map(f => { if (f[0] === "mod") { const [d, e] = sp(f[1]); mods[e] = d; return ["mod", e]; } return f; }); })));
    const core = { pcs: V.pcs.map(p => { const q = { ...p }; delete q.txt; return q; }), foes: {} };
    for (const [k, v] of Object.entries(V.foes)) core.foes[k] = { type: v.type, bp: v.bp, diff: v.diff, thr: v.thr, hp: v.hp, stress: v.stress, atk: v.atk, att: v.att, exp: v.exp };
    const out = [1, 0].map(i => {
      const b = (i ? baseEn : baseDe) || {};
      const foes = {}; for (const [k, v] of Object.entries(V.foes)) { foes[k] = { desc: sp(v.desc)[i], mot: sp(v.mot)[i], f: v.f.map(x => sp(x)[i]) }; if (v.name) foes[k].name = sp(v.name)[i]; }
      return { title: sp(V.title)[i], sub: sp(V.sub)[i], pcs: Object.fromEntries(V.pcs.map(p => [p.n, L(p.txt, i)])),
        feat: { ...(b.feat || {}), ...L(V.feat || {}, i) }, cards: { ...(b.cards || {}), ...L(V.cards || {}, i) }, items: { ...(b.items || {}), ...L(V.items || {}, i) },
        names: L(V.names || {}, i), gloss: V.gloss ? L(V.gloss, i) : b.gloss, guide: V.guide ? L(V.guide, i) : b.guide,
        acts: L(V.acts, i), gmx: L(V.gmx, i), cds: L(V.cds, i), foes };
    });
    return { C: core, L: { en: out[0], de: out[1] }, M: mods };
  }

  // ---- cache + REST ----
  const KEY = s => "rpg-vg-" + s;
  const cached = s => { try { return JSON.parse(localStorage.getItem(KEY(s)) || "null"); } catch (e) { return null; } };
  const rest = (q) => fetch(SB.url + "/rest/v1/" + q, { headers: { apikey: SB.key, Authorization: "Bearer " + SB.key } }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
  async function refresh(system) {
    if (!SB) return { changed: false };
    const old = cached(system), prev = {}; (old && old.rows || []).forEach(r => prev[r.id] = r);
    const list = await rest("vignettes?select=id,position,updated_at,has_content,wip&system=eq." + system + "&order=position");
    const need = list.filter(r => r.has_content && !(prev[r.id] && prev[r.id].updated_at === r.updated_at && prev[r.id].content));
    const got = {};
    if (need.length) (await rest("vignettes?select=id,content&id=in.(" + need.map(r => r.id).join(",") + ")")).forEach(r => got[r.id] = r.content);
    const rows = list.map(r => ({ id: r.id, position: r.position, updated_at: r.updated_at, wip: !!r.wip, content: r.has_content ? (got[r.id] || (prev[r.id] && prev[r.id].content) || null) : null }));
    const sig = x => JSON.stringify((x || []).map(r => [r.id, r.position, r.updated_at, !!r.wip]));
    const changed = !old || sig(old.rows) !== sig(rows);
    try { localStorage.setItem(KEY(system), JSON.stringify({ rows, at: Date.now() })); } catch (e) {}
    return { changed, first: !old, rows };
  }
  function reorder(obj, ids) { const copy = { ...obj }; Object.keys(obj).forEach(k => delete obj[k]); ids.forEach(k => { if (copy[k]) obj[k] = copy[k]; }); }

  // drafts: ?draft=<id> opens an unpublished scenario with the signed-in user's own access
  const QS = new URLSearchParams(location.search), DRAFT = QS.get("draft");
  if (QS.get("wip") === "1") window.RPG_WIPOK = true;
  const draftCached = () => { try { return JSON.parse(sessionStorage.getItem("rpg-draft-" + DRAFT) || "null"); } catch (e) { return null; } };
  function token() { try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (/^sb-.*-auth-token$/.test(k)) { const o = JSON.parse(localStorage.getItem(k)); return o && (o.access_token || (o.currentSession && o.currentSession.access_token)); } } } catch (e) {} return null; }
  // a test link (?t=<token>) lets anyone open a draft without an account
  async function fetchByLink() {
    const t = QS.get("t"); if (!t || !SB) return null;
    const r = await fetch(SB.url + "/rest/v1/rpc/test_link_content", { method: "POST", headers: { apikey: SB.key, "Content-Type": "application/json", ...(token() ? { Authorization: "Bearer " + token() } : {}) }, body: JSON.stringify({ p_token: t }) });
    if (!r.ok) return null; const content = await r.json(); if (!content) return null;
    return { id: DRAFT, system: location.pathname.includes("/kdm/") ? "kdm" : "daggerheart", content, updated_at: "link-" + t + "-" + JSON.stringify(content).length };
  }
  async function fetchDraft() {
    if (!DRAFT || !SB) return false; const tk = token(); let row = null;
    if (tk) { const r = await fetch(SB.url + "/rest/v1/vignettes?select=id,system,content,updated_at&id=eq." + encodeURIComponent(DRAFT), { headers: { apikey: SB.key, Authorization: "Bearer " + tk } }); if (r.ok) row = (await r.json())[0] || null; }
    if (!row || !row.content) row = await fetchByLink();
    if (!row || !row.content) return false;
    const old = draftCached(); if (old && old.updated_at === row.updated_at) return false;
    try { sessionStorage.setItem("rpg-draft-" + DRAFT, JSON.stringify(row)); } catch (e) { return false; }
    return true;
  }
  function draftBadge() {
    const go = () => { const b = document.createElement("div"); b.textContent = (document.documentElement.lang || "de").startsWith("de") ? "Vorschau: Entwurf" : "Preview: draft";
      b.style.cssText = "position:fixed;right:12px;top:12px;z-index:99;background:#c9a96a;color:#1b1406;font:700 13px Inter,sans-serif;padding:6px 12px;border-radius:999px;pointer-events:none"; document.body.appendChild(b); };
    if (document.body) go(); else document.addEventListener("DOMContentLoaded", go);
  }
  // apply cached list to the KDM tool's data (A, D, MODS, TIPS)
  function applyKdm(A, D, MODS, TIPS) {
    const dr = draftCached();
    if (DRAFT && dr && dr.system === "kdm") { try { const o = kdm(dr.content); A.de[DRAFT] = o.de; A.en[DRAFT] = o.en; D.de[DRAFT] = o.chDe; D.en[DRAFT] = o.chEn; Object.assign(MODS, o.mods); Object.assign(TIPS.de, o.tipsDe); Object.assign(TIPS.en, o.tipsEn); draftBadge(); } catch (e) { console.warn("draft", e); } }
    const c = cached("kdm"); if (!c || !c.rows || !c.rows.length) return;
    window.RPG_WIP = c.rows.filter(r => r.wip).map(r => r.id);
    for (const r of c.rows) if (r.content) { try { const o = kdm(r.content); A.de[r.id] = o.de; A.en[r.id] = o.en; D.de[r.id] = o.chDe; D.en[r.id] = o.chEn; Object.assign(MODS, o.mods); Object.assign(TIPS.de, o.tipsDe); Object.assign(TIPS.en, o.tipsEn); } catch (e) { console.warn("vignette", r.id, e); } }
    const ids = c.rows.map(r => r.id).filter(k => A.de[k]); if (DRAFT && A.de[DRAFT] && !ids.includes(DRAFT)) ids.push(DRAFT); if (!ids.length) return;
    reorder(A.de, ids); reorder(A.en, ids); reorder(D.de, ids); reorder(D.en, ids);
  }
  // apply cached list to the Daggerheart tool's scenario table SC
  function applyDh(SC) {
    const c = cached("daggerheart") || { rows: [] };
    window.RPG_WIP = (c.rows || []).filter(r => r.wip).map(r => r.id);
    const hm = c.rows.find(r => r.id === "hollowmere" && r.content);
    if (hm) { try { SC.hollowmere = dh(hm.content, null, null); } catch (e) { console.warn(e); } }
    const be = SC.hollowmere && SC.hollowmere.L.en, bd = SC.hollowmere && SC.hollowmere.L.de;
    for (const r of c.rows) if (r.content && r.id !== "hollowmere") { try { SC[r.id] = dh(r.content, be, bd); } catch (e) { console.warn("scenario", r.id, e); } }
    const dr = draftCached();
    if (DRAFT && dr && dr.system === "daggerheart") { try { SC[DRAFT] = dh(dr.content, be, bd); draftBadge(); } catch (e) { console.warn("draft", e); } }
    const ids = c.rows.map(r => r.id).filter(k => SC[k]); if (DRAFT && SC[DRAFT] && !ids.includes(DRAFT)) ids.push(DRAFT); if (ids.length) reorder(SC, ids);
  }

  // ---- card library (custom card texts from the admin area) ----
  const CKEY = s => "rpg-cards-" + s;
  function applyCards(system, target) {
    let c = null; try { c = JSON.parse(localStorage.getItem(CKEY(system)) || "null"); } catch (e) {}
    if (!c || !c.rows || !target) return;
    if (system === "kdm") {
      for (const r of c.rows) { if (r.text_de) target.de[r.name] = r.text_de; if (r.text_en || r.text_de) target.en[r.name] = r.text_en || r.text_de; }
      return;
    }
    for (const sc of Object.values(target)) for (const lg of ["de", "en"]) {
      const x = sc && sc.L && sc.L[lg]; if (!x) continue;
      for (const r of c.rows) {
        const tx = lg === "de" ? r.text_de : (r.text_en || r.text_de); if (!tx) continue;
        const d = x.feat && x.feat[r.name] !== undefined ? x.feat : x.items && x.items[r.name] !== undefined ? x.items : (x.cards = x.cards || {});
        d[r.name] = tx;
      }
    }
  }
  async function refreshCards(system) {
    if (!SB) return { changed: false };
    let old = null; try { old = JSON.parse(localStorage.getItem(CKEY(system)) || "null"); } catch (e) {}
    const rows = await rest("cards?select=name,text_de,text_en,updated_at&system=eq." + system + "&order=name");
    const sig = x => JSON.stringify((x || []).map(r => [r.name, r.updated_at]));
    const changed = sig(old && old.rows) !== sig(rows);
    try { localStorage.setItem(CKEY(system), JSON.stringify({ rows, at: Date.now() })); } catch (e) {}
    return { changed: changed && (rows.length > 0 || !!(old && old.rows && old.rows.length)) };
  }
  // background refresh; shows a small banner when the library changed
  function watch(system, builtIn) {
    if (DRAFT) fetchDraft().then(ch => { if (ch) location.reload(); }).catch(() => {});
    Promise.all([refresh(system), refreshCards(system).catch(() => ({ changed: false }))]).then(([res, cr]) => {
      if (!res.changed && cr.changed) res = { changed: true, first: false };
      if (!res.changed) return;
      if (res.first) {
        const ids = res.rows.map(r => r.id).join(","), same = builtIn && ids === builtIn.join(",") && !res.rows.some(r => r.content);
        if (!same) location.reload();
        return;
      }
      const b = document.createElement("div");
      b.setAttribute("role", "status");
      b.style.cssText = "position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:99;background:#1b1916;color:#efe6d4;border:1px solid #6b5a3c;border-radius:10px;padding:10px 14px;font:600 14px Inter,system-ui,sans-serif;display:flex;gap:12px;align-items:center;box-shadow:0 8px 30px rgba(0,0,0,.5)";
      const lang = (document.documentElement.lang || "de").slice(0, 2);
      b.innerHTML = (lang === "de" ? "Inhalte wurden aktualisiert." : "Content was updated.") + ' <button style="min-height:36px;padding:6px 12px;border-radius:8px;border:0;background:#c9a96a;color:#1b1406;font:700 13px Inter,sans-serif;cursor:pointer">' + (lang === "de" ? "Neu laden" : "Reload") + "</button>";
      b.querySelector("button").onclick = () => location.reload();
      document.body.appendChild(b);
    }).catch(() => {});
  }
  // library for the start page / member area: [{id, system, ...meta}]
  async function library() {
    const rows = await rest("vignettes?select=id,system,position,meta,wip&order=position");
    return rows.map(r => ({ id: r.id, system: r.system, ...r.meta, wip: !!r.wip }));
  }
  window.RPGVG = { kdm, dh, refresh, applyKdm, applyDh, applyCards, refreshCards, watch, library, sp, L };
})();
