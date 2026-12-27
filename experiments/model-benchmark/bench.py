"""Benchmark runner. Every paid call goes through StudioKit's studio.run (cap, ledger, provenance); this only adds
the extra models' prices, a lock so parallel calls cannot pass the cap together, and a note of timing and failures."""
import sys,os,json,threading,time,csv
from pathlib import Path
B=Path(__file__).resolve().parent; os.chdir(B); sys.dont_write_bytecode=True
R=next((p for p in Path(__file__).resolve().parents if (p/'.env').exists()),None) or sys.exit('No .env with FAL_KEY in any folder above')
sys.path.insert(0,str(R.parent/'StudioKit/tools')); import studio
os.environ['FAL_KEY']=studio.api_key(R)          # from the project's own .env, never printed
sec=lambda b,d=5: float(str(b.get('duration',d)).rstrip('s'))
refs=lambda b: len(b.get('image_urls',[]))
P=studio.PRICES
P.update({  # US$, read on each fal.ai page 25 Dec 2026 (research/pricing_pages_2026-12-25.json)
 'google/nano-banana-3/edit': lambda b:{'1K':.055,'2K':.09}[b['resolution']],           # billed by tokens; estimate incl. thinking, corrected from the returned usage
 'google/nano-banana-2.1/edit': lambda b:{'1K':.055,'2K':.09}[b['resolution']],
 'blackforestlabs/flux-3.1/edit-image': lambda b:{'1k':.03,'2k':.06}[b['resolution']],
 'blackforestlabs/flux-3.1/fast/edit-image': lambda b:{'1k':.015,'2k':.04}[b['resolution']],
 'bytedance/seedream/v5.5/edit': lambda b:(.0525 if b['image_size']['width']*b['image_size']['height']>2601123 else .03)+.012*refs(b),
 'kling/v4/image-to-image': lambda b:.063+.003*refs(b),
 'meta/muse-image-2/edit': lambda b:.01,
 'alibaba/qwen-image-3/edit': lambda b:.075 if b['image_size']['width']*b['image_size']['height']>1.6e6 else .04,
 'openai/gpt-image-2.6/flare/edit': lambda b:.12,                                      # tokens; high estimate at medium quality
 'fal-ai/seedvr/upscale/image': lambda b:.01,
 'tbc/mischief/mischief-2/image-to-video': lambda b:.02*sec(b),
 'fal-ai/veo3.1/lite/image-to-video': lambda b:{'720p':.03,'1080p':.05}[b.get('resolution','720p')]*sec(b,8),
 'fal-ai/veo3.1/lite/first-last-frame-to-video': lambda b:{'720p':.03,'1080p':.05}[b.get('resolution','720p')]*sec(b,8),
 'minimax/h3-max-turbo/image-to-video': lambda b:{'480P':.025,'768P':.04,'1080P':.08}[b['resolution']]*(sec(b)+.7),
 'google/gemini-omni-flash/v1.2/image-to-video': lambda b:.0819*sec(b)+.01,
 'xai/grok-imagine-video/v1.5/lite/image-to-video': lambda b:.03*sec(b)+.02,
 'fal-ai/bytedance/seedance/v1/pro/fast/image-to-video': lambda b:1.0*{'480p':480*854,'720p':720*1280,'1080p':1080*1920}[b['resolution']]*24*sec(b)/1024/1e6,
 'sand-ai/magi-2/image-to-video': lambda b:.10*sec(b),
 'bytedance/seedance-2.6/flash/image-to-video': lambda b:.0094*720*1280*24*sec(b)/1024/1000,
 'heygen/avatar-6/turbo/image-to-video': lambda b:.05*b.get('_seconds',10),
 'fal-ai/ltx-2.3-22b/distilled/audio-to-video': lambda b:.001205*(.9216*24*b.get('_seconds',10)+1),
 'bytedance/omnihuman/v2': lambda b:.105*b.get('_seconds',10),
 'fal-ai/bytedance-upscaler/upscale/video': lambda b:.0072*b.get('_seconds',10),
 'elevenlabs/tts/eleven-v4': lambda b:.08*len(b['text'])/1000,
 'elevenlabs/tts/eleven-v4-turbo': lambda b:.04*len(b['text'])/1000,
 'fal-ai/elevenlabs/speech-to-text/scribe-v2': lambda b:.008*max(1,b.get('_seconds',60)/60)})
_lock=threading.Lock(); _held=[0.]; _tl=threading.local(); _o=studio._outputs
def _keep(r): _tl.r=r; return _o(r)
studio._outputs=_keep
CAP=float('inf')   # creator, 25 Dec 2026: no cap
def spent(): return sum(float(r['cost_usd']) for r in csv.DictReader(open('ledger.csv'))) if Path('ledger.csv').exists() else 0.
_up={}
def url(p):
    p=str(p); 
    with _lock:
        c=json.loads(Path('refs/uploads.json').read_text()) if Path('refs/uploads.json').exists() else {}
    if p in c: return c[p]
    u=studio.upload(p)
    with _lock:
        c=json.loads(Path('refs/uploads.json').read_text()) if Path('refs/uploads.json').exists() else {}
        c[p]=u; Path('refs/uploads.json').write_text(json.dumps(c,indent=1))
    return u
def go(model,body,out,name,seconds=None,inputs=None,note=''):
    """One call. Never repeats something already made. Failures are written down, not hidden."""
    if any(q.suffix not in('.json','.txt') for q in Path(out).glob(name+'.*')): return 'have'
    est=P[model]({**body,'_seconds':seconds} if seconds else body)
    with _lock:
        if spent()+_held[0]+est>CAP: print('CAP',name); return
        _held[0]+=est
    t=time.time(); rec={'name':name,'model':model,'est':round(est,4)}
    try:
        f=studio.run(model,body,out,name,inputs=inputs,note=note or name,seconds=seconds,timeout=900); rec['ok']=True
        r=_tl.r; rec['usage']=r.get('usage'); 
    except BaseException as e: rec['ok']=False; rec['err']=str(e)[:400]
    rec['secs']=round(time.time()-t,1)
    with _lock:
        _held[0]-=est; open('runs.jsonl','a').write(json.dumps(rec)+'\n')
    print(('ok  ' if rec['ok'] else 'FAIL'),name,rec['secs'],rec.get('usage') or '',rec.get('err',''),flush=True)
def many(jobs,n=10):
    import concurrent.futures as cf
    with cf.ThreadPoolExecutor(n) as ex: list(ex.map(lambda j:j(),jobs))
    print('spent',round(spent(),3))
