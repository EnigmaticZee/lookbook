"""Free: what fal.ai really billed. Reads the billable units from each finished job and multiplies by the listed unit price."""
from bench import *; import urllib.request,glob,concurrent.futures as cf
sys.path.insert(0,'research'); import prices
J=[json.load(open(f)) for f in glob.glob('set?/*/*.json')]; J=[j for j in J if 'request_id' in j]
C=json.loads(Path('research/billed.json').read_text()) if Path('research/billed.json').exists() else {}
U=prices.prices(sorted({j['model'] for j in J}))
KNOWN={'fal-ai/nano-banana-pro/edit':.15,'openai/gpt-image-2.6/flare/edit':1,'google/nano-banana-3/edit':1,'fal-ai/nano-banana-2/edit':.08,'kling/v4/image-to-image':.063,'fal-ai/kling-video/v3/standard/image-to-video':.14,'minimax/h3-max-turbo/image-to-video':.025,'fal-ai/kling-video/ai-avatar/v2/standard':.0562,'heygen/avatar-6/turbo/image-to-video':.05,'meta/muse-image-2/edit':.01,'bytedance/omnihuman/v2':.105,'fal-ai/elevenlabs/tts/eleven-v3':.1,'fal-ai/elevenlabs/sound-effects/v2':.002}
def f(j):
    k=Path(j['file']).stem+'|'+j['note'][:12]
    if C.get(j['request_id'],{}).get('units') and C[j['request_id']]['unit_price'][0]: return
    r=urllib.request.Request('https://queue.fal.run/'+'/'.join(j['model'].split('/')[:2])+'/requests/'+j['request_id'],headers={'Authorization':'Key '+os.environ['FAL_KEY']})
    try: u=urllib.request.urlopen(r,timeout=60).headers.get('x-fal-billable-units')
    except Exception as e: u=None
    C[j['request_id']]={'name':Path(j['file']).stem,'model':j['model'],'units':u,'est':j['cost_usd_est'],'unit_price':U.get(j['model']) or (KNOWN.get(j['model']),'by hand')}
with cf.ThreadPoolExecutor(8) as ex: list(ex.map(f,J))
Path('research/billed.json').write_text(json.dumps(C,indent=1))
import collections; T=collections.defaultdict(list)
for c in C.values(): T[c['model']].append(c)
tb=0
for m,v in T.items():
    b=[float(c['units'])*c['unit_price'][0] if c['units'] and c['unit_price'][0] else c['est'] for c in v]; tb+=sum(b)
    print(f"{m:58s} n={len(v):2d} est {sum(c['est'] for c in v):6.3f} billed {sum(b):6.3f} each {b[0]:.4f} units {v[0]['units']} x {v[0]['unit_price']}")
print('jobs',len(C),'est',round(sum(c['est'] for c in C.values()),2),'billed',round(tb,2),'ledger',round(spent(),2))
