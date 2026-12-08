import json,itertools,random,sys,glob,os
sys.path.insert(0,'/home/claude/kdm-gm')
TIPS=json.load(open('/home/claude/kdm-gm/tips.json'))['de']
sp=lambda s:s.split(' ¦ ')[0] if isinstance(s,str) else s
def run(path):
    d=json.load(open(path)); vid=d['id']; items={sp(k) for k in d.get('items',{})}|set(d.get('tips',{}))
    names={c['n'] for c in d['chars']}; probs=set(); refs={}
    def ref(n,kind,where): refs.setdefault(n,(kind,where))
    for c in d['chars']:
        for g in c['gear']:ref(g,'gear','Start '+c['n'])
        for f in c['fa']:ref(f,'fa','Start '+c['n'])
    acts=d['acts']; chs=[(ai,ci,c) for ai,a in enumerate(acts) for ci,c in enumerate(a.get('choices',[]))]
    sizes=[len(c['opts']) for _,_,c in chs]; total=1
    for n in sizes: total*=n
    if total<=40000: combos=itertools.product(*[range(n) for n in sizes])
    else:
        random.seed(1); combos=(tuple(random.randrange(n) for n in sizes) for _ in range(40000))
    trk={t['id']:(t['min'],t['max'],t['start']) for t in d.get('trackers',[])}
    for combo in combos:
        gear={c['n']:list(c['gear']) for c in d['chars']}; t={k:v[2] for k,v in trk.items()}
        sel={}
        def ok(w):
            for cd in (w or []):
                cid,l=cd.split(':',1);neg=l.startswith('!');allowed=(l[1:] if neg else l).split('|')
                hit=[x for x in sel if x==cid]
                if not hit:return False
                if (sel[cid] in allowed)==neg:return False
            return True
        valid=True
        for (ai,ci,c),oi in zip(chs,combo):
            if not ok(c.get('when')):continue
            o=c['opts'][oi]
            if not ok(o.get('when')):valid=False;break
            if c.get('id'):sel[c['id']]=o.get('id',str(oi))
            if c.get('req') and c['req'][1] not in gear[c['req'][0]]: continue
            if o.get('req') and o['req'][1] not in gear[o['req'][0]]: break
            for f in o.get('fx',[]):
                w,k=f[0],f[1]; v=f[2] if len(f)>2 else None
                where=f"Akt {ai+1} · {sp(c['q'])} → {sp(o['l'])}"
                if w=='mod' or w=='xday':continue
                if w=='go':
                    m=d['acts'][ai].get('map') or {}
                    if k not in [n['id'] for n in m.get('nodes',[])]: probs.add(f"Kartenort unbekannt {k}: {where}")
                    continue
                if w=='trk':
                    if k not in t: probs.add(f"unbekannter Tracker {k}: {where}");continue
                    t[k]=max(trk[k][0],min(trk[k][1],t[k]+v));continue
                if w=='holder':
                    if k and k!='?' and k not in names: probs.add(f"Träger unbekannt {k}: {where}")
                    continue
                if w not in('all','?') and w not in names: probs.add(f"Figur unbekannt '{w}': {where}");continue
                who=list(names) if w=='all' else ([n for n in names if k!='-gear' or v in gear[n]][:1] or [sorted(names)[0]]) if w=='?' else [w]
                if k=='+gear':
                    ref(v,'gear',where)
                    for x in who: gear[x].append(v)
                elif k=='-gear':
                    for x in who:
                        if v not in gear[x]: probs.add(f"{x} soll '{v}' verlieren, hat es aber nicht (Weg: {where})")
                        else: gear[x].remove(v)
                elif k in('+fa','+dis','+ab'): ref(v,{'+fa':'fa','+dis':'dis','+ab':'ab'}[k],where)
                elif k in('surv','ins','cou','und','years','mem','Movement','Accuracy','Strength','Evasion','Luck','Speed','-dis','-fa','-ab'): pass
                else: probs.add(f"unbekannter Effekt {k}: {where}")
    missing={n:r for n,r in refs.items() if n not in TIPS and n not in items}
    return d,probs,refs,missing
if __name__=='__main__':
    for p in sorted(glob.glob('/home/claude/kdm-gm/vg/*.json')):
        d,probs,refs,missing=run(p)
        print('###',d['id'],sp(d['name']),'| Referenzen',len(refs))
        for x in sorted(probs):print('  FEHLER',x)
        for n,(k,w) in sorted(missing.items()):print('  ohne Kartentext',k,n,'·',w)
