// Fotot e mjeteve me kod të hapur (1200×630), në stilin e Cyberilly.
// Përdorimi: node tools/mjet_foto.js <dosja me burimet>   (p.sh. pamjet e ekranit / logot e shkarkuara nga Wikimedia)
// Del: assets/img/mjetet/<id>.jpg
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const REPO = path.resolve(__dirname, '..');
const BURIMI = process.argv[2] || '.';
const VETEM = process.argv[3] ? process.argv[3].split(',') : null;

// lloji: 'ekran' (pamje kompjuteri), 'telefon' (pamje telefoni), 'logo', 'ilustrim', 'github' (karta me yjet)
// Argumenti i dytë (opsional): id-të që do krijohen, të ndara me presje, p.sh. localsend,syncthing
const MJETET = [
  { id: 'bitwarden', emri: 'Bitwarden', lloji: 'ekran', skedari: 'bitwarden.webp' },
  { id: 'keepassxc', emri: 'KeePassXC', lloji: 'ekran', skedari: 'keepassxc.webp' },
  { id: 'signal', emri: 'Signal', lloji: 'logo', skedari: 'signal.png', nen: 'mesazhe dhe thirrje të enkriptuara' },
  { id: 'firefox', emri: 'Firefox', lloji: 'ekran', skedari: 'firefox.webp' },
  { id: 'ublock', emri: 'uBlock Origin', lloji: 'logo', skedari: 'ublock.png', nen: 'bllokues reklamash' },
  { id: 'veracrypt', emri: 'VeraCrypt', lloji: 'ilustrim', nen: 'enkriptim diskesh dhe USB', html: `
    <svg viewBox="0 0 420 300" style="width:440px"><rect x="20" y="90" width="300" height="130" rx="22" fill="#0d1a36" stroke="#eafff3" stroke-width="6"/><rect x="320" y="120" width="80" height="70" rx="8" fill="#a9bfdc"/><rect x="340" y="138" width="16" height="12" fill="#0d1a36"/><rect x="364" y="138" width="16" height="12" fill="#0d1a36"/><rect x="60" y="125" width="110" height="60" rx="8" fill="#1d4f9e"/><text x="115" y="165" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="26" fill="#eafff3">USB</text>
    <g transform="translate(200,60)"><path d="M30 60 V40 a40 40 0 0 1 80 0 V60" fill="none" stroke="#3dff8c" stroke-width="14"/><rect x="10" y="60" width="120" height="100" rx="16" fill="#3dff8c"/><circle cx="70" cy="100" r="14" fill="#0d1a36"/><rect x="64" y="104" width="12" height="30" rx="4" fill="#0d1a36"/></g></svg>` },
  { id: 'aegis', emri: 'Aegis Authenticator', lloji: 'telefon', skedari: 'aegis.png', nen: 'kodet 2FA në Android' },
  { id: 'ente-auth', emri: 'Ente Auth', lloji: 'ilustrim', nen: 'kodet 2FA në iPhone dhe Android', html: `
    <div style="width:300px;height:560px;border-radius:44px;background:#0d1a36;border:8px solid #eafff3;padding:60px 26px;display:flex;flex-direction:column;gap:18px;box-shadow:0 30px 60px rgba(0,0,0,.35)">
      ${[['Email','482 913'],['Banka','107 655'],['Rrjeti social','930 214']].map(([n,k],i)=>`<div style="background:#16305e;border-radius:16px;padding:16px 18px"><div style="font-family:Montserrat;font-size:18px;color:#a9bfdc">${n}</div><div style="font-family:'JetBrains Mono';font-weight:700;font-size:38px;color:${i==0?'#3dff8c':'#eafff3'};letter-spacing:2px">${k}</div></div>`).join('')}
      <div style="height:8px;border-radius:4px;background:#2b4677"><div style="width:62%;height:100%;border-radius:4px;background:#3dff8c"></div></div>
    </div>` },
  { id: 'tor', emri: 'Tor Browser', lloji: 'logo', skedari: 'tor.png', nen: 'shfletim anonim' },
  { id: 'thunderbird', emri: 'Thunderbird', lloji: 'ekran', skedari: 'thunderbird.png' },
  // Mjetet nga GitHub: karta me yjet (pa burim të jashtëm)
  { id: 'localsend', emri: 'LocalSend', lloji: 'github', nen: 'dërgim skedarësh pa internet', depo: 'localsend/localsend', yje: '104.1k' },
  { id: 'syncthing', emri: 'Syncthing', lloji: 'github', nen: 'sinkronizim dosjesh pa cloud', depo: 'syncthing/syncthing', yje: '91.7k' },
  { id: 'pihole', emri: 'Pi-hole', lloji: 'github', nen: 'bllokues reklamash për gjithë rrjetin', depo: 'pi-hole/pi-hole', yje: '62.8k' },
  { id: 'adguard-home', emri: 'AdGuard Home', lloji: 'github', nen: 'bllokues reklamash për gjithë rrjetin', depo: 'AdguardTeam/AdGuardHome', yje: '39.3k' },
  { id: 'netbird', emri: 'NetBird', lloji: 'github', nen: 'lidhje e sigurt (VPN) për bizneset', depo: 'netbirdio/netbird', yje: '31.8k' },
  { id: 'cryptomator', emri: 'Cryptomator', lloji: 'github', nen: 'enkriptim për cloud-in', depo: 'cryptomator/cryptomator', yje: '16.7k' },
  { id: 'simplewall', emri: 'simplewall', lloji: 'github', nen: 'mur zjarri për Windows', depo: 'henrypp/simplewall', yje: '9.5k' },
  { id: 'rethink', emri: 'Rethink DNS', lloji: 'github', nen: 'mur zjarri për Android', depo: 'celzero/rethink-app', yje: '6.1k' },
];

const dataUrl = f => { const b = fs.readFileSync(path.join(BURIMI, f)); const ext = path.extname(f).slice(1).replace('jpg', 'jpeg'); return `data:image/${ext};base64,${b.toString('base64')}`; };
const CSS = `*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;position:relative;font-family:'Chakra Petch';color:#fff;background:linear-gradient(135deg,#1d4f9e 0%,#16407f 45%,#0f5b72 100%)}
.sfond{position:absolute;inset:0;background:radial-gradient(ellipse 60% 70% at 30% 50%,rgba(120,200,255,.30),transparent 70%),radial-gradient(ellipse 45% 55% at 95% 100%,rgba(0,232,94,.28),transparent 70%)}
.rrjeta{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);background-size:48px 48px}
.skena{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:60px;padding:40px 70px 60px}
.ekran{max-width:1060px;max-height:520px;border-radius:14px;box-shadow:0 30px 70px rgba(0,0,0,.4);border:4px solid rgba(255,255,255,.85)}
.tel{height:540px;border-radius:36px;border:8px solid #eafff3;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.logo{width:300px;height:300px;border-radius:48px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 30px 60px rgba(0,0,0,.3)}
.logo img{max-width:220px;max-height:220px}
.anash{max-width:520px}.anash h1{font-size:64px;line-height:1.05}.anash p{font-family:'JetBrains Mono';font-size:24px;color:#e3eeff;margin-top:14px}
.gh{width:420px;height:420px;border-radius:40px;background:#0d1a36;border:6px solid #eafff3;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 30px 60px rgba(0,0,0,.35)}.gh-ylli{font-size:120px;line-height:1;color:#ffd23f;text-shadow:0 0 40px rgba(255,210,63,.5)}.gh-nr{font-size:96px;font-weight:700;line-height:1.05;margin-top:6px}.gh-yje{font-family:'Montserrat';font-size:24px;color:#cfe0ff}.gh-depo{font-family:'JetBrains Mono';font-size:17px;color:#3dff8c;margin-top:22px;max-width:380px;text-align:center;word-break:break-all}
.marka{position:absolute;right:40px;bottom:26px;font-weight:700;font-size:18px;letter-spacing:4px;color:#eafff3}`;

(async () => {
  const dosja = path.join(REPO, 'assets/img/mjetet'); fs.mkdirSync(dosja, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const m of MJETET) {
    if (VETEM && !VETEM.includes(m.id)) continue;
    let s;
    const anash = `<div class="anash"><h1>${m.emri}</h1>${m.nen ? `<p>${m.nen}</p>` : ''}</div>`;
    if (m.lloji === 'ekran') s = `<img class="ekran" src="${dataUrl(m.skedari)}">`;
    else if (m.lloji === 'telefon') s = `<img class="tel" src="${dataUrl(m.skedari)}">${anash}`;
    else if (m.lloji === 'github') s = `<div class="gh"><div class="gh-ylli">★</div><div class="gh-nr">${m.yje}</div><div class="gh-yje">yje në GitHub</div><div class="gh-depo">github.com/${m.depo}</div></div>${anash}`;
    else if (m.lloji === 'logo') s = `<div class="logo"><img src="${dataUrl(m.skedari)}"></div>${anash}`;
    else s = `${m.html}${anash}`;
    await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=JetBrains+Mono:wght@500;700&family=Montserrat:wght@500;600&display=swap" rel="stylesheet"><style>${CSS}</style></head><body><div class="sfond"></div><div class="rrjeta"></div><div class="skena">${s}</div><div class="marka">CYBERILLY · MJETE FALAS</div></body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(dosja, m.id + '.jpg'), type: 'jpeg', quality: 86 });
    console.log('gati', m.id);
  }
  await b.close();
})();
