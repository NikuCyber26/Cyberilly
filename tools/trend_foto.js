// Krijon foton 1200×630 të një trendi, në stilin e Cyberilly.
// Përdorimi: node tools/trend_foto.js <id> "<shifra e madhe>" "<titulli i shkurtër>" "<burimi>"
// Del: assets/img/trendet/<id>.jpg
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const [id, shifra, titulli, burimi] = process.argv.slice(2);
if (!id || !shifra || !titulli || !burimi) { console.error('Mungojnë argumentet'); process.exit(1); }
const REPO = path.resolve(__dirname, '..');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(REPO, 'assets/img/logo-cyberilly.png')).toString('base64');
const faqja = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Chakra+Petch:wght@600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;background:#050b1c;color:#eef4ff;position:relative;font-family:'Chakra Petch'}
.sfond{position:absolute;inset:0;background:radial-gradient(ellipse 70% 60% at 78% 45%,rgba(0,118,233,.28),transparent 70%),radial-gradient(ellipse 50% 50% at 10% 100%,rgba(0,232,94,.14),transparent 70%)}
.rrjeta{position:absolute;inset:0;background-image:linear-gradient(rgba(0,232,94,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(0,118,233,.07) 1px,transparent 1px);background-size:48px 48px;mask-image:radial-gradient(ellipse at 60% 50%,#000 30%,transparent 85%)}
.koka{position:absolute;top:44px;left:60px;right:60px;display:flex;align-items:center;gap:16px}
.koka img{width:58px}
.koka b{font-weight:700;font-size:28px;letter-spacing:5px;background:linear-gradient(90deg,#00e85e,#00a5af 55%,#0076e9);-webkit-background-clip:text;color:transparent}
.koka i{margin-left:auto;font-style:normal;font-family:'JetBrains Mono';font-weight:700;font-size:20px;color:#04101f;background:linear-gradient(90deg,#00e85e,#0076e9);border-radius:8px;padding:7px 14px;letter-spacing:2px}
.shifra{position:absolute;left:60px;top:150px;font-family:Anton;font-size:150px;line-height:1;background:linear-gradient(90deg,#00e85e,#00a5af 50%,#0076e9);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 40px rgba(0,232,94,.25))}
h1{position:absolute;left:60px;right:60px;top:330px;font-size:54px;line-height:1.1;font-weight:700}
.burimi{position:absolute;left:60px;bottom:44px;font-family:'JetBrains Mono';font-size:20px;color:#7f97ba}
.burimi::before{content:'';display:inline-block;width:10px;height:10px;border-radius:50%;background:#00e85e;margin-right:12px;box-shadow:0 0 12px #00e85e}
</style></head><body><div class="sfond"></div><div class="rrjeta"></div>
<div class="koka"><img src="${logo}" alt=""><b>CYBERILLY</b><i>TRENDET</i></div>
<div class="shifra">${esc(shifra)}</div><h1>${esc(titulli)}</h1><div class="burimi">Burimi: ${esc(burimi)}</div>
</body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.setContent(faqja, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const dosja = path.join(REPO, 'assets/img/trendet'); fs.mkdirSync(dosja, { recursive: true });
  await p.screenshot({ path: path.join(dosja, id + '.jpg'), type: 'jpeg', quality: 86 });
  await b.close();
  console.log('gati', id);
})();
