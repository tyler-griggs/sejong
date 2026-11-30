import json,re
P='.,?!"\'“”‘’…~()《》—-'
stories=[];cur=None;bad=0
for f in ['stories1.txt','stories2.txt','stories3.txt','stories4.txt','stories5.txt','hg1.txt','hg2.txt','hg3.txt','hg4.txt']:
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if not l.strip(): continue
        if l.startswith('@ '):
            sid,lv,t,te,blurb=l[2:].split('|'); cur={'id':sid,'lv':int(lv),'t':t,'te':te,'d':blurb,'s':[],'g':{}}
            m2=re.match(r'^hg(\d+)-(\d+)$',sid)
            if m2: cur.update({'ser':'hg','pt':int(m2.group(1)),'ch':int(m2.group(2))})
            stories.append(cur)
        elif l.startswith('> '):
            ko,en=l[2:].split('|'); sp=None
            m=re.match(r'^([가-힣]+(?: [가-힣]+){0,2}): ',ko)
            if m: sp=m.group(1); ko=ko[m.end():]
            cur['s'].append({'sp':sp,'ko':ko,'en':en})
        elif l.startswith('- '):
            p=l[2:].split('|')
            if len(p)!=3: print('BADG',f,n,l);bad+=1;continue
            cur['g'][re.sub('["“”\'‘’]','',p[0].strip(P))]=[p[1],p[2]]
        else: print('?',f,n,l)
# check coverage
for s in stories:
    used=set()
    for se in s['s']:
        toks=[]
        for w in se['ko'].split(' '):
            k=re.sub('["“”\'‘’]','',w.strip(P))
            if not k or not re.search('[가-힣]',k): toks.append([w,None]); continue
            toks.append([w,k])
            used.add(k)
            if k not in s['g']:
                # fall back to earlier stories
                pool=[o for o in stories if o.get('ser')==s.get('ser') and o is not s]+[o for o in stories if o.get('ser')!=s.get('ser')]
                found=next((o['g'][k] for o in pool if k in o['g']),None)
                if found: s['g'][k]=found
                else: print('MISSING',s['id'],repr(k));bad+=1
        se['tk']=toks
    for k in list(s['g']):
        if k not in used: print('UNUSED',s['id'],k)
print(len(stories),'stories',sum(len(s['s']) for s in stories),'sentences','bad',bad)
json.dump(stories,open('/home/claude/app/stories.json','w'),ensure_ascii=False,separators=(',',':'))
