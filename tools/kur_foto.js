// Ilustrimet e kurioziteteve (1200×630), në stilin e Cyberilly.
// Përdorimi: node tools/kur_foto.js            → krijon të gjitha
//            node tools/kur_foto.js 1988       → vetëm një
// Del: assets/img/kuriozitete/kur-<viti>.jpg
// Për një kuriozitet të ri, shtoni një skenë te SKENAT (HTML i lirë brenda kornizës 1200×630),
// ose përdorni një foto falas nga Unsplash si te lajmet.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const REPO = path.resolve(__dirname, '..');

const SKENAT = {
  'lajme/papercut-perditesimet-dolen': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🖨️✅</p>
    <p class="twt" style="margin:8px 0"><b>26.0.8 · 25.0.15</b></p>
    <p class="twu" style="font-size:22px">7 dobësi të rregulluara, 2 kritike</p>
    <p class="tww">⚠️ përditësoni sot · kontrolloni për ndërhyrje</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">PaperCut</p><p class="tit">rregullimi doli</p><p class="nen">për bizneset</p></div>`,
  'lajme/citrix-endpoint-management-cloud': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📱💻☁️</p>
    <p class="twt" style="margin:8px 0"><b>Citrix Endpoint Management</b></p>
    <p class="twu" style="font-size:22px">fjalëkalime Wi-Fi, VPN dhe llogarish të ekspozuara</p>
    <p class="tww">⚠️ ndryshojini tani</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">Citrix</p><p class="tit">rrjedhje në cloud</p><p class="nen">për bizneset</p></div>`,
  '2024': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🐢🔍</p>
    <p class="twt" style="margin:8px 0"><b>SSH pak më i ngadaltë se zakonisht</b></p>
    <p class="twu" style="font-size:22px">dhe një derë e pasme e fshehur 2 vjet</p>
    <p class="tww">XZ Utils 5.6.0 dhe 5.6.1</p>
  </div>
  <div class="anash"><p class="viti">2024</p><p class="tit">XZ Utils</p><p class="nen">dera e pasme</p></div>`,
  'lajme/ccc-email-te-rreme': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📧⚠️</p>
    <p class="twt" style="margin:8px 0"><b>«Mos udhëtoni! Largohuni menjëherë!»</b></p>
    <p class="twu" style="font-size:22px">nga adresa e vërtetë · 5.144 adresa në 18 minuta</p>
    <p class="tww">✅ kontrolloni te faqja zyrtare</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:90px">Email</p><p class="tit">alarm i rremë</p><p class="nen">nga adresa e vërtetë</p></div>`,
  '1982': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">💾🎮</p>
    <p class="twt" style="margin:8px 0"><b>ELK CLONER: THE PROGRAM WITH A PERSONALITY</b></p>
    <p class="twu" style="font-size:22px">poezia që shfaqej çdo herë të 50-të</p>
    <p class="tww">Apple II · disketa me lojëra</p>
  </div>
  <div class="anash"><p class="viti">1982</p><p class="tit">Elk Cloner</p><p class="nen">shaka shkolle</p></div>`,
  'lajme/iphone-p7-faqe-video-false': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📱🎬</p>
    <p class="twt" style="margin:8px 0"><b>«Shiko serialin falas»</b></p>
    <p class="twu" style="font-size:22px">107 faqe false · iPhone të papërditësuar</p>
    <p class="tww">✅ iOS 27.3.1 ose 18.7.13</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:110px">P7</p><p class="tit">vjedh nga iPhone</p><p class="nen">përditësoni sot</p></div>`,
  '1994': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🏦☎️</p>
    <p class="twt" style="margin:8px 0"><b>$10.700.000</b></p>
    <p class="twu" style="font-size:22px">transferta përmes lidhjes telefonike</p>
    <p class="tww">pas kësaj: verifikim me pajisje fizike</p>
  </div>
  <div class="anash"><p class="viti">1994</p><p class="tit">Citibank</p><p class="nen">vjedhja nga larg</p></div>`,
  'lajme/mac-chrome-fals': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">💻⚠️</p>
    <p class="twt" style="margin:8px 0"><b>«Google Chrome needs a security update»</b></p>
    <p class="twu" style="font-size:22px">Fjalëkalimi i Mac-ut: ••••••••</p>
    <p class="tww">❌ Chrome nuk ju kërkon kurrë këtë</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:90px">Mac</p><p class="tit">përditësim i rremë</p><p class="nen">RPG Stealer</p></div>`,
  '1995': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📞🕵️</p>
    <p class="twt" style="margin:8px 0"><b>2,5 vjet në arrati</b></p>
    <p class="twu" style="font-size:22px">telefona të klonuar · dhjetëra rrjete</p>
    <p class="tww">15 shkurt 1995: arrestimi</p>
  </div>
  <div class="anash"><p class="viti">1995</p><p class="tit">Kevin Mitnick</p><p class="nen">hacker-i më i kërkuar</p></div>`,
  '1992': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">💾🎨</p>
    <p class="twt" style="margin:8px 0"><b>6 mars 1992</b></p>
    <p class="twu" style="font-size:22px">qindra të infektuar · frikë për miliona</p>
    <p class="tww">mbrojtja: kopje rezervë</p>
  </div>
  <div class="anash"><p class="viti">1992</p><p class="tit">Michelangelo</p><p class="nen">paniku i virusit</p></div>`,
  'lajme/zoho-te-dhena-klientesh': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🧾⚠️</p>
    <p class="twt" style="margin:8px 0"><b>«Ju lutem paguani në llogarinë tonë të re»</b></p>
    <p class="twu" style="font-size:22px">emra · email-e · fatura · kontrata</p>
    <p class="tww">✅ verifikoni me telefon para pagesës</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">Zoho</p><p class="tit">të dhëna klientësh</p><p class="nen">për bizneset</p></div>`,
  '1998': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🏛️🎤</p>
    <p class="twt" style="margin:8px 0"><b>«30 minuta»</b></p>
    <p class="twu" style="font-size:22px">7 hacker-a para Senatit amerikan</p>
    <p class="tww">19 maj 1998</p>
  </div>
  <div class="anash"><p class="viti">1998</p><p class="tit">L0pht</p><p class="nen">paralajmërimi i hershëm</p></div>`,
  'lajme/android-post-kuantik': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📱🔐</p>
    <p class="twt" style="margin:8px 0"><b>Android 12 e më i ri</b></p>
    <p class="twu" style="font-size:22px">lidhje të koduara për epokën kuantike</p>
    <p class="tww">✅ automatike, pa asnjë veprim nga ju</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:90px">Android</p><p class="tit">mbrojtje post-kuantike</p><p class="nen">Google</p></div>`,
  '2002': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📧🛡️</p>
    <p class="twt" style="margin:8px 0"><b>«Trustworthy Computing»</b></p>
    <p class="twu" style="font-size:22px">siguria · privatësia · besueshmëria</p>
    <p class="tww">15 janar 2002</p>
  </div>
  <div class="anash"><p class="viti">2002</p><p class="tit">Microsoft</p><p class="nen">siguria që në fillim</p></div>`,
  'lajme/zapier-kredenciale': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">⚙️🔑</p>
    <p class="twt" style="margin:8px 0"><b>Kode të shkruara brenda automatizimeve</b></p>
    <p class="twu" style="font-size:22px">30 mars – 27 korrik 2026</p>
    <p class="tww">✅ ndryshojini dhe ndizni verifikimin me dy hapa</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">Zapier</p><p class="tit">kode në rrezik</p><p class="nen">për bizneset</p></div>`,
  '1991': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">✉️🔒</p>
    <p class="twt" style="margin:8px 0"><b>PGP: «Pretty Good Privacy»</b></p>
    <p class="twu" style="font-size:22px">kodim falas për email-et e të gjithëve</p>
    <p class="tww">1993: hetim për «eksport municionesh»</p>
  </div>
  <div class="anash"><p class="viti">1991</p><p class="tit">PGP</p><p class="nen">kodimi si «armë»</p></div>`,
  'lajme/iphone-d0wnp0ur': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📱🕸️</p>
    <p class="twt" style="margin:8px 0"><b>iPhone me versionet 27.0 – 27.2.1</b></p>
    <p class="twu" style="font-size:22px">faqe të hakuara, pa klikuar asgjë</p>
    <p class="tww">✅ përditësoni në versionin më të ri</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:90px">iPhone</p><p class="tit">d0wnp0ur</p><p class="nen">përditësoni tani</p></div>`,
  '1990': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">👑📬</p>
    <p class="twt" style="margin:8px 0"><b>Prestel, 1984–1985</b></p>
    <p class="twu" style="font-size:22px">kutia e mesazheve e Princit Philip</p>
    <p class="tww">1990: hyrja pa leje bëhet krim</p>
  </div>
  <div class="anash"><p class="viti">1990</p><p class="tit">ligji i ri</p><p class="nen">hyrja pa leje = krim</p></div>`,
  'lajme/whatsapp-business-kode': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">💬🔑</p>
    <p class="twt" style="margin:8px 0"><b>23.926 kode WhatsApp Business</b></p>
    <p class="twu" style="font-size:22px">mesazhe në emër të bizneseve të vërteta</p>
    <p class="tww">❌ mos jepni PIN ose kode në chat</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:80px">WhatsApp</p><p class="tit">Business</p><p class="nen">verifikoni para se të veproni</p></div>`,
  '2023': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📂➡️</p>
    <p class="twt" style="margin:8px 0"><b>2.700 organizata</b></p>
    <p class="twu" style="font-size:22px">rreth 93,3 milionë njerëz</p>
    <p class="tww">dobësi e panjohur te MOVEit</p>
  </div>
  <div class="anash"><p class="viti">2023</p><p class="tit">MOVEit</p><p class="nen">vjedhje skedarësh në masë</p></div>`,
  'lajme/ivanti-itsm-cloud': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🛠️☁️</p>
    <p class="twt" style="margin:8px 0"><b>Ivanti ITSM · 13 ambiente jashtë funksionit</b></p>
    <p class="twu" style="font-size:22px">kredencialet e klientëve të vjedhura</p>
    <p class="tww">⚠️ ndryshoni kredencialet tani</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">Ivanti</p><p class="tit">sulm me AI</p><p class="nen">për bizneset</p></div>`,
  '2022': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📲</p>
    <p class="twt" style="margin:8px 0"><b>Miratoni hyrjen? (pa pushim)</b></p>
    <p class="twu" style="font-size:22px">derisa dikush, i lodhur, shtyp «Prano»</p>
    <p class="tww">⚠️ kërkesë që s'e keni bërë = refuzojeni</p>
  </div>
  <div class="anash"><p class="viti">2022</p><p class="tit">Uber</p><p class="nen">MFA fatigue</p></div>`,
  'lajme/iphone-airdrop-dobesi': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📱📄</p>
    <p class="twt" style="margin:8px 0"><b>AirDrop · pa asnjë prekje</b></p>
    <p class="twu" style="font-size:22px">edhe me «Contacts Only»</p>
    <p class="tww">✅ rregulluar në iOS 27.3.1 · përditësoni</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">AirDrop</p><p class="tit">dobësi te iPhone</p><p class="nen">CVE-2026-114015</p></div>`,
  '2009': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🌌</p>
    <p class="twt" style="margin:8px 0"><b>Google · Adobe · dhjetëra kompani</b></p>
    <p class="twu" style="font-size:22px">dobësi e panjohur te Internet Explorer</p>
    <p class="tww">«përdorni një shfletues tjetër»</p>
  </div>
  <div class="anash"><p class="viti">2009</p><p class="tit">Operation Aurora</p><p class="nen">u sulmua edhe Google</p></div>`,
  'lajme/lastpass-limolane': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🔑✉️</p>
    <p class="twt" style="margin:8px 0"><b>Two-step verification turned off</b></p>
    <p class="twad">my.lastpass.co.com</p>
    <p class="tww">⚠️ askush nuk jua kërkon fjalëkalimin kryesor</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">LimoLane</p><p class="tit">email-e false</p><p class="nen">fjalëkalimi kryesor + kodet</p></div>`,
  '2006': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🔍</p>
    <p class="twt" style="margin:8px 0"><b>Përdoruesi nr. 4417749</b></p>
    <p class="twu" style="font-size:22px">20 milionë kërkime · 650.000 përdorues</p>
    <p class="tww">«pa emra», por jo anonim</p>
  </div>
  <div class="anash"><p class="viti">2006</p><p class="tit">AOL</p><p class="nen">kërkimet tuaja ju tregojnë</p></div>`,
  'lajme/britani-vale-rrjedhjesh': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🇬🇧🛍️</p>
    <p class="twt" style="margin:8px 0"><b>22 marka · 10 ditë</b></p>
    <p class="twu" style="font-size:22px">Yotpo · Apexx · Runa: furnitorët e përbashkët</p>
    <p class="tww">⚠️ prisni email-e false pas rrjedhjeve</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">Britani</p><p class="tit">vala e rrjedhjeve</p><p class="nen">para Krishtlindjeve</p></div>`,
  '2018': `
  <div class="twc" style="text-align:center">
    <p style="font-size:100px;margin:0">🏨</p>
    <p class="twt" style="margin:8px 0"><b>Rezervimet e Starwood</b></p>
    <p class="twu" style="font-size:22px">«më pak se 383 milionë» mysafirë</p>
    <p class="tww">gjobë në Britani: 18 milionë paund</p>
  </div>
  <div class="anash"><p class="viti">2018</p><p class="tit">Marriott</p><p class="nen">rrjedhja e hoteleve</p></div>`,
  'lajme/govee-drita-krishtlindjesh': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🎄💡</p>
    <p class="twt" style="margin:8px 0"><b>«I See You»</b></p>
    <p class="twu" style="font-size:22px">dritat, ibriku, ujitja: nga larg</p>
    <p class="tww">✅ e rregulluar · përditësoni aplikacionin</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">14,7 mln</p><p class="tit">klientë Govee</p><p class="nen">dritat «smart» të festave</p></div>`,
  '2001': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">📧</p>
    <p class="twt" style="margin:8px 0">«Here you have…»</p>
    <p class="twad">AnnaKournikova.jpg<b style="color:#d6204d">.vbs</b></p>
    <p class="tww">⚠️ dy prapashtesa = kujdes</p>
  </div>
  <div class="anash"><p class="viti">2001</p><p class="tit">«Foto» e rreme</p><p class="nen">krimbi Anna Kournikova</p></div>`,
  'lajme/papercut-serverat-printimit': `
  <div class="twc" style="text-align:center">
    <p style="font-size:100px;margin:0">🖨️</p>
    <p class="twt" style="margin:8px 0"><b>PaperCut NG / MF</b></p>
    <p class="twu" style="font-size:22px">rregullimi: 29 dhjetor, ora 00:00 (Shqipëri)</p>
    <p class="tww">⚠️ hiqeni serverin nga interneti tani</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">PaperCut</p><p class="tit">sulme aktive</p><p class="nen">serverat e printimit</p></div>`,
  '2007': `
  <div class="twc" style="text-align:center">
    <p style="font-size:100px;margin:0">🇪🇪</p>
    <p class="twt" style="margin:8px 0"><b>Parlamenti · bankat · ministritë</b></p>
    <p class="twu" style="font-size:22px">faqet nuk hapeshin më</p>
    <p class="tww">sulm DDoS ndaj një vendi të tërë</p>
  </div>
  <div class="anash"><p class="viti">2007</p><p class="tit">Estonia</p><p class="nen">sulm ndaj një shteti</p></div>`,
  'lajme/ftesa-krishtlindjesh-screenconnect': `
  <div class="twc" style="text-align:center">
    <p style="font-size:90px;margin:0">🎄✉️</p>
    <p class="twt" style="margin:8px 0">Ju jeni të ftuar në<br><b>darkën e Krishtlindjeve!</b></p>
    <p class="twad">ScreenConnect.ClientSetup.exe</p>
    <p class="tww">⚠️ ftesë që kërkon instalim = mashtrim</p>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">Ftesa false</p><p class="tit">Krishtlindje</p><p class="nen">kontroll i kompjuterit nga larg</p></div>`,
  '2015': `
  <div class="twc" style="text-align:center">
    <p style="font-size:110px;margin:0">🚙</p>
    <p class="twt" style="margin:10px 0"><b>Frenat · timoni · gazi</b></p>
    <p class="twu" style="font-size:22px">të kontrolluara nga larg, përmes internetit</p>
    <p class="tww">Uconnect · 1,4 milionë makina</p>
  </div>
  <div class="anash"><p class="viti">2015</p><p class="tit">Jeep Cherokee</p><p class="nen">makina është kompjuter</p></div>`,
  'lajme/kfc-japan-rrjedhje': `
  <div class="ios">
    <div class="tel3"><p class="ih">SMS · i panjohur</p><p class="iu">«KFC: verifikoni llogarinë»</p><div class="ikon">📱</div><p class="iv">Dërgoni kodin PIN</p><p class="id">kompanitë nuk e kërkojnë kurrë</p><div class="ib" style="background:#d4183d">Mos u përgjigjni</div></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">17,45 mln</p><p class="tit">KFC Japan</p><p class="nen">anëtarë nën hetim</p></div>`,
  '2021': `
  <div class="twc" style="text-align:center">
    <p style="font-size:110px;margin:0">⛽</p>
    <p class="twt" style="margin:10px 0"><b>Nuk ka karburant</b></p>
    <p class="twu" style="font-size:22px">VPN e vjetër · pa verifikim me dy hapa</p>
    <p class="tww">75 bitcoin ≈ 4,4 milionë $</p>
  </div>
  <div class="anash"><p class="viti">2021</p><p class="tit">Colonial Pipeline</p><p class="nen">një fjalëkalim i vjetër</p></div>`,
  'lajme/darksword-faqe-lajmesh': `
  <div class="ios">
    <div class="tel3"><p class="ih">Safari · faqe lajmesh</p><p class="iu">Lajmet e ditës</p><div class="ikon">📰</div><p class="iv">iOS 18.7.2</p><p class="id">version i vjetër, i rrezikuar</p><div class="ib">Përditësoni</div></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:92px">DarkSword</p><p class="tit">9 faqe lajmesh të infektuara</p><p class="nen">iPhone pa përditësim</p></div>`,
  '2020': `
  <div class="twc">
    <div class="twk"><div class="twa"></div><div><p class="twn">Llogari e famshme ✔</p><p class="twu">15 korrik 2020</p></div></div>
    <p class="twt">Dërgoni <b>bitcoin</b> në këtë adresë dhe <b>ua kthejmë dyfish</b>!</p>
    <p class="twad">bc1q…xyz</p>
    <p class="tww">⚠️ mesazh i hacker-ave</p>
  </div>
  <div class="anash"><p class="viti">2020</p><p class="tit">Twitter</p><p class="nen">130 llogari të marra</p></div>`,
  '1947': `
  <div class="leter">
    <div class="rr"><b>1545</b> Relay #70 Panel F</div>
    <div class="rr dore">(moth) in relay.</div>
    <div class="mole-vend"><div class="shirit"></div>
      <svg class="mole" viewBox="0 0 200 120"><g fill="#5b4632"><ellipse cx="100" cy="60" rx="9" ry="34"/><path d="M96 40 C60 5 15 10 10 45 C8 70 50 80 94 66Z" opacity=".85"/><path d="M104 40 C140 5 185 10 190 45 C192 70 150 80 106 66Z" opacity=".85"/><path d="M95 70 C70 90 45 110 30 112 C55 95 80 82 95 74Z" opacity=".7"/><path d="M105 70 C130 90 155 110 170 112 C145 95 120 82 105 74Z" opacity=".7"/><path d="M98 28 L80 6 M102 28 L120 6" stroke="#5b4632" stroke-width="2"/></g></svg>
    </div>
    <div class="rr dore">First actual case of bug being found.</div>
    <div class="rr"><b>1600</b> Arctangent started.</div>
  </div>
  <div class="anash"><p class="viti">1947</p><p class="tit">Harvard Mark II</p><p class="nen">mola, «bug»-u i parë</p></div>`,
  '1971': `
  <div class="crt"><div class="ekr">
    <p>BBN-TENEX 1.25, BBN EXEC 1.30</p><p>@</p>
    <p class="shk">I'M THE CREEPER : CATCH ME IF YOU CAN<span class="kursor"></span></p>
  </div></div>
  <div class="anash"><p class="viti">1971</p><p class="tit">Creeper</p><p class="nen">udhëtoi nëpër ARPANET</p></div>`,
  '1983': `
  <div class="crt" style="width:640px"><div class="ekr" style="font-size:24px">
    <p>LOGON: Joshua</p><p>GREETINGS PROFESSOR FALKEN.</p><p>&nbsp;</p><p>SHALL WE PLAY A GAME?</p><p>&nbsp;</p><p class="shk">GLOBAL THERMONUCLEAR WAR<span class="kursor"></span></p>
  </div></div>
  <div class="anash"><p class="viti">1983</p><p class="tit">WarGames</p><p class="nen">fjalëkalimi: emri i djalit</p></div>`,
  '1988': `
  <svg class="rrjet" viewBox="0 0 700 460">${(() => {
    const N = [[80,80],[250,60],[420,90],[600,70],[140,220],[330,210],[520,230],[90,380],[270,370],[450,390],[630,360]];
    const L = [[0,1],[1,2],[2,3],[0,4],[1,5],[2,5],[3,6],[4,5],[5,6],[4,7],[5,8],[6,9],[6,10],[7,8],[8,9],[9,10]];
    const kuq = new Set([1,2,4,5,6,8,9]);
    return L.map(([a,b]) => `<line x1="${N[a][0]}" y1="${N[a][1]}" x2="${N[b][0]}" y2="${N[b][1]}" stroke="${kuq.has(a)&&kuq.has(b)?'#ff3d5a':'#2b4677'}" stroke-width="3" ${kuq.has(a)&&kuq.has(b)?'stroke-dasharray="10 8"':''}/>`).join('') +
      N.map(([x,y],i) => `<g transform="translate(${x-34},${y-26})"><rect width="68" height="46" rx="6" fill="#0d1a36" stroke="${kuq.has(i)?'#ff3d5a':'#00e85e'}" stroke-width="3"/><rect x="24" y="46" width="20" height="8" fill="#2b4677"/>${kuq.has(i)?'<text x="34" y="32" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="22" fill="#ff3d5a">×3</text>':'<circle cx="34" cy="23" r="6" fill="#00e85e"/>'}</g>`).join('');
  })()}</svg>
  <div class="anash"><p class="viti">1988</p><p class="tit">Krimbi Morris</p><p class="nen">kopje mbi kopje, derisa u bllokuan</p></div>`,
  '1989': `
  <div class="crt" style="width:600px"><div class="ekr" style="font-size:22px;color:#ff6b80;text-shadow:0 0 8px rgba(255,61,90,.6);background:radial-gradient(ellipse at center,#2a0710,#0a0204)">
    <p>Dear Customer:</p><p>It is time to pay for your software lease from</p><p><b>PC Cyborg Corporation.</b></p><p>&nbsp;</p><p class="shk" style="color:#ffb020;text-shadow:none">US$189 → P.O. Box, Panama</p><p>boot count: 90<span class="kursor"></span></p>
  </div></div>
  <div class="anash"><p class="viti">1989</p><p class="tit">AIDS Trojan</p><p class="nen">ransomware (<i>skedarët peng për pagesë</i>), me disketë</p></div>`,
  '1996': `
  <div class="peshk">
    <svg viewBox="0 0 260 420" class="grep"><path d="M130 0 V250 C130 330 60 340 50 280" fill="none" stroke="#a9bfdc" stroke-width="10" stroke-linecap="round"/><path d="M50 280 L34 300 L66 296Z" fill="#a9bfdc"/></svg>
    <div class="karte-fj"><span>••••••••</span><small>fjalëkalimi</small></div>
  </div>
  <div class="anash"><p class="viti">1996</p><p class="tit"><em>PH</em>ISHING</p><p class="nen">«peshkimi» me «ph» nga «phreaking»</p></div>`,
  '1961': `
  <div class="crt" style="background:#d9d2bf;box-shadow:0 30px 60px rgba(0,0,0,.45),inset 0 0 0 4px #b9ae93"><div class="ekr" style="background:#f6f1e3;color:#1e2b55;text-shadow:none;font-size:26px">
    <p>MIT COMPATIBLE TIME-SHARING SYSTEM</p><p>&nbsp;</p><p>LOGIN</p>
    <p class="shk" style="color:#0076e9">PASSWORD</p><p style="letter-spacing:6px;color:#9aa3b5">■■■■■■■■<span class="kursor" style="color:#1e2b55"></span></p>
  </div></div>
  <div class="anash"><p class="viti">1961</p><p class="tit">CTSS</p><p class="nen">fjalëkalimi i parë në kompjuter</p></div>`,
  '1993': `
  <div class="qen">
    <div class="ekr2"><p>&gt; Përshëndetje! Jam punonjësi i bankës suaj 🙂</p><p>&gt; Më jepni kodin që ju erdhi…<span class="kursor"></span></p></div>
    <div class="putra">🐕</div>
  </div>
  <div class="anash"><p class="viti">1993</p><p class="tit">«Askush nuk e di</p><p class="tit">që je qen»</p><p class="nen">The New Yorker · Peter Steiner</p></div>`,
  'lajme/konami-style-rrjedhje': `
  <div class="kon">
    <div class="karta-k"><p class="kt">KONAMI STYLE · 2003–2026</p><p>Emri ✓ · Datëlindja ✓</p><p>Telefoni ✓ · Adresa ✓</p><p>Email ✓ · ID e hyrjes ✓</p><p class="ok">Fjalëkalimi ✗ · Karta ✗</p></div>
    <div class="sms-k"><p class="nga">«Konami»</p><p>Llogaria juaj u komprometua. Verifikoni këtu: konami-style-verify.example</p></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:110px">2,24</p><p class="tit">milionë llogari</p><p class="nen">kujdes me mesazhet që do vijnë</p></div>`,
  '1999': `
  <div class="dritare">
    <div class="shir"><i></i><i></i><i></i><span>Inbox</span></div>
    <div class="em"><p><small>Nga:</small> një koleg i njohur</p><p><small>Subjekti:</small> <b>Important Message From…</b></p><p class="tx">Here is that document you asked for … don't show anyone else ;-)</p>
    <div class="bashk"><span class="ik">📄</span> list<em class="r">.doc</em></div></div>
  </div>
  <div class="anash"><p class="viti">1999</p><p class="tit">Melissa</p><p class="nen">50 kopje nga çdo libër adresash</p></div>`,
  '2000': `
  <div class="dritare">
    <div class="shir"><i></i><i></i><i></i><span>Inbox</span></div>
    <div class="em"><p><small>Nga:</small> një mik i njohur</p><p><small>Subjekti:</small> <b>ILOVEYOU</b></p><p class="tx">kindly check the attached LOVELETTER coming from me.</p>
    <div class="bashk"><span class="ik">📄</span> LOVE-LETTER-FOR-YOU.TXT<em class="r">.vbs</em></div></div>
  </div>
  <div class="anash"><p class="viti">2000</p><p class="tit">«Të dua»</p><p class="nen">attachment-i (<i>bashkëngjitja</i>) që dukej si letër</p></div>`,
  '2003': `
  <div class="captcha">
    <div class="tekst-cap"><span style="transform:rotate(-12deg) translateY(6px)">s</span><span style="transform:rotate(8deg)">m</span><span style="transform:rotate(-6deg) translateY(-8px)">w</span><span style="transform:rotate(14deg) translateY(4px)">m</span><svg viewBox="0 0 520 160"><path d="M0 90 C120 30 220 150 330 70 S480 40 520 100" stroke="#0076e9" stroke-width="5" fill="none"/></svg></div>
    <div class="robot"><span class="kut"></span> Nuk jam robot</div>
  </div>
  <div class="anash"><p class="viti">2003</p><p class="tit">CAPTCHA</p><p class="nen">testi që ndan njerëzit nga robotët</p></div>`,
  '2013': `
  <div class="trg">
    <div class="pos"><p class="pt">POS · ARKA</p><p>**** **** **** 4821</p><p class="kq">BlackPOS ▸ kopjoi kartën</p></div>
    <div class="shifra"><p><b>40 mln</b> karta</p><p><b>70 mln</b> klientë</p></div>
  </div>
  <div class="anash"><p class="viti">2013</p><p class="tit">Target</p><p class="nen">hyrja: kredencialet e një furnitori</p></div>`,
  'lajme/gpuscope-skedat-shfletuesi': `
  <div class="gpu">
    <div class="skedat"><span class="s1">Faqe me reklama</span><span class="s2">Banka ●</span><span class="s3">YouTube ▶</span></div>
    <div class="dritare"><div class="cip">GPU</div><div class="valet">${Array.from({length:22},(_,i)=>`<i style="height:${20+((i*37)%70)}px"></i>`).join('')}</div><p class="hamend">«Skeda tjetër: YouTube?»</p></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:92px">GPUScope</p><p class="tit">skedat «përgjojnë» njëra-tjetrën</p><p class="nen">studim · Chrome, Safari, Firefox</p></div>`,
  '2011': `
  <div class="psn">
    <div class="ps"><p class="pt">PlayStation Network</p><p class="po">● Offline</p><p class="pd">nga 20 prill 2011</p></div>
    <div class="nr"><b>77 mln</b> llogari · <b>24</b> ditë pa lojëra</div>
  </div>
  <div class="anash"><p class="viti">2011</p><p class="tit">PlayStation Network</p><p class="nen">24 ditë jashtë linje</p></div>`,
  'lajme/demon-cookies-microsoft365': `
  <div class="dmn">
    <div class="ad"><p class="at">Adobe Sign</p><p>«Marrëveshja e financimit» · nënshkruani</p><div class="ab">Hap dokumentin</div></div>
    <div class="arr">↓</div>
    <div class="ms"><p class="mt">Microsoft 365</p><p class="mu">login.f1maimigp…</p><p class="mk">MFA ✓ … por hacker-i hyn njësoj</p></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:100px">MFA</p><p class="tit">e anashkaluar</p><p class="nen">kit i ri phishing për Microsoft 365</p></div>`,
  '2012': `
  <div class="lnk">
    <div class="hash"><p class="ht">SHA-1 · pa salt</p><p>7c4a8d09ca3762af61e5…</p><p class="kq">→ 123456</p><p>5baa61e4c9b93f3f0682…</p><p class="kq">→ password</p></div>
    <div class="nr"><b>6,5 mln</b> (2012) → <b>+100 mln</b> (2016)</div>
  </div>
  <div class="anash"><p class="viti">2012</p><p class="tit">LinkedIn</p><p class="nen">fjalëkalime pa «kripë»</p></div>`,
  'lajme/auroraex-investim-i-rreme': `
  <div class="aur">
    <div class="tel2"><p class="ap">AuroraEx</p><p class="fit">+38,6% ▲</p><svg viewBox="0 0 260 90"><polyline points="0,80 40,70 80,72 120,50 160,45 200,25 260,8" fill="none" stroke="#00e85e" stroke-width="5"/></svg><div class="terheq">Tërheq paratë ✕</div></div>
    <div class="vpn">🛡 «AuraTunnel VPN» · falas</div>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">INVESTIM</p><p class="tit">i rremë, me program të dëmshëm</p><p class="nen">Android + iPhone · 150+ portofola kripto</p></div>`,
  '2016': `
  <svg class="iot" viewBox="0 0 700 460">
    ${[[70,60],[70,200],[70,340],[250,40],[250,380]].map(([x,y],i)=> i%2===0
      ? `<g transform="translate(${x},${y})"><rect width="90" height="52" rx="12" fill="#0d1a36" stroke="#ff3d5a" stroke-width="3"/><circle cx="45" cy="26" r="14" fill="none" stroke="#ff3d5a" stroke-width="4"/><circle cx="45" cy="26" r="5" fill="#ff3d5a"/></g><line x1="${x+90}" y1="${y+26}" x2="520" y2="230" stroke="#ff3d5a" stroke-width="3" stroke-dasharray="10 8"/>`
      : `<g transform="translate(${x},${y})"><rect y="20" width="100" height="36" rx="8" fill="#0d1a36" stroke="#ff3d5a" stroke-width="3"/><line x1="22" y1="20" x2="12" y2="0" stroke="#ff3d5a" stroke-width="4"/><line x1="78" y1="20" x2="88" y2="0" stroke="#ff3d5a" stroke-width="4"/><circle cx="25" cy="38" r="4" fill="#ff3d5a"/><circle cx="42" cy="38" r="4" fill="#ff3d5a"/></g><line x1="${x+100}" y1="${y+38}" x2="520" y2="230" stroke="#ff3d5a" stroke-width="3" stroke-dasharray="10 8"/>`).join('')}
    <g transform="translate(520,150)"><rect width="130" height="160" rx="12" fill="#0d1a36" stroke="#2b4677" stroke-width="3"/><rect x="18" y="22" width="94" height="14" rx="4" fill="#2b4677"/><rect x="18" y="50" width="94" height="14" rx="4" fill="#2b4677"/><text x="65" y="125" text-anchor="middle" font-family="Anton" font-size="40" fill="#ff3d5a">DOWN</text></g>
  </svg>
  <div class="anash"><p class="viti">2016</p><p class="tit">Mirai</p><p class="nen">kamera dhe router-a me fjalëkalimin e fabrikës</p></div>`,
  '2005': `
  <div class="msp">
    <div class="prof"><p class="pn">MySpace · Profili im</p><p class="ph">«but most of all, samy is my hero»</p><p class="pf">+1 kërkesë miqësie nga Samy</p></div>
    <div class="nr"><b>1 milion</b> profile në <b>20</b> orë</div>
  </div>
  <div class="anash"><p class="viti">2005</p><p class="tit">Samy</p><p class="nen">krimbi më i shpejtë në MySpace</p></div>`,
  'lajme/whatsapp-post-kuantike': `
  <div class="wpq">
    <div class="wc"><p class="wh">🔒 Mesazhet janë të koduara end-to-end</p><div class="bub">Takohemi nesër në 10?</div><div class="bub b2">Po, dakord 👍</div><p class="wk">+ mbrojtje post-kuantike</p></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:100px">WhatsApp</p><p class="tit">kodim për epokën kuantike</p><p class="nen">bisedat 1-me-1 · automatikisht</p></div>`,
  '2008': `
  <div class="cfk">
    <div class="win"><p class="wt">Windows Update</p><p>MS08-067 · 23 tetor 2008</p><div class="btn">Instalo tani</div><p class="mv">«Më vonë…»</p></div>
    <div class="nr"><b>~30%</b> pa përditësim në janar 2009 · <b>9–15 mln</b> kompjuterë</div>
  </div>
  <div class="anash"><p class="viti">2008</p><p class="tit">Conficker</p><p class="nen">krimbi që jetoi nga «më vonë»</p></div>`,
  'lajme/iphone-ios-27-3-1': `
  <div class="ios">
    <div class="tel3"><p class="ih">Settings › General</p><p class="iu">Software Update</p><div class="ikon">⚙️</div><p class="iv">iOS 27.3.1</p><p class="id">Përditësim sigurie</p><div class="ib">Update Now</div></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:110px">27.3.1</p><p class="tit">Përditësoni iPhone-in</p><p class="nen">dobësi e përdorur në sulme</p></div>`,
  '2010': `
  <div class="stx">
    <div class="cent">${Array.from({length:8},(_,i)=>`<div class="c ${[1,3,4,6].includes(i)?'keq':''}"><i></i></div>`).join('')}</div>
    <div class="mon"><p class="mt">SCADA · Natanz</p><p>Rotori 1 … <b>OK</b></p><p>Rotori 2 … <b>OK</b></p><p>Rotori 3 … <b>OK</b></p><p class="mg">«gjithçka normale»<span class="kursor"></span></p></div>
    <div class="usb">USB</div>
  </div>
  <div class="anash"><p class="viti">2010</p><p class="tit">Stuxnet</p><p class="nen">hyri me USB, fshehu dëmin</p></div>`,
  'lajme/vishing-bankat-sms-telefonata': `
  <div class="vsh">
    <div class="tel"><div class="njof"><p class="nga">BANKA JUAJ</p><p>Pagesë në pritje: 940,00 $. Nuk e keni bërë ju? Përgjigjuni <b>YES</b> ose <b>NO</b>.</p></div>
      <div class="pergj">YES</div>
      <div class="thirr"><p class="nr">📞 «Shërbimi i klientit»</p><p class="pyet">Na thoni kodin 6-shifror…</p><p class="kodi">● ● ● ● ● ●</p></div></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:96px">VISHING</p><p class="tit">mesazh + telefonatë</p><p class="nen">~40 banka në SHBA dhe Britani</p></div>`,
  '2017': `
  <div class="wc">
    <div class="wc-koka">Ooops, your files have been encrypted!</div>
    <div class="skedare">${['foto.jpg','raporti.docx','pacientet.xlsx','takimet.pdf'].map(f=>`<span>🔒 ${f}<em>.WNCRY</em></span>`).join('')}</div>
    <div class="celesi"><span>kill switch</span><b class="toggle"><i></i></b></div>
  </div>
  <div class="anash"><p class="viti">2017</p><p class="tit">WannaCry</p><p class="nen">u ndal nga «çelësi i fikjes»</p></div>`,
  '2019': `
  <div class="login">
    <p class="et">Fjalëkalimi</p>
    <div class="fusha">123456<span class="kursor"></span></div>
    <div class="matesi"><i></i></div>
    <p class="gjet">⚠ gjendet për më pak se 1 sekondë</p>
    <p class="mire">✓ «mollë-ura-kitarë»</p>
  </div>
  <div class="anash"><p class="viti">2019</p><p class="tit">23,2 milionë</p><p class="nen">llogari me «123456»</p></div>`,
  // ---- viruset (çelësi «viruset/<id>» → assets/img/viruset/<id>.jpg)
  'viruset/ransomware': `
  <div class="wc" style="width:600px">
    <div class="wc-koka">Skedarët tuaj janë kyçur!</div>
    <div class="skedare">${['foto-familje.jpg','fatura.pdf','kontrata.docx','video.mp4'].map(f=>`<span>🔒 ${f}</span>`).join('')}</div>
    <div class="celesi" style="border-color:#ffb020;color:#ffb020"><span>Paguani për t'i hapur</span><b style="font-family:Anton;font-size:34px">72:00:00</b></div>
  </div>
  <div class="anash"><p class="viti" style="font-size:80px">Ransomware</p><p class="nen"><i>skedarët peng për pagesë</i></p></div>`,
  'viruset/adware': `
  <div style="position:relative;width:600px;height:460px">
    <div class="dritare" style="position:absolute;inset:0;width:auto"><div class="shir"><i></i><i></i><i></i><span>faqja-juaj.al</span></div><div style="padding:30px"><div style="height:18px;width:70%;background:#2b4677;border-radius:6px;margin-bottom:14px"></div><div style="height:18px;width:90%;background:#2b4677;border-radius:6px;margin-bottom:14px"></div><div style="height:18px;width:60%;background:#2b4677;border-radius:6px"></div></div></div>
    ${[['FITUAT një iPhone!','#ff3d5a',40,120,-6],['Ofertë −90% 🔥','#ffb020',300,60,5],['Shkarkoni TANI','#3dff8c',260,250,-3],['Telefoni juaj është i ngadaltë!','#ff3d5a',30,330,4]].map(([t,c,x,y,r])=>`<div style="position:absolute;left:${x}px;top:${y}px;transform:rotate(${r}deg);background:#fff;color:#0d1a36;border:4px solid ${c};border-radius:14px;padding:16px 20px 14px;font-family:Montserrat;font-weight:600;font-size:24px;box-shadow:0 18px 40px rgba(0,0,0,.35)"><b style="position:absolute;right:-12px;top:-14px;width:30px;height:30px;border-radius:50%;background:${c};color:#fff;font-size:18px;text-align:center;line-height:30px">×</b>${t}</div>`).join('')}
  </div>
  <div class="anash"><p class="viti" style="font-size:100px">Adware</p><p class="nen">reklama që nuk i keni kërkuar</p></div>`,
  'viruset/botnet': `
  <svg class="iot" viewBox="0 0 700 460">
    <g transform="translate(290,170)"><rect width="120" height="120" rx="20" fill="#2a0710" stroke="#ff3d5a" stroke-width="4"/><text x="60" y="78" text-anchor="middle" font-family="Anton" font-size="54" fill="#ff3d5a">C&amp;C</text></g>
    ${[[40,30,'💻'],[40,200,'📷'],[40,370,'📱'],[580,30,'📡'],[580,200,'🖨️'],[580,370,'💻'],[310,10,'📺'],[310,390,'⌚']].map(([x,y,e])=>`<line x1="${x+40}" y1="${y+30}" x2="350" y2="230" stroke="#ff3d5a" stroke-width="3" stroke-dasharray="10 8"/><g transform="translate(${x},${y})"><rect width="80" height="60" rx="14" fill="#0d1a36" stroke="#eafff3" stroke-width="3"/><text x="40" y="42" text-anchor="middle" font-size="30">${e}</text></g>`).join('')}
  </svg>
  <div class="anash"><p class="viti" style="font-size:110px">Botnet</p><p class="nen">pajisje të pushtuara që sulmojnë së bashku</p></div>`,
};

const CSS = `
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;background:linear-gradient(135deg,#1d4f9e 0%,#16407f 45%,#0f5b72 100%);color:#eef4ff;position:relative;font-family:'Chakra Petch'}
.sfond{position:absolute;inset:0;background:radial-gradient(ellipse 60% 70% at 30% 50%,rgba(120,200,255,.30),transparent 70%),radial-gradient(ellipse 45% 55% at 95% 100%,rgba(0,232,94,.28),transparent 70%)}
.rrjeta{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);background-size:48px 48px}
.skena{position:absolute;inset:0;display:flex;align-items:center;padding:0 60px;gap:50px}
.skena>:first-child{flex:none}
.anash{flex:1}
.viti{font-family:Anton;font-size:120px;line-height:1;background:linear-gradient(90deg,#3dff8c,#7ff0ff);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 4px 18px rgba(0,0,0,.25))}
.tit{font-size:46px;font-weight:700;margin-top:8px}
.tit em{font-style:normal;color:#3dff8c}
.nen{font-family:'JetBrains Mono';font-size:21px;color:#e3eeff;margin-top:10px;line-height:1.4}
.marka{position:absolute;right:40px;bottom:30px;font-weight:700;font-size:18px;letter-spacing:4px;color:#eafff3}
.kursor{display:inline-block;width:.55em;height:1em;background:currentColor;vertical-align:-.12em;margin-left:4px}
/* 1947 */
.leter{width:560px;height:500px;background:#efe6cf;border-radius:6px;padding:40px 44px;color:#2e3a59;font-family:'JetBrains Mono';font-size:22px;transform:rotate(-2deg);box-shadow:0 30px 60px rgba(0,0,0,.5);background-image:repeating-linear-gradient(transparent 0 43px,rgba(46,58,89,.18) 43px 44px)}
.leter .rr{height:44px;line-height:44px}.leter b{color:#7a2b2b;margin-right:14px}
.leter .dore{font-family:Caveat;font-size:32px;color:#1e2b55}
.mole-vend{position:relative;height:150px;display:flex;justify-content:center;align-items:center}
.mole{width:230px}.shirit{position:absolute;width:300px;height:90px;background:rgba(255,255,255,.45);border:1px solid rgba(0,0,0,.08);transform:rotate(-3deg)}
/* 1971 */
.crt{width:640px;height:440px;border-radius:34px;background:#1a2438;padding:30px;box-shadow:0 30px 60px rgba(0,0,0,.5),inset 0 0 0 4px #2b4677}
.ekr{height:100%;border-radius:20px;background:radial-gradient(ellipse at center,#06260f,#010a04);padding:40px 36px;font-family:'JetBrains Mono';font-size:24px;color:#38ff7a;text-shadow:0 0 10px rgba(56,255,122,.7);line-height:1.7}
.ekr .shk{font-weight:700;margin-top:20px;font-size:27px}
/* 1988, 2016 */
.rrjet,.iot{width:640px;height:auto}
/* 1996 */
.peshk{width:520px;height:520px;position:relative}
.grep{position:absolute;left:150px;top:-60px;width:220px}
.karte-fj{position:absolute;left:150px;top:205px;width:330px;padding:22px 26px;border-radius:16px;background:#0d1a36;border:3px solid #00e85e;transform:rotate(-8deg);font-family:'JetBrains Mono'}
.karte-fj span{display:block;font-size:40px;letter-spacing:6px;color:#00e85e}.karte-fj small{color:#a9bfdc;font-size:18px}
/* 2000 */
.dritare{width:620px;border-radius:16px;overflow:hidden;background:#0d1a36;border:3px solid #2b4677;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.shir{display:flex;gap:8px;align-items:center;padding:14px 18px;background:#081227;color:#7f97ba;font-family:'JetBrains Mono';font-size:18px}
.shir i{width:14px;height:14px;border-radius:50%;background:#2b4677}.shir span{margin-left:12px}
.em{padding:28px 30px;font-family:Montserrat;font-size:23px;line-height:1.6}
.em small{color:#7f97ba;font-size:20px}.em b{color:#ff3d5a;font-family:'Chakra Petch';font-size:28px}
.em .tx{color:#c9d8ee;font-size:20px;margin:12px 0 22px}
.bashk{display:inline-flex;gap:10px;align-items:center;padding:14px 20px;border-radius:12px;border:3px dashed #ff3d5a;background:rgba(255,61,90,.08);font-family:'JetBrains Mono';font-size:21px}
.bashk em.r{color:#ff3d5a;font-style:normal;font-weight:700}
/* 2003 */
.captcha{width:560px;padding:34px;border-radius:18px;background:#0d1a36;border:3px solid #2b4677}
.tekst-cap{position:relative;height:170px;border-radius:12px;background:repeating-linear-gradient(45deg,#13254a 0 12px,#0f1f40 12px 24px);display:flex;justify-content:center;align-items:center;gap:6px;font-family:'Chakra Petch';font-weight:700;font-size:96px;color:#eef4ff;font-style:italic}
.tekst-cap span{display:inline-block}.tekst-cap svg{position:absolute;inset:0;width:100%;height:100%}
.robot{margin-top:26px;display:flex;align-items:center;gap:18px;font-family:Montserrat;font-size:28px;font-weight:600}
.robot .kut{width:44px;height:44px;border-radius:8px;border:3px solid #00e85e;position:relative}
.robot .kut::after{content:'';position:absolute;left:12px;top:4px;width:12px;height:24px;border:solid #00e85e;border-width:0 5px 5px 0;transform:rotate(45deg)}
/* 2017 */
.wc{width:640px;border-radius:16px;overflow:hidden;border:3px solid #ff3d5a;background:#2a0710;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.wc-koka{background:#b3122e;padding:22px 26px;font-weight:700;font-size:30px}
.skedare{padding:24px 26px;display:grid;grid-template-columns:1fr 1fr;gap:12px;font-family:'JetBrains Mono';font-size:19px;color:#ffc2cc}
.skedare em{color:#ff3d5a;font-style:normal;font-weight:700}
.celesi{margin:6px 26px 26px;padding:18px 22px;border-radius:12px;background:#0d1a36;border:3px solid #00e85e;display:flex;align-items:center;justify-content:space-between;font-family:'JetBrains Mono';font-size:26px;font-weight:700;color:#00e85e}
.toggle{width:86px;height:44px;border-radius:22px;background:#00e85e;position:relative}.toggle i{position:absolute;right:5px;top:5px;width:34px;height:34px;border-radius:50%;background:#04101f}
/* 2019 */
.login{width:540px;padding:38px;border-radius:18px;background:#0d1a36;border:3px solid #2b4677;font-family:Montserrat}
.login .et{color:#a9bfdc;font-size:22px;font-weight:600}
.fusha{margin-top:12px;padding:18px 22px;border-radius:12px;border:3px solid #ff3d5a;font-family:'JetBrains Mono';font-size:48px;font-weight:700;letter-spacing:4px}
.matesi{margin-top:18px;height:14px;border-radius:7px;background:#2b4677}.matesi i{display:block;width:12%;height:100%;border-radius:7px;background:#ff3d5a}
.gjet{margin-top:16px;color:#ff3d5a;font-weight:700;font-size:22px}
.mire{margin-top:14px;color:#00e85e;font-family:'JetBrains Mono';font-size:24px;font-weight:700}

.stx{position:relative;width:620px;height:460px}
.cent{display:flex;gap:16px;position:absolute;left:0;top:10px}
.c{width:54px;height:250px;border-radius:27px;background:linear-gradient(90deg,#1b3058,#3d6aa8,#1b3058);border:3px solid #00e85e;position:relative}
.c i{position:absolute;left:12px;right:12px;top:18px;height:10px;border-radius:5px;background:#00e85e}
.c.keq{border-color:#ff3d5a;transform:rotate(4deg)}.c.keq i{background:#ff3d5a}
.mon{position:absolute;left:40px;top:290px;width:420px;background:#081226;border:3px solid #00a5af;border-radius:10px;padding:14px 20px;font-family:'JetBrains Mono';font-size:20px;color:#cfe7ff}
.mon .mt{color:#00a5af;font-weight:700;margin-bottom:6px}.mon b{color:#00e85e}.mon .mg{color:#00e85e;margin-top:6px}
.usb{position:absolute;right:10px;top:330px;width:110px;height:56px;background:#d9e2ef;border-radius:8px;color:#0a1630;font-family:'Chakra Petch';font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center;box-shadow:-34px 0 0 -10px #8c99ad}
.vsh{width:600px;display:flex;justify-content:center}
.tel{width:330px;height:540px;border-radius:40px;background:#0b1730;border:4px solid #2b4677;padding:44px 20px;display:flex;flex-direction:column;gap:16px}
.njof{background:#16264a;border-radius:16px;padding:14px 16px;color:#e6eefc;font-family:Montserrat;font-size:18px;line-height:1.35}
.njof .nga{font-family:'Chakra Petch';font-weight:700;color:#00a5af;font-size:15px;margin-bottom:4px}
.pergj{align-self:flex-end;background:#0076e9;color:#fff;font-family:Montserrat;font-weight:600;font-size:20px;padding:10px 22px;border-radius:18px}
.thirr{margin-top:auto;background:#2a0710;border:3px solid #ff3d5a;border-radius:18px;padding:16px;color:#ffd5dc;font-family:Montserrat;font-size:18px}
.thirr .nr{font-weight:700;font-size:20px}.thirr .pyet{margin-top:6px}.thirr .kodi{font-family:'JetBrains Mono';font-size:26px;color:#ff6b80;margin-top:8px;letter-spacing:4px}

.trg{width:600px;display:flex;flex-direction:column;gap:26px}
.pos{background:#081226;border:3px solid #ff3d5a;border-radius:14px;padding:22px 26px;font-family:'JetBrains Mono';font-size:26px;color:#cfe7ff}
.pos .pt{color:#00a5af;font-weight:700;margin-bottom:8px}.pos .kq{color:#ff6b80;margin-top:10px;font-weight:700}
.shifra{display:flex;gap:22px}.shifra p{flex:1;background:#0d1a36;border:3px solid #2b4677;border-radius:14px;padding:18px;color:#e6eefc;font-family:Montserrat;font-size:24px;text-align:center}
.shifra b{display:block;font-family:Anton;font-size:52px;color:#ffb020}
.gpu{width:620px}
.skedat{display:flex;gap:6px}.skedat span{flex:1;background:#16264a;color:#cfe7ff;font-family:Montserrat;font-weight:600;font-size:18px;padding:12px;border-radius:12px 12px 0 0}
.skedat .s1{background:#2a0710;color:#ff9aaa;border:2px solid #ff3d5a;border-bottom:none}
.dritare{background:#081226;border:3px solid #2b4677;border-radius:0 0 14px 14px;padding:24px;position:relative;height:330px}
.cip{width:120px;height:120px;border:4px solid #00a5af;border-radius:14px;color:#00a5af;font-family:'Chakra Petch';font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center}
.valet{position:absolute;left:170px;right:24px;top:40px;height:110px;display:flex;align-items:flex-end;gap:6px}.valet i{flex:1;background:linear-gradient(#00e85e,#0076e9);border-radius:3px}
.hamend{position:absolute;left:24px;bottom:28px;font-family:'JetBrains Mono';font-size:28px;color:#ff6b80;font-weight:700}

.qen{width:600px;position:relative;height:440px}
.ekr2{background:#081226;border:3px solid #00a5af;border-radius:16px;padding:26px;font-family:'JetBrains Mono';font-size:24px;color:#cfe7ff;line-height:1.6;width:520px}
.putra{position:absolute;right:20px;bottom:0;font-size:170px}
.kon{width:620px;display:flex;flex-direction:column;gap:22px}
.karta-k{background:#081226;border:3px solid #ff3d5a;border-radius:14px;padding:20px 24px;font-family:'JetBrains Mono';font-size:22px;color:#cfe7ff;line-height:1.55}
.karta-k .kt{color:#ff6b80;font-weight:700}.karta-k .ok{color:#00e85e}
.sms-k{background:#16264a;border-radius:16px;padding:16px 20px;color:#e6eefc;font-family:Montserrat;font-size:20px;width:520px;align-self:flex-end}
.sms-k .nga{font-family:'Chakra Petch';font-weight:700;color:#ffb020;font-size:16px}

.lnk{width:600px;display:flex;flex-direction:column;gap:22px}
.hash{background:#081226;border:3px solid #00a5af;border-radius:14px;padding:20px 24px;font-family:'JetBrains Mono';font-size:24px;color:#cfe7ff;line-height:1.5}
.hash .ht{color:#00a5af;font-weight:700}.hash .kq{color:#ff6b80;font-weight:700;padding-left:30px}
.nr{background:#0d1a36;border:3px solid #2b4677;border-radius:14px;padding:16px 22px;color:#e6eefc;font-family:Montserrat;font-size:24px}.nr b{color:#ffb020;font-family:Anton;font-size:34px;letter-spacing:1px}
.aur{width:600px;display:flex;flex-direction:column;align-items:center;gap:20px}
.tel2{width:330px;background:#0b1730;border:4px solid #2b4677;border-radius:34px;padding:30px 24px}
.tel2 .ap{font-family:'Chakra Petch';font-weight:700;color:#ffb020;font-size:26px}.tel2 .fit{font-family:Anton;color:#00e85e;font-size:56px;margin:6px 0}
.terheq{margin-top:14px;background:#2a0710;border:3px solid #ff3d5a;color:#ff9aaa;border-radius:14px;padding:12px;text-align:center;font-family:Montserrat;font-weight:600;font-size:22px}
.vpn{background:#16264a;border-radius:14px;padding:12px 20px;color:#cfe7ff;font-family:Montserrat;font-weight:600;font-size:22px}

.cfk{width:600px;display:flex;flex-direction:column;gap:22px}
.win{background:#f3f6fb;border-radius:16px;padding:24px 28px;color:#1b2a44;font-family:Montserrat;font-size:24px;box-shadow:0 10px 30px #0006}
.win .wt{font-weight:700;color:#0067c0;font-size:28px;margin-bottom:6px}
.win .btn{margin:18px 0 10px;background:#0067c0;color:#fff;border-radius:10px;padding:12px 20px;display:inline-block;font-weight:700}
.win .mv{color:#c62b3c;font-weight:700}
.tel3{width:340px;background:#f2f2f7;border:6px solid #1c1c1e;border-radius:44px;padding:34px 26px;text-align:center;font-family:Montserrat;color:#1c1c1e;box-shadow:0 10px 30px #0007}
.ios{width:600px;display:flex;justify-content:center}
.tel3 .ih{font-size:18px;color:#8e8e93;text-align:left}.tel3 .iu{font-size:28px;font-weight:700;text-align:left;margin-bottom:18px}
.tel3 .ikon{font-size:84px}.tel3 .iv{font-size:30px;font-weight:700;margin-top:6px}.tel3 .id{font-size:20px;color:#3a3a3c}
.tel3 .ib{margin-top:20px;background:#007aff;color:#fff;border-radius:14px;padding:14px;font-weight:700;font-size:24px}

.psn{width:600px;display:flex;flex-direction:column;gap:22px}
.ps{background:#0a1430;border:3px solid #2f6bff;border-radius:16px;padding:26px 28px;font-family:Montserrat;color:#dfe8ff;font-size:24px}
.ps .pt{font-weight:700;font-size:30px;color:#fff}.ps .po{color:#ff5a6e;font-weight:700;margin:10px 0}.ps .pd{font-family:'JetBrains Mono';color:#9fb6e8}
.dmn{width:600px;display:flex;flex-direction:column;align-items:center;gap:10px}
.ad,.ms{width:520px;border-radius:16px;padding:20px 24px;font-family:Montserrat;font-size:22px}
.ad{background:#fff;color:#222}.ad .at{color:#d7262e;font-weight:700;font-size:26px}.ad .ab{margin-top:12px;background:#d7262e;color:#fff;border-radius:10px;padding:10px 16px;display:inline-block;font-weight:700}
.arr{color:#00e85e;font-size:40px;font-weight:700}
.ms{background:#081226;border:3px solid #ff3d5a;color:#dfe8ff}.ms .mt{font-weight:700;font-size:26px}.ms .mu{font-family:'JetBrains Mono';color:#ff9aaa;margin:6px 0}.ms .mk{color:#ffb020;font-weight:600}

.msp{width:600px;display:flex;flex-direction:column;gap:22px}
.prof{background:#eef3ff;border-radius:16px;padding:24px 28px;font-family:Montserrat;color:#1b2a44;font-size:24px;box-shadow:0 10px 30px #0006}
.prof .pn{font-weight:700;color:#003399;font-size:26px}.prof .ph{font-style:italic;color:#c62b3c;font-weight:700;margin:12px 0}.prof .pf{color:#3a4a66}
.wpq{width:600px;display:flex;justify-content:center}
.wc{width:460px;background:#0b141a;border:3px solid #25d366;border-radius:20px;padding:24px;font-family:Montserrat}
.wc .wh{color:#ffd279;font-size:18px;text-align:center;background:#182229;border-radius:10px;padding:8px;margin-bottom:16px}
.bub{background:#202c33;color:#e9edef;border-radius:12px;padding:12px 16px;font-size:24px;width:fit-content;margin-bottom:10px}.bub.b2{background:#005c4b;margin-left:auto}
.wc .wk{color:#25d366;font-weight:700;font-size:22px;text-align:center;margin-top:12px}
.twc{width:560px;background:#fff;color:#0f1419;border-radius:24px;padding:34px 36px;font-family:Montserrat;box-shadow:0 10px 30px #0007}
.twk{display:flex;gap:16px;align-items:center}.twa{width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,#00a5af,#0076e9)}
.twn{font-weight:700;font-size:24px;margin:0}.twu{color:#536471;font-size:18px;margin:4px 0 0}
.twt{font-size:32px;line-height:1.35;margin:24px 0 14px}.twad{font-family:'JetBrains Mono';color:#1d9bf0;font-size:24px;margin:0}
.tww{margin:22px 0 0;color:#d4183d;font-weight:700;font-size:22px}
`;

(async () => {
  const vetem = process.argv[2];
  const dosja = path.join(REPO, 'assets/img/kuriozitete'); fs.mkdirSync(dosja, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [id, html] of Object.entries(SKENAT)) {
    if (vetem && vetem !== id) continue;
    await p.setContent(`<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@600&family=Chakra+Petch:wght@600;700&family=JetBrains+Mono:wght@500;700&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>${CSS}</style></head><body><div class="sfond"></div><div class="rrjeta"></div><div class="skena">${html}</div><div class="marka">CYBERILLY · ${id.startsWith('viruset/') ? 'VIRUSET' : id.startsWith('lajme/') ? 'LAJME' : 'KURIOZITET'}</div></body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const dalja = id.includes('/') ? path.join(REPO, 'assets/img', id + '.jpg') : path.join(dosja, `kur-${id}.jpg`);
    fs.mkdirSync(path.dirname(dalja), { recursive: true });
    await p.screenshot({ path: dalja, type: 'jpeg', quality: 86 });
    console.log('gati', id);
  }
  await b.close();
})();
