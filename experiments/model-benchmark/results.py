import csv,json,collections; from pathlib import Path
B={}
for c in json.load(open('research/billed.json')).values(): B.setdefault(c['name'],[]).append(c)
V=collections.defaultdict(list); [V[(r['set'],r['job'],r['file'])].append(r) for r in csv.DictReader(open('blind_reviews.csv'))]
W=csv.writer(open('RESULTS.csv','w')); W.writerow(['set','job','shot','model_key','model_id','take','est_usd','blind_scores','verdict','faults_seen','file']); n=0
for j in sorted(Path('.').glob('set?/*/*.json')):
    d=json.load(open(j)); s=j.stem.split('__')
    if len(s)<3 or 'model' not in d: continue
    v=V.get((j.parts[0][-1],j.parts[1],j.stem),[]); ps=[r['verdict'] for r in v]
    W.writerow([j.parts[0][-1],j.parts[1],s[0],s[1],d['model'],s[2],d.get('cost_usd_est'),' '.join(r['overall'] for r in v),('PASS' if ps and set(ps)=={'PASS'} else 'REJECT' if ps and set(ps)=={'FAIL'} else 'SPLIT' if ps else 'not blind-judged'),' / '.join(r['fault'] for r in v),d.get('file','')]); n+=1
print(n)
