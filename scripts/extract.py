import openpyxl,sys,re,json,datetime as dt,unicodedata
S=sys.argv[1]
MOIS={'jan':1,'fev':2,'fév':2,'feb':2,'mar':3,'avr':4,'av':4,'apr':4,'mai':5,'juin':6,'juil':7,'aou':8,'aoû':8,'sep':9,'oct':10,'nov':11,'dec':12,'déc':12}
def norm(s): return re.sub(r'\s+',' ',str(s or '')).strip()
def low(s): return unicodedata.normalize('NFKD',norm(s).lower()).encode('ascii','ignore').decode()
def season_year(se,m): a=2000+int(se[:2]); return a if m>=8 else a+1
def parse_date(s,se):
    s0=norm(s); s=low(s)
    m=re.search(r'(\d{1,2})\s*[/.-]\s*(\d{1,2})\s*[/.-]\s*(\d{2,4})',s)
    if m:
        d,mo,y=map(int,m.groups()); y=y+2000 if y<100 else y
        try: return dt.date(y,mo,d)
        except: pass
    m=re.fullmatch(r'(\d{2})(\d{2})(\d{4}|\d{2})?',s.replace(' ',''))
    if m:
        d,mo=int(m[1]),int(m[2]); 
        if 1<=d<=31 and 1<=mo<=12:
            y=int(m[3]) if m[3] else None
            if y and y<100: y+=2000
            try: return dt.date(y or season_year(se,mo),mo,d)
            except: pass
    m=re.search(r'\b(\d{1,2})\s+([a-z]{2,9})\.?(?:\s+(\d{2,4}))?',s)
    if m:
        k=m[2]
        for p,mo in MOIS.items():
            pp=low(p)
            if k.startswith(pp):
                y=int(m[3]) if m[3] else season_year(se,mo)
                if y<100: y+=2000
                try: return dt.date(y,mo,int(m[1]))
                except: pass
    return None
EXC_N=('pmr','chaise','educ','étudiant','etudiant','mobilit','medaille','repas','accompagn','assiette','telephone','pain','fricand','hamburger','frites','sauce','soupe','superieur')
def classify(h):
    l=low(h)
    if l.startswith('horodateur') or 'e-mail' in l or l.startswith('commentaire'): return None
    if ('present' in l or 'presence' in l) and 'personne' not in l: return 'pres'
    if re.match(r"^(club|nom du club|nom de votre (groupe|institution|club)|nom de l'institution|nom de l'ecole|institution|quels sont les noms? des clubs)",l) and 'membre' not in l and 'affili' not in l: return 'club'
    if any(x in l for x in EXC_N): return None
    if re.match(r'^(equipe ?\d|equipe\(s\)|cochez vos equipes|merci de confirmer vos equipes|sans bumper|avec bumper)',l): return 'teams'
    if ('equipe' in l and ('nombre' in l or 'combien' in l)) or 'triplette' in l or l in ('avec rail','sans rail'): return 'teams'
    if re.search(r'nombre de (participant|sportif|tireur|personne|joueur)|combien de (participant|personne|joueur)|nombre de participants aux',l): return 'npart'
    if re.search(r'^joueur|^athl|nageur|coureurs|tireur|^nom prenom des participants|participants aux apa|^inscrire|individuels|^nom \+ prenom|^joueurs|^ajouter des athl',l): return 'names'
    return None
BAD_CLUB=('je ne suis pas','mon club n','autre','other','pas dans la liste')
def cnt_names(v,h):
    if v is None or isinstance(v,(int,float,dt.datetime)): return 0
    toks=[t for t in re.split(r'[\n;,]+',str(v)) if re.search(r'[a-zA-Z]{2}',t)]
    if 'taille' in low(h): return round(len(toks)/3)
    return len(toks)
def num(v):
    if isinstance(v,bool): return 0
    if isinstance(v,(int,float)): return v
    m=re.match(r'\s*(\d+)',str(v or '')); return int(m[1]) if m else 0
out=[]; log=[]
for l in open(S+'/targets.tsv'):
    se,path,fid=l.rstrip('\n').split('\t')
    try: wb=openpyxl.load_workbook(f'{S}/dl/{fid}.xlsx',data_only=True,read_only=True)
    except Exception as e: log.append(('ERR',path)); continue
    title=path.split(' / ')[-1]
    for ws in wb.worksheets:
        rows=[r for r in ws.iter_rows(values_only=True) if r and any(c not in (None,'') for c in r)]
        if not rows: continue
        hdr=[norm(h) for h in rows[0]]
        if not any(h.startswith('Horodateur') for h in hdr): continue
        if re.match(r'(?i)\s*(feuille|valeurs|copie|r[ée]cap)',ws.title) and len(wb.worksheets)>1: continue
        cls=[classify(h) for h in hdr]
        if 'club' not in cls: log.append(('NOCLUB',se,path,ws.title,hdr[:8])); 
        ts=[r[0] for r in rows[1:] if isinstance(r[0],dt.datetime)]
        n=0
        for r in rows[1:]:
            r=list(r)+[None]*(len(hdr)-len(r))
            if not isinstance(r[0],dt.datetime): continue
            club=None
            for i,c in enumerate(cls):
                if c=='club':
                    v=norm(r[i])
                    if v and not any(low(v).startswith(b) for b in BAD_CLUB if b): club=v; break
            pres=None
            for i,c in enumerate(cls):
                if c=='pres' and r[i] not in (None,''):
                    pres= not low(r[i]).startswith('non')
            teams=sum((num(r[i]) if (isinstance(r[i],(int,float)) or re.match(r'\s*\d+\s*$',str(r[i]))) else cnt_names(r[i],'')) for i,c in enumerate(cls) if c=='teams' and r[i] not in (None,''))
            npart=sum(num(r[i]) for i,c in enumerate(cls) if c=='npart' and r[i] not in (None,''))
            toks=set()
            for i,c in enumerate(cls):
                if isinstance(r[i],str) and (c=='names' or (c is None and i>1 and re.match(r'^[^,\n]{2,40} - [^,\n]{2,}',r[i]))):
                    tt=[low(t) for t in re.split(r'[\n;,]+',r[i]) if re.search(r'[a-zA-Z]{2}',t)]
                    if 'taille' in low(hdr[i]): toks.update(f'{i}-{k}' for k in range(round(len(tt)/3)))
                    else: toks.update(tt)
            names=len(toks)
            em=None
            for i,h in enumerate(hdr):
                if low(h) in ('adresse e-mail','adresse mail','e-mail','mail') and r[i]: em=low(r[i]); break
            if not club and not em and not (teams or npart or names): continue
            out.append(dict(saison=se,path=path,fid=fid,sheet=ws.title.strip(),club=club,email=em,present=pres,
                equipes=teams or None,participants=npart or names or None,
                ts=r[0].isoformat() if isinstance(r[0],dt.datetime) else None,
                sdate=(parse_date(ws.title,se) or None) and parse_date(ws.title,se).isoformat(),
                tdate=(parse_date(title,se) or None) and parse_date(title,se).isoformat()))
            n+=1
em2={}
import collections
for o in out:
    if o['club'] and o['email']: em2.setdefault(o['email'],collections.Counter())[o['club']]+=1
for o in out:
    if not o['club'] and o['email'] in em2: o['club']=em2[o['email']].most_common(1)[0][0]; o['club_src']='email'
    if not o['club']: o['club']='(non précisé)'
json.dump(out,open(S+'/rows.json','w'),ensure_ascii=False)
print(len(out)); 
for x in log: print(x)
