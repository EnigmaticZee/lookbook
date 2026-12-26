"""The download buttons every look gets on the web pages."""
from pathlib import Path
P = Path(__file__).resolve().parent / 'packs'; SITE = 'https://enigmaticzee.github.io/lookbook/packs/'
ICON = lambda d: f'<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
COPY = ICON('<rect x="7" y="7" width="10" height="10" rx="2.2"/><path d="M4.6 13A1.6 1.6 0 0 1 3 11.400V4.600A1.600 1.600 0 0 1 4.600 3h6.800A1.600 1.600 0 0 1 13 4.600"/>'); DOWN = ICON('<path d="M10 3v9.500M6 9l4 4 4-4M3.500 16.500h13"/>')
CSS = '''
:root{--lamp:#f0a03c}
.g:has(>.card>.dl){grid-auto-rows:1fr}.card:has(.dl){position:relative;display:flex;flex-direction:column}.card:has(.dl) .tag{position:absolute;top:-12px;left:17px;margin:0;background:var(--lamp)}.card.use:has(.dl){border-color:var(--lamp)}
.card:has(.dl) .price{margin-top:auto;padding-top:16px}.card>.dl:nth-child(3){margin-top:auto}
.dl{display:flex;gap:8px;padding-top:18px;container-type:inline-size}
.dl button,.dl a,button.play{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:42px;padding:0 6px;font:inherit;font-size:14.5px;line-height:1;font-weight:600;border-radius:8px;white-space:nowrap;cursor:pointer;text-decoration:none;transition:background .18s,color .18s,border-color .18s}.dl>*{flex:1 1 auto}.dl svg{flex:none}.dl span{color:inherit}
.dl button,button.play{background:rgba(240,160,60,.13);border:1px solid rgba(240,160,60,.5);color:#ffc777}.dl button:hover,.dl button.done,button.play:hover,button.play.on{background:var(--lamp);border-color:var(--lamp);color:#1b1206}
.dl a{background:rgba(70,140,145,.16);border:1px solid rgba(110,170,172,.36);color:#b5d6d4}.dl a:hover{background:#8fc0bd;border-color:#8fc0bd;color:#0c1a1b}
@container (max-width:250px){.dl svg{display:none}}
button.play{padding:0 18px 0 15px}button.play:before{content:"";width:11px;height:13px;background:currentColor;clip-path:polygon(0 0,100% 50%,0 100%)}button.play.on:before{clip-path:none;height:11px}
.lb button.on{background:var(--lamp);border-color:var(--lamp);color:#1b1206}
@media(min-width:821px) and (max-width:1300px){.g4.stack{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:820px){.g:has(>.card>.dl){gap:22px}}
@media(prefers-reduced-motion:reduce){.dl button,.dl a,button.play{transition:none}}
'''
JS = '''
document.querySelectorAll('[data-copy]').forEach(b=>{const s=b.querySelector('span'),w=s.textContent;let h;b.onclick=async()=>{const t=b.dataset.copy;let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}s.textContent=ok?'Copied':'Try again';b.classList.toggle('done',ok);clearTimeout(h);h=setTimeout(()=>{s.textContent=w;b.classList.remove('done')},2400)}});
'''
def buttons(key, title, up=''):
    mb = (P / f'{key}.zip').stat().st_size / 1e6; ask = f'Download {SITE}{key}.zip and unzip it. Read START HERE.md inside, then help me make my own scene in the {title} look with its exact settings. Show me each price before you spend anything.'
    return f'<div class="dl"><button type="button" data-copy="{ask}" title="Copies a message to paste to your AI agent">{COPY}<span aria-live="polite">Copy prompt</span></button><a href="{up}packs/{key}.zip" download title="{mb:.0f} MB" aria-label="Download the {title} look, {mb:.0f} MB">{DOWN}Download</a></div>'
HOW = '<p>Press <b>Copy prompt</b> on the one you like and paste it to your AI agent. It downloads everything by itself, asks about your scene, and shows you each price before it spends anything. You need your own fal.ai account.</p><p class="dim">Prefer to do it by hand? <b>Download</b> gives you the same files in one zip, up to 28 MB: the exact words and settings, every real request, the pictures we started from, finished samples, and two small tools. Tell your agent to read START HERE.md.</p>'
