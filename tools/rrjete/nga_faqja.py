"""Përgatit postimet për rrjetet sociale nga të dhënat e faqes.
python3 nga_faqja.py <dosja_dalese> lajm:<slug> kur:<viti> trend:<id> ...
Shkruan <dosja>/postimet.json (për postimi_gen.py) dhe <dosja>/<celes>.txt (përshkrimi për Instagram)."""
import sys, os, re, json, html
K = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(K)
sys.path.insert(0, T)
from fjalori import shpjego

def _lista(src, emri, fundi='\n]\n'):
    i = src.index(emri + ' = ['); j = src.index(fundi, i)
    return eval(src[i + len(emri) + 3:j + len(fundi) - 1], {'dict': dict})
LAJMET = {l['slug']: l for l in _lista(open(os.path.join(T, 'lajme_gen.py'), encoding='utf-8').read(), 'LAJMET')}
_fg = open(os.path.join(T, 'faqet_gen.py'), encoding='utf-8').read()
KUR = {k[0]: k for k in _lista(_fg, 'KUR')}
TRENDET = {t[0]: t for t in _lista(_fg, 'TRENDET')}
SHTESA = json.load(open(os.path.join(K, 'trendet_mesimi.json'), encoding='utf-8'))

def pa_etiketa(s): return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()
def fjalite(s): return [f.strip() for f in re.split(r'(?<=[.!?»])\s+(?=[A-ZÇËÀ-Ý«0-9])', s) if f.strip()]
def shkurto(fj, max_fjale):
    dal, n = [], 0
    for f in fj:
        w = len(pa_etiketa(f).split())
        if dal and n + w > max_fjale: break
        dal.append(f); n += w
    return ' '.join(dal)

def pershkrim(tekst):
    """Shton shpjegimet e fjalorit dhe i kthen në kllapa të thjeshta, si në Instagram."""
    h = shpjego('<main>' + tekst + '</main>')[6:-7]
    h = re.sub(r'\s*·\s*<a [^>]*>faqja zyrtare</a>', '', h)
    h = re.sub(r'\(<em>(.*?)</em>\)', r'(\1)', h, flags=re.S)
    h = re.sub(r'<br\s*/?>', '\n', h)
    t = pa_etiketa(h)
    if 'mashtruesit online' not in t:
        t = re.sub(r'\b([Hh]acker-at)\b(?! \()', r'\1 (mashtruesit online)', t, count=1)
    return t

ETIKETAT = {'#sigurikibernetike', '#cyberilly', '#shqiperi', '#kosova', '#sigurionline'}
def hashtag(shtese): return ' '.join(['#sigurikibernetike', '#cyberilly'] + shtese + ['#sigurionline', '#shqiperi', '#kosova', '#cybersecurity'])

def lajm(slug):
    l = LAJMET[slug]
    tx = pa_etiketa(l['shkurt'][0])
    kujdes = re.search(r'BËNI KUJDES:</strong>\s*(.*?)</p>', l['trupi'], re.S)
    mesimi = pa_etiketa(kujdes.group(1)) if kujdes else pa_etiketa(l['shkurt'][-1])
    mesimi = fjalite(mesimi)[0]; mesimi = mesimi[0].upper() + mesimi[1:]
    v = [pa_etiketa(x) for x in l['veprimi']][:3]
    biz = l['etiketa'] == 'BIZNES' or 'biznes' in l['shtegu'].lower()
    img = dict(etk='PËR BIZNESET' if biz else 'LAJM', lloji='biz' if biz else 'lajm', mono=f"// {l['data_burimit']} · {l['burimi']['emri']}",
               h1=l['titulli_kartes'], tx=tx, lista=v, shenja='ok', mt='⚠️ BËNI KUJDES', mesimi=mesimi, burim='Burimi: ' + l['burimi']['emri'], fs=64)
    kj = pa_etiketa(kujdes.group(1)).lower() if kujdes else ''
    pjeset = []
    for sh in l['shkurt']:
        fj = [f for f in fjalite(pa_etiketa(sh)) if f.lower().rstrip('.:') not in kj]
        if fj: pjeset.append(' '.join(fj))
    kap = '\n\n'.join(pjeset)
    kap += '\n\nÇfarë të bëni:\n' + '\n'.join('✅ ' + x for x in [pa_etiketa(y) for y in l['veprimi']])
    if kujdes: kap += '\n\n⚠️ BËNI KUJDES: ' + pa_etiketa(kujdes.group(1))
    fund = f"\n\nLajmi i plotë: lidhja në bio 🔗\nBurimi: {l['burimi']['emri']}, {l['data_burimit']}"
    tema = {'DOBËSI': '#perditesime', 'MASHTRIM': '#mashtrimonline', 'BIZNES': '#biznes', 'RRJEDHJE': '#privatesia'}.get(l['etiketa'], '#mashtrimonline')
    return img, pershkrim(kap) + fund + '\n\n' + hashtag(['#lajme', '#biznes' if biz else tema])

def kur(viti):
    v, tit, tekst, burimi, url = KUR[viti][:5]
    m = re.search(r'(Mësimi[^:]*:\s*)(.*)$', tekst, re.S)
    trupi = tekst[:m.start()].strip() if m else tekst
    fj = fjalite(trupi)
    mesimi = m.group(2).strip() if m else fj[-1]
    pjesa = shkurto(fj if m else fj[:-1], 42)
    img = dict(etk='KURIOZITET', viti=v, mono=f'// {v} · {burimi.replace("Wikipedia: ", "Wikipedia, ")}', h1=tit, tx=pjesa,
               mt='MËSIMI PËR SOT' if m else 'E DINIT?', mesimi=pa_etiketa(mesimi)[0].upper() + pa_etiketa(mesimi)[1:], burim='Burimi: ' + burimi.split(':')[0], fs=64)
    return img, f'🕰️ {v}: {pa_etiketa(tit)}\n\n' + pershkrim(tekst) + f'\n\nMë shumë kuriozitete: lidhja në bio 🔗\nBurimi: {burimi}' + '\n\n' + hashtag(['#kuriozitete', '#histori'])

def trend(id_):
    t = TRENDET[id_]; s = SHTESA[id_]
    img = dict(etk='TREND', lloji='biz', viti=s.get('shifra', ''), mono=f'// {t[1]} · {t[4]}', h1=s.get('h1', t[2]), tx=shkurto(fjalite(pa_etiketa(t[3])), 40),
               mt='ÇFARË DO TË THOTË PËR JU', mesimi=s['mesimi'], burim='Burimi: ' + t[4], fs=64)
    kap = f"{t[3]}\n\n👉 {s['mesimi']}"
    return img, f"📈 {pa_etiketa(t[2])}\n\n" + pershkrim(kap) + f"\n\nTë gjitha trendet: lidhja në bio 🔗\nBurimi: {t[4]}, {t[1]}" + '\n\n' + hashtag(['#trende', '#statistika'])

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); P = {}
    for a in sys.argv[2:]:
        lloji, k = a.split(':', 1)
        img, kap = {'lajm': lajm, 'kur': kur, 'trend': trend}[lloji](k)
        celes = f'{lloji}-{k}'; P[celes] = img
        open(os.path.join(d, celes + '.txt'), 'w', encoding='utf-8').write(kap)
    json.dump(P, open(os.path.join(d, 'postimet.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(' '.join(P))
