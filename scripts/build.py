import json,sys,re,unicodedata,datetime as dt,collections
S=sys.argv[1]
R=json.load(open(S+'/rows.json'))+json.load(open(S+'/rows2.json'))
def a(s): return unicodedata.normalize('NFKD',str(s).lower().replace('’',"'")).encode('ascii','ignore').decode().replace('’',"'")
CLUB=[(r'jalon|rene [rt]hone \(le jalon',"IMPH Le Jalon"),(r'acaci?a|acacais',"Les Acacias"),(r'accueil mosan|acceuil mosan|^mosan|^mosen|team mosan|les mosans|tireurs d.elite mosan',"Accueil Mosan"),
(r'pilifs',"Villa Pilifs"),(r'aiclasport',"Aiclasports"),(r'^alba',"Albatros"),(r'amah',"AMAH"),(r'amis de la boccia',"Les Amis de la Boccia"),
(r'apri',"IMPH Les Apris"),(r'aquaph',"Aquaphiles"),(r'as en voiturette',"As en voiturette"),(r'garances',"Les Garances"),(r'kangourou',"Notre Maison – Kangourous"),
(r'synapse',"Synapse"),(r'atlash|pommeraie',"Atlash"),(r'azur',"Azuré Bleu"),(r'batoulu',"Batoulu"),
(r'bistic?h?is? ?(b\b|baulers)|bistichis b',"Bistichis Baulers"),(r'bisti?t?chis? ?(c\b|court)|^la courtine',"Bistichis Courtine"),(r'bisti',"Bistichis"),
(r'emeraude baulers',"Emeraude Baulers"),(r'bothey',"Bothey Club"),(r'boulaie',"La Boulaie"),(r'carpe diem',"Carpe Diem"),(r'carpe mosan',"La Carpe Mosane"),
(r'centre ardenne',"Centre Ardenne"),(r'terranova',"Centre de jour Terranova"),(r'roseraie',"Mutien-Marie – Roseraie"),(r'pouly',"Mutien-Marie – Pouly"),
(r'tou?rv?nevent',"Mutien-Marie – Tournevent"),(r'mutien',"Mutien-Marie"),(r'ourson',"Les Oursons"),(r'saint\W*lambert',"Centre Saint-Lambert"),
(r'chateau joux',"Château Joux"),(r'chateaux? v',"Château Vert"),(r'chry?h?oupi',"Chryhoupis"),(r'chrysalis',"Chrysalis"),(r'cordee|ifa|^ifa ',"La Cordée Sports"),
(r'marthe et marie',"CS Marthe et Marie"),(r'dahut',"Dahuts"),(r'dauphin',"Les Dauphins"),(r'fil de soi',"Fil de Soi"),(r'funambule|^fun ',"Funambules"),
(r'gai sejour',"Gai Séjour"),(r'gardian',"Le Gardian"),(r'gaty',"Le Gaty"),(r'glycine|iris|azalee|pensee|mariu?embou?rg|mb sante|^mbs$',"Mariembourg Santé"),
(r'goeland|projets brasier',"Les Goélands"),(r'gringos',"Les Gringos"),(r'handi ?sport addict|^hsa$',"Handi Sport Addict"),(r'havima',"Havima"),(r'heureu|^ha$',"Heureux Abri"),
(r'veldemans',"Home Jean Veldemans"),(r'kegeljan|sari\b|^sari',"Le Sari"),(r'houblon',"Les Houblonneux"),(r'chretienne|^isc',"Institut Sainte-Chrétienne"),
(r"^l'accueil|institut l.accueil","L'Accueil"),(r'essentiel',"L'Essentiel"),(r'cime',"École La Cime"),(r'grattiere',"La Grattière"),(r'pilerie',"La Pilerie"),
(r'ruche|move.?it',"Move It (La Ruche)"),(r'salamandre',"La Salamandre"),(r'^sapi|sapiniere',"La Sapinière"),(r'^le code',"Le Code"),(r'maillon',"Le Maillon d'O²"),
(r'potter',"Potter's Club"),(r'renouv',"Le Renouveau"),(r'truc?k|truket',"Le Trucket"),(r'copains',"Les Copains"),(r'cocc?inn?el',"Les Coccinelles"),
(r'lions? de braine',"Les Lions de Braine"),(r'panda|olivier',"Les Pandas (Les Oliviers)"),(r'renards',"Les Renards de Volaiville"),(r'touristes|momignois',"Les Touristes de Momignies"),
(r'zouave',"Les Zouaves"),(r'maison de mont',"Maison de Mont"),(r'nuan|upea',"Nuances"),(r'oxygene',"Oxygène"),(r'pe?la ?jo|pelagie',"Péla JO"),
(r'reumonjoie|remonjoie|^srj',"SRJ Reumonjoie"),(r'solignac',"SAJA Solignac"),(r'tago|jardins du 8e',"Tago"),(r'timber',"Timber"),(r'revivre a sugny',"Revivre à Sugny"),
(r'athenee royale? de chimay',"Athénée Royal de Chimay"),(r'sisahm',"SISAHM"),(r'^la ?rose$',"La Rose"),(r'appui',"L'Appui"),(r'^oscar',"OSCAR"),(r'arche namur',"L'Arche Namur"),(r'clarine',"La Clarine Volante"),(r'^asph',"ASPH Sports"),(r'^andenne',"Andenne"),(r'^calamine',"Calamine"),(r'blanche fontaine',"La Blanche Fontaine"),
]
JUNK=r'^(\d+|;,n|f|gtrg|la b|aucun|pas de club|option 1|nous confirmons.*|si mon club.*|\(non precise\))$'
PERS=set(l.strip().lower() for l in open(S+'/personnes.txt',encoding='utf-8') if l.strip()) if __import__('os').path.exists(S+'/personnes.txt') else set()  # noms de particuliers, hors dépôt
def club(c):
    k=a(c).strip()
    if re.match(JUNK,k): return '(non précisé)'
    if k in PERS: return 'Particulier'
    for p,n in CLUB:
        if re.search(p,k): return n
    c=re.sub(r'(?i)^asbl\s+|\s+asbl$','',c.strip())
    c=re.sub(r'[\s_-]*\d+([\s,/&-]*(et|\d))*\s*$','',c).strip(' -,')
    return c[:1].upper()+c[1:] if c else '(non précisé)'
SPORT=[(r'^ag\b','Assemblée générale'),(r'^apa','Journée APA'),(r'badminton','Badminton'),(r'basket','Basket'),(r'boccia|tournoi','Boccia'),(r'bowling','Bowling'),
(r'challenge','Challenge Multisports'),(r'futsal|mini-?foot','Mini-foot'),(r'handball','Handball'),(r'handifoot','Handifoot'),(r'hippo','Hippothérapie'),(r'kayak','Kayak'),
(r'kin-?ball','Kin-Ball'),(r'labyrinthe','Journée détente'),(r'les 2h','Relais de 2h'),(r'^marche','Marche loisir'),(r'natation','Natation'),(r'netball','Netball'),
(r'pqr|poire','Poire qui roule'),(r'ski','Ski'),(r'petanque','Pétanque'),(r'peche','Pêche'),(r'relais velo','Relais vélo'),(r'remise','Remise des prix'),
(r'montagne','Séjour montagne'),(r'tdlmb','Tous dans le même bateau'),(r'tennis de table','Tennis de table'),(r'^tir','Tir à air'),(r'unihoc','Unihoc'),(r'voile','Voile'),(r'zumba','Zumba')]
PLACES=[('beaumont','Beaumont'),('heron','Héron'),(r'\bhuy','Huy'),('couvin','Couvin'),(r'marche(-| )en|bowling.*\bmarche','Marche-en-Famenne'),('tabora','Namur (Tabora)'),(r'namur','Namur'),
('belgrade','Belgrade'),('lodelinsart','Lodelinsart'),('miavoye','Miavoye'),('beauraing','Beauraing'),('ciney','Ciney'),('philippeville','Philippeville'),('libin','Libin'),
('andenne','Andenne'),('rochefort','Rochefort'),('jambes','Jambes'),(r'saint.?servais|/ ss /','Saint-Servais'),(r'mariembourg|/ mbg /','Mariembourg'),('gembloux','Gembloux'),
(r'\bsari\b','Le Sari'),('hamois','Hamois'),('gerpinnes','Gerpinnes'),('winenne','Winenne'),('onhaye','Onhaye'),('tubize','Tubize'),(r'bruxelles|bxl|\bbx\b','Bruxelles'),
('chiny','Chiny'),('marchienne','Marchienne-au-Pont'),('farciennes','Farciennes'),('braine','Braine-l\'Alleud'),(r"eau d'heure",'Lacs de l\'Eau d\'Heure'),('barvaux','Barvaux'),
('neuville','Neuville'),('snow world','Snow World'),('malonne','Malonne'),('sneh','SNEH'),('kayak','Dinant (Lesse)'),('adeps','ADEPS')]
MARCHES={'froidchapelle':'Froidchapelle','thuin':'Thuin','sugny':'Sugny','solieres':'Solières'}
def season_of(d):
    y,m=d.year,d.month
    return f'{y%100:02d}-{(y+1)%100:02d}' if m>=8 else f'{(y-1)%100:02d}-{y%100:02d}'
out=[]
for r in R:
    p=r['path']; pa=a(p); top=pa.split(' / ')[0]; title=p.split(' / ')[-1]; ta=a(title)
    sport=None
    if "adapt'day" in pa: sport="Sport Adapt'Day"
    elif re.search(r'pqr|poire',pa): sport='Poire qui roule'
    elif 'boccia' in pa and 'tournoi' in pa: sport='Boccia'
    else:
        for pat,n in SPORT:
            if re.search(pat,top): sport=n; break
    sport=sport or p.split(' / ')[0]
    place=''
    for pat,n in PLACES:
        if re.search(pat,pa): place=n; break
    sh=r['sheet']; sa=a(sh)
    if sport=='Marche loisir':
        for k,v in MARCHES.items():
            if k in sa: place=v
    grp=''
    m=re.search(r'(?:groupe|\bgr?)\s*(\d)\b',pa) or re.search(r'namur\s*"?(\d)',pa)
    if m: grp=f' G{m[1]}' if 'namur' not in (m.re.pattern) else f' {m[1]}'
    if sport=='Bowling' and 'namur' in pa:
        m=re.search(r'namur\s*"?\s*(\d)|groupe\s*(\d)',pa); 
        if m: grp=' '+(m[1] or m[2]); place='Namur'
    fin=re.search(r'final|super|selection',ta)
    if sport=='Challenge Multisports':
        disc='Triathlon' if 'triathlon' in ta else 'Duathlon' if 'duathlon' in ta else 'Jogging-Cross' if 'jogging' in ta else 'Natation' if 'natation' in ta else 'Boccia' if 'boccia' in ta else 'Athlétisme' if 'athl' in ta else title
        ev=f'CM {disc} {place}'.strip()
    elif sport=='Journée APA': ev=f'Journée APA {place}'.strip()
    elif sport=="Sport Adapt'Day": ev=("Fête 25 ans Andenne" if 'anniversaire' in ta else f"Sport Adapt'Day {place}")
    elif sport=='Boccia' and 'tournoi' in pa: ev=f'Tournoi de Boccia {place}'.strip()
    elif sport=='Poire qui roule': ev='Poire qui roule – '+('écoles' if 'ecole' in ta else 'institutions')
    elif fin: ev=f'{sport} – finale / super'
    elif sport=='Remise des prix': ev='Remise des prix'
    else:
        if sport=='Basket': place='Belgrade'
        ev=f'{sport} {place}{grp}'.strip()
    # manche
    manche=sh.strip()
    m=re.match(r'r[ée]ponses? au formulaire (\d+)',sa)
    if m: manche=f'J{m[1]}' if sum(1 for x in R if x['fid']==r['fid'] and x['sheet']==sh)>=0 and re.match(r'(26-27)',r['saison']) else ''
    elif re.fullmatch(r'\d',sa): manche='J'+sa
    m=re.match(r'^j\s*(\d)',sa,re.I)
    if m: manche='J'+m[1]
    # date
    ts=r['ts'][:10] if r['ts'] else None
    d=r['sdate'] or r['tdate']; approx=False
    if sport=='Assemblée générale': r['equipes']=r['participants']=None
    out.append(dict(s=r['saison'],sp=sport,ev=ev,li=place or '—',ma=manche,d=d,ts=ts,c=club(r['club']),c0=r['club'],eq=r['equipes'],pa=r['participants'],pr=r['present'],fid=r['fid'],sh=sh))
# per (fid,sheet): event date & season fix
grp=collections.defaultdict(list)
for o in out: grp[(o['fid'],o['sh'])].append(o)
for k,L in grp.items():
    tss=sorted(o['ts'] for o in L if o['ts'])
    tmax=dt.date.fromisoformat(tss[-1]) if tss else None
    d=L[0]['d']; approx=False
    if d:
        d=dt.date.fromisoformat(d)
        if tmax and tmax>d+dt.timedelta(days=45):  # wrong year in title
            try: d=d.replace(year=tmax.year)
            except: pass
            if d<tmax-dt.timedelta(days=45): d=d.replace(year=d.year+1)
    elif tmax: d=tmax; approx=True
    for o in L:
        o['d']=d.isoformat() if d else None; o['ax']=approx
        if d and not approx: o['s']=season_of(d)
        elif d and ("Adapt" in o['sp'] or o['sp'] in ('Journée APA','Poire qui roule')): o['s']=season_of(d)
json.dump(out,open(S+'/data_full.json','w'),ensure_ascii=False)
c=collections.Counter(o['c'] for o in out); print('clubs',len(c))
print(sorted(c.items(),key=lambda x:-x[1])[:200])
e=collections.Counter((o['sp'],o['ev']) for o in out); print('events',len(e))
for k,v in sorted(e.items()): print(v,k)
print(collections.Counter(o['s'] for o in out))
