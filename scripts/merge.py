import json,sys,datetime
old,new=sys.argv[1],sys.argv[2]
p='data/inscriptions-esenca.json'; d=json.load(open(p)); n=0
for r in d['rows']:
    if r['club']==old: r['club']=new; n+=1
json.dump(d,open(p,'w'),ensure_ascii=False)
tot=sum(1 for r in d['rows'] if r['club']==new)
f='data/localites-clubs.csv'
L=open(f,encoding='utf-8-sig').read().split('\n'); out=[]
for l in L:
    c=l.split(';')
    if c[0]==old: continue
    if c[0]==new: c[3]=str(tot); l=';'.join(c)
    out.append(l)
open(f,'w',encoding='utf-8-sig',newline='').write('\n'.join(out))
open('CORRECTIONS.txt','a').write(f'{datetime.date.today()}: {old} -> {new}\n')
print(n,tot)
