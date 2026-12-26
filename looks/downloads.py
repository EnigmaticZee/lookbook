"""The download buttons every look gets on the web pages."""
from pathlib import Path
P = Path(__file__).resolve().parent / 'packs'; SITE = 'https://enigmaticzee.github.io/lookbook/packs/'
CSS = '''
.dl{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.dl a,.dl button{font:inherit;font-size:15px;font-weight:600;border-radius:8px;padding:9px 14px;cursor:pointer;text-decoration:none;border:1px solid var(--ink)}
.dl a{background:var(--ink);color:#15171a}.dl a small{display:inline;color:#15171a;opacity:.7;margin-left:6px}.dl button{background:none;color:var(--ink)}.dl a:hover,.dl button:hover{border-color:var(--gold)}
'''
JS = '''
document.querySelectorAll('[data-copy]').forEach(b=>{const w=b.textContent;b.onclick=async()=>{const t=b.dataset.copy;let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}b.textContent=ok?'Copied':'Copy did not work';setTimeout(()=>b.textContent=w,1800)}});
'''
def buttons(key, title, up=''):
    mb = (P / f'{key}.zip').stat().st_size / 1e6; ask = f'Download {SITE}{key}.zip and unzip it. Read START HERE.md inside, then help me make my own scene in the {title} look with its exact settings. Show me each price before you spend anything.'
    return f'<div class="dl"><a href="{up}packs/{key}.zip" download>Download<small>{mb:.0f} MB</small></a><button type="button" data-copy="{ask}">Copy for my agent</button></div>'
HOW = '<p>Each download holds everything behind that look: the exact words and settings, every real request, the pictures we started from, finished samples, and two small tools. Give it to your AI agent, or press <b>Copy for my agent</b> and paste. The agent reads <b>START HERE.md</b>, asks about your scene, and shows you each price first. You need your own fal.ai account.</p>'
