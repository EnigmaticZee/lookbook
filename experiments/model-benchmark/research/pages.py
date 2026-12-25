"""Free: save the Pricing section of each fal.ai model page (llms.txt), with the date read."""
import json,re,subprocess,concurrent.futures as cf,datetime
from pathlib import Path
H=Path(__file__).parent; d=json.load(open(H/'fal_models_2026-12-25.json'))
skip=re.compile('lora|trainer|/effects|reference-to-video|pikaswap|try-on|tryon|face-|makeup|hair|background|segment|depth|vector|image-apps|canny|nsfw|vton|headshot|product|svg|layer')
ids=[k for k,v in d.items() if not skip.search(k) and ((v['cat'] in('image-to-video','audio-to-video') and v['date']>='2025-06') or (v['cat'] in('text-to-speech','speech-to-text')) or (v['cat']=='image-to-image' and v['date']>='2025-08' and re.search('edit|image-to-image|upscal|precision|esrgan|kling-image|seedvr|increase|upsample|sr/',k)) or re.search('upscal|esrgan|lipsync|lip-sync|sound-effect|interpolate',k))]
def f(k):
    t=subprocess.run(['curl','-s','-m','40','--retry','2',f'https://fal.ai/models/{k}/llms.txt'],capture_output=True,text=True).stdout
    m=re.search(r'## Pricing\n(.*?)(?=\n## )',t,re.S); p=re.sub(r'For more details, see.*','',m[1]).strip() if m else ''
    s=re.search(r'# .*?\n+(.*?)\n',t); return k,{'pricing':re.sub(r'\s+',' ',p),'page':f'https://fal.ai/models/{k}','read':'2026-12-25','end_frame':bool(re.search('end_image_url|last_frame|tail_image',t)),'len':len(t)}
with cf.ThreadPoolExecutor(12) as ex: r=dict(ex.map(f,ids))
(H/'pricing_pages_2026-12-25.json').write_text(json.dumps(r,indent=1)); print(len(r),sum(not v['pricing'] for v in r.values()))
