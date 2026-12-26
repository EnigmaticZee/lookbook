"""The download buttons every look gets on the web pages."""
from pathlib import Path
P = Path(__file__).resolve().parent / 'packs'; SITE = 'https://enigmaticzee.github.io/lookbook/packs/'
ICON = lambda d: f'<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
COPY = ICON('<rect x="7" y="7" width="10" height="10" rx="2.2"/><path d="M4.6 13A1.6 1.6 0 0 1 3 11.400V4.600A1.600 1.600 0 0 1 4.600 3h6.800A1.600 1.600 0 0 1 13 4.600"/>'); DOWN = ICON('<path d="M10 3v9.500M6 9l4 4 4-4M3.500 16.500h13"/>')
CSS = '''
.card:has(.dl){display:flex;flex-direction:column}.card:has(.dl) h3{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px}.card:has(.dl) .tag{margin:0}.card:has(.dl) .price{margin-top:auto;padding-top:16px}
.dl{margin-top:18px}.card>.dl:nth-child(3){margin-top:auto;padding-top:18px}
.dl button,.dl a{display:flex;align-items:center;justify-content:center;gap:9px;width:100%;font:inherit;font-size:15px;line-height:1.2;border-radius:10px;white-space:nowrap;cursor:pointer;text-decoration:none;transition:background .15s,color .15s}.dl svg{flex:none}
.dl button{height:46px;border:0;background:var(--ink);color:#15171a;font-weight:650}.dl button span{color:inherit}.dl button:hover{background:#fff}.dl button:active{transform:translateY(1px)}.dl button.done{background:var(--gold)}
.dl a{height:42px;margin-top:4px;margin-bottom:-8px;color:var(--dim);font-weight:500}.dl a:hover{color:var(--ink);background:rgba(255,255,255,.06)}.dl a small{display:inline;font-size:14px;color:inherit;opacity:.75}
@media(min-width:821px) and (max-width:1240px){.g4.stack{grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}}
@media(prefers-reduced-motion:reduce){.dl button,.dl a{transition:none}}
'''
JS = '''
document.querySelectorAll('[data-copy]').forEach(b=>{const s=b.querySelector('span'),w=s.textContent;let h;b.onclick=async()=>{const t=b.dataset.copy;let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}s.textContent=ok?'Copied. Now paste it':'Copy did not work';b.classList.toggle('done',ok);clearTimeout(h);h=setTimeout(()=>{s.textContent=w;b.classList.remove('done')},2400)}});
'''
def buttons(key, title, up=''):
    mb = (P / f'{key}.zip').stat().st_size / 1e6; ask = f'Download {SITE}{key}.zip and unzip it. Read START HERE.md inside, then help me make my own scene in the {title} look with its exact settings. Show me each price before you spend anything.'
    return f'<div class="dl"><button type="button" data-copy="{ask}">{COPY}<span aria-live="polite">Copy for my agent</span></button><a href="{up}packs/{key}.zip" download aria-label="Download the {title} look, {mb:.0f} MB">{DOWN}Download <small>{mb:.0f} MB</small></a></div>'
HOW = '<p>Press <b>Copy for my agent</b> on the one you like and paste it to your AI agent. It downloads everything by itself, asks about your scene, and shows you each price before it spends anything. You need your own fal.ai account.</p><p class="dim">Prefer to do it by hand? <b>Download</b> gives you the same files: the exact words and settings, every real request, the pictures we started from, finished samples, and two small tools. Tell your agent to read START HERE.md.</p>'
