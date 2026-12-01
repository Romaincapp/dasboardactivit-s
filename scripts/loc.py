import openpyxl,glob,collections,re,json,sys
sys.argv=['x','.']
src=open('scripts/build.py').read()
ns={}; exec(src.split('SPORT=[')[0],ns)
club=ns['club']
final=set(r['club'] for r in json.load(open('data/inscriptions-esenca.json'))['rows'])
ART=re.compile(r"(?i)^(le|la|les|l')\s*")
MERGE={'Bocciabri':'Heureux Abri','Touristes':'Heureux Abri','Lions de Braine':'Sapinière','Chevreuils':'Gai Séjour','Arche Namur':'Cordée Sports','Mutien-Marie':'Mutien-Marie – Gaty','Clarine Volante':'Clarine'}
def fin(raw):
    c=club(raw); c=ART.sub('',c).strip()
    c=c[:1].upper()+c[1:]
    for k,v in MERGE.items():
        if c.startswith(k) and c not in final: c=v
    return c
info=collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
for f in glob.glob('dl/*.xlsx'):
    try: wb=openpyxl.load_workbook(f,read_only=True)
    except Exception: continue
    for ws in wb.worksheets:
        rows=ws.iter_rows(values_only=True)
        try: h=[str(x or '') for x in next(rows)]
        except StopIteration: continue
        ci=[i for i,x in enumerate(h) if re.search(r'nom de (votre|l.)\s*(groupe|club|institution)|^institutions?$|^nom de votre club|^club|nom du club',x,re.I)]
        ai=[i for i,x in enumerate(h) if re.search(r'adresse(?!.*mail)|cp \+|localit|commune',x,re.I)]
        mi=[i for i,x in enumerate(h) if re.search(r'mail',x,re.I)]
        if not ci: continue
        for r in rows:
            if not r or ci[0]>=len(r) or not r[ci[0]]: continue
            c=fin(str(r[ci[0]]))
            for i in ai:
                if i<len(r) and r[i]: info[c]['adr'][re.sub(r'\s+',' ',str(r[i]))[:120]]+=1
            for i in mi:
                if i<len(r) and r[i] and '@' in str(r[i]): info[c]['dom'][str(r[i]).split('@')[-1].lower().strip()]+=1
out={}
for c in sorted(final):
    d=info.get(c) or {'adr':collections.Counter(),'dom':collections.Counter()}
    out[c]={'adr':dict(d['adr'].most_common(4)),'dom':[x for x,_ in d['dom'].most_common(4)]}
json.dump(out,open('loc-info.json','w'),ensure_ascii=False,indent=0)
print(sum(1 for v in out.values() if v['adr']),'clubs avec adresse;',sum(1 for v in out.values() if v['dom']),'avec email')
