import json,glob,sys
recs=[];cats={};ids={};bad=0
for f in sorted(glob.glob('[wgp]*.txt')):
    t=f[0]; cat=None
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if not l.strip(): continue
        if l.startswith('#'):
            k,name=l[1:].split('|'); cat=k; cats[k]=name; continue
        p=l.split('|')
        if len(p)!=7: print('BAD',f,n,len(p),l); bad+=1; continue
        ko,en,b,be,j,je,note=[x.strip() for x in p]
        base=t+':'+ko; i=base; c=2
        while i in ids: i=f'{base}~{c}'; c+=1
        ids[i]=1
        r={'id':i,'t':t,'c':cat,'ko':ko,'en':en,'b':b,'be':be,'j':j,'je':je}
        if note: r['n']=note
        recs.append(r)
out='[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in recs)+'\n]\n'
open('/home/claude/app/cards.json','w').write(out)
json.dump(cats,open('/home/claude/app/cats.json','w'),ensure_ascii=False)
from collections import Counter
print(Counter(r['t'] for r in recs), len(recs), 'bad',bad)
print(Counter(r['c'] for r in recs))
