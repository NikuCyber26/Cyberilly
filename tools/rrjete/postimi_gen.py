import json, sys, os
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stili.css'), encoding='utf-8').read()
CSS += """
.etk.biz{color:#3d9bff;border-color:rgba(61,155,255,.6)}
.etk.lajm{color:#ff5a70;border-color:rgba(255,90,112,.6)}
.lista{list-style:none;margin-top:8px}
.lista li{display:flex;gap:22px;align-items:flex-start;font-size:35px;line-height:1.35;font-weight:600;margin-bottom:28px}
.p{bottom:330px;display:flex;flex-direction:column;justify-content:center}
.p .tx{margin-bottom:18px}
.lista li .n{width:58px;height:58px;font-size:30px}
.lista li .n{flex:none;width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,#00e85e,#0076e9);color:#06122b;font-family:'Chakra Petch';font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center;margin-top:-4px}
.lista li .n.x{background:rgba(255,77,125,.15);color:#ff6b8a;border:2px solid rgba(255,77,125,.6)}
.term{background:#020812;border:2px solid #1f3a66;border-radius:18px;padding:22px 26px;font-family:'JetBrains Mono';font-size:27px;color:#00e85e;line-height:1.5;margin-bottom:30px}
.term .z{color:#7f93b3}
"""
def faqe(d):
    viti = f'<div class="viti">{d["viti"]}</div>' if d.get('viti') else ''
    lista = ''
    if d.get('lista'):
        sh = d.get('shenja', 'num')
        items = ''.join(f'<li><span class="n{" x" if sh=="x" else ""}">{"!" if sh=="x" else ("✓" if sh=="ok" else i+1)}</span><span>{t}</span></li>' for i, t in enumerate(d['lista']))
        lista = f'<ul class="lista">{items}</ul>'
    top = 190 if d.get('viti') else 170
    return f"""<!DOCTYPE html><html lang="sq"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Chakra+Petch:wght@600;700&family=Montserrat:wght@500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="sf"></div><div class="rr"></div>
<div class="koka"><img src="ilustrimi-pa-sfond.png"><div class="em">CYBERILLY</div><div class="etk {d.get('lloji','')}">{d['etk']}</div></div>
<div class="p" style="top:{top}px">{viti}<div class="data">{d['mono']}</div><h1 style="font-size:{d.get('fs',76)}px">{d['h1']}</h1>{d.get('mock','')}<div class="tx">{d.get('tx','')}</div>{lista}</div>
<div class="mesimi"><small>{d.get('mt','MËSIMI PËR SOT')}</small>{d['mesimi']}</div>
<div class="fund"><span>@cyberilly.al</span><span>{d['burim']}</span></div></body></html>"""
P = json.load(open(sys.argv[1], encoding='utf-8'))
DALJA = sys.argv[2]
os.makedirs(DALJA, exist_ok=True)
import shutil
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ilustrimi-pa-sfond.png'), DALJA)
for k, d in P.items():
    open(os.path.join(DALJA, f'{k}.html'), 'w', encoding='utf-8').write(faqe(d))
print(' '.join(P))
