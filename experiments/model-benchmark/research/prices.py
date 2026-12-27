"""Free: read fal.ai's own model list and unit prices (nothing is generated). Key is read from .env, never printed."""
import sys,json,urllib.request,urllib.parse
from pathlib import Path
R=next((p for p in Path(__file__).resolve().parents if (p/'.env').exists()),None) or sys.exit('No .env with FAL_KEY in any folder above')
sys.path.insert(0,str(R.parent/'StudioKit/tools')); import studio
K=studio.api_key(R)
def get(u):
    try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Key '+K}),timeout=60))
    except urllib.error.HTTPError as e: return {'error':e.code,'body':e.read().decode()[:300]}
def models(cat,pages=6):
    out=[];cur=None
    for _ in range(pages):
        q={'category':cat,'limit':100,'status':'active'}; 
        if cur:q['cursor']=cur
        d=get('https://api.fal.ai/v1/models?'+urllib.parse.urlencode(q)); 
        if 'error' in d: print(d); break
        out+=d['models']; cur=d.get('next_cursor')
        if not d.get('has_more'): break
    return out
def prices(ids):
    r={}
    for i in range(0,len(ids),40):
        d=get('https://api.fal.ai/v1/models/pricing?'+urllib.parse.urlencode([('endpoint_id',x) for x in ids[i:i+40]]))
        if 'error' in d:
            if len(ids[i:i+40])>1:
                for x in ids[i:i+40]: r|=prices([x])
            continue
        for p in d['prices']: r[p['endpoint_id']]=(p['unit_price'],p['unit'])
    return r
if __name__=='__main__':
    allm={}
    for c in sys.argv[1:]:
        for m in models(c): allm[m['endpoint_id']]={'cat':c,'name':m['metadata'].get('display_name'),'updated':m['metadata'].get('updated_at','')[:10],'date':m['metadata'].get('date','')[:10]}
    pr=prices(list(allm))
    for k in allm: allm[k]['price'],allm[k]['unit']=pr.get(k,(None,None))
    out=Path(__file__).parent/'fal_models_2026-12-25.json'; old=json.loads(out.read_text()) if out.exists() else {}
    out.write_text(json.dumps(old|allm,indent=1)); print(len(allm),len(pr))
