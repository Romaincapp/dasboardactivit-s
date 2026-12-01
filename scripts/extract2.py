import openpyxl,sys,re,json,datetime as dt,collections
S=sys.argv[1]; out=[]
T={l.split('\t')[2].strip():l.split('\t') for l in open(S+'/targets.tsv')}
def row(se,path,fid,sheet,club,part=None,eq=None,d=None):
    out.append(dict(saison=se,path=path,fid=fid,sheet=sheet,club=club,email=None,present=True,equipes=eq,participants=part,ts=None,sdate=d,tdate=None))
for fid,(se,path,_) in T.items():
    try: wb=openpyxl.load_workbook(f'{S}/dl/{fid}.xlsx',read_only=True,data_only=True)
    except: continue
    names=[n.strip() for n in wb.sheetnames]
    if 'Infos inscriptions' in names:   # triathlon / duathlon
        d=None
        for r in wb.worksheets[0].iter_rows(values_only=True,max_row=3):
            for c in r:
                if isinstance(c,dt.datetime): d=c.date().isoformat()
        for ws in wb.worksheets:
            n=ws.title.strip()
            if re.match(r'(?i)infos|r[ée]cap|total|copie|feuille',n): continue
            cnt=0
            for r in ws.iter_rows(values_only=True):
                if r and isinstance(r[0],(int,float)) and any(isinstance(c,str) and c.strip() and 'chrono' not in c.lower() and len(c.strip())>1 for c in r[1:3]): cnt+=1
            if cnt: row(se,path,fid,'Infos',n,part=cnt,d=d)
    if fid=='1PPcfS7MfD1pIsW05jWsyl-4QKVxicybt':  # jogging-cross all seasons
        for ws in wb.worksheets:
            m=re.match(r'R[ée]cap (\d\d-\d\d)',ws.title)
            if not m: continue
            rows=list(ws.iter_rows(values_only=True)); hdr=[str(h or '').strip().lower() for h in rows[0]]
            ci=hdr.index('club'); c=collections.Counter()
            for r in rows[1:]:
                if len(r)>ci and r[ci] and str(r[0]).lower()!='ex.' and str(r[ci]).strip().upper()!='COPH': c[str(r[ci]).strip()]+=1
            for k,v in c.items(): row(m[1],'Challenge Multisport / Jogging-Cross Beauraing',fid,'Récap '+m[1],k,part=v)
    if 'VOILE SNEH' in path and se=='23-24':
        rows=list(wb.worksheets[0].iter_rows(values_only=True))
        for r in rows[3:]:
            if r and isinstance(r[0],dt.datetime) and r[2]: row(se,path,fid,'recap',str(r[2]),d=r[0].date().isoformat())
    if 'Kayak' in path:
        rows=list(wb.worksheets[0].iter_rows(values_only=True))
        dates=[]
        for c in rows[1][1:]:
            if isinstance(c,dt.datetime): dates.append(c.date())
            elif isinstance(c,str) and re.match(r'\d\d/\d\d/\d\d',c): dates.append(dt.datetime.strptime(c.strip(),'%d/%m/%y').date())
        for r in rows[3:]:
            if not r or not r[0]: continue
            for j,d in enumerate(dates):
                v=r[1+2*j] if len(r)>1+2*j else None
                if isinstance(v,(int,float)) and v>0: row(se,path,fid,d.isoformat(),str(r[0]),part=int(v),d=d.isoformat())
    if 'Voile 2025' in path:
        ws=wb['Liste présence pour le matin et'] if 'Liste présence pour le matin et' in wb.sheetnames else None
        if ws:
            c=collections.Counter(); cur=None
            for r in list(ws.iter_rows(values_only=True))[2:]:
                if not r or not r[1]: continue
                if r[0] and not str(r[0]).startswith('('): cur=str(r[0]).strip()
                if 'educ' in str(r[2] or '').lower(): continue
                if cur: c[cur]+=1
            for k,v in c.items(): row(se,path,fid,'Voile été',k,part=v,d='2025-08-25')
json.dump(out,open(S+'/rows2.json','w'),ensure_ascii=False)
cc=collections.Counter((o['path'][:40],o['saison']) for o in out)
for k,v in cc.items(): print(v,k, sum(o['participants'] or 0 for o in out if (o['path'][:40],o['saison'])==k))
