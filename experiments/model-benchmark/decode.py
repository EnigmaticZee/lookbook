"""Collects the blind reviewers' CSVs from this session's log, joins them with the key, writes blind_reviews.csv."""
import json,re,csv; from pathlib import Path
K=json.load(open('blind_KEY.json')); R={}
log=next(Path.home().glob('.claude/projects/-Users-zee-Documents-Building-IslamSeries/f5b3ceb9*.jsonl'))
for l in open(log):
    if 'Subagent hand-back' not in l or 'tag/letter' not in l: continue
    for t in re.findall(r'<agent-message from=\\"(\w+)\\">(.*?)</agent-message>',l,re.S):
        for x in t[1].replace('\\n','\n').splitlines():
            x=x.strip().split(',')
            if x[0] in K and len(x)>=8: R[(t[0],x[0])]=x
rows=[]
for (a,t),x in sorted(R.items(),key=lambda z:(z[0][1],z[0][0])):
    v=next(i for i,c in enumerate(x) if c in('PASS','FAIL')); f=Path(K[t]); rows.append([a[:4],t,f.stem,'B' if 'setB' in str(f) else 'A',f.parent.name,x[v-1],x[v],' '.join(x[v+1:]),str(f)])
csv.writer(open('blind_reviews.csv','w')).writerows([['reviewer','blind_tag','file','set','job','overall','verdict','fault','path']]+rows)
if __name__=='__main__':
    import collections; T=collections.defaultdict(list)
    for r in rows: T[(r[4],r[3],r[2])].append((r[5]+r[6][0],r[7][:70]))
    for k,v in sorted(T.items()): print(k[1],k[2],' | '.join(a+' '+b for a,b in v))
    print(len(rows),{r[0] for r in rows})
