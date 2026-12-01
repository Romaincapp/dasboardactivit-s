import sys
f='data/localites-clubs.csv'
club,loc=sys.argv[1],sys.argv[2]
L=open(f,encoding='utf-8-sig').read().split('\n'); ok=0
for i,l in enumerate(L):
    c=l.split(';')
    if c[0]==club: c[1]=loc; c[2]='Romain'; L[i]=';'.join(c); ok=1; print(L[i])
open(f,'w',encoding='utf-8-sig',newline='').write('\n'.join(L))
if not ok: print('NOT FOUND',club)
