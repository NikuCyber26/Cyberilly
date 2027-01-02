# Ndërton faqet e lajmeve të Cyberilly (lajme/*.html, lajme/index.html) dhe seksionin e lajmeve në kreu
import re, html, pathlib
import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from common import *
from fjalori import shpjego
PUBLIKUAR = '15 dhjetor 2026'

LAJMET = [
dict(
 slug='whatsapp-business-kode-te-vjedhura-mesazhe-bizneseve',
 foto='whatsapp-business-kode.jpg', kredi=None,
 shkurt=['Hacker-at mblodhën të paktën 23.926 kode hyrjeje për WhatsApp Business, me të cilat mund të dërgojnë mesazhe në emër të bizneseve të vërteta.','Mesazhi i rremë shfaqet te biseda që keni tashmë me bankën ose dyqanin, me emrin e tij dhe ndonjëherë me shenjën e verifikimit.','Asnjë kompani serioze nuk ju kërkon kodin personal të kartës, kodin e verifikimit ose numrin e kartës në chat.'], etiketa='WHATSAPP', shtegu='WhatsApp',
 data_iso='2027-01-02', data_burimit='2 janar 2027', publikuar='2 janar 2027',
 titulli='WhatsApp Business: hacker-at mund të shkruajnë në emër të bankave dhe dyqaneve',
 titulli_kartes='Mesazh nga «banka» në WhatsApp? Verifikojeni para se të veproni',
 pershkrimi='Hacker-at vodhën kode hyrjeje për WhatsApp Business dhe mund të shkruajnë në emër të bizneseve të vërteta. Ja si e dalloni mashtrimin.',
 hyrja='Kompania e sigurisë <a href="https://www.cloudsek.com/" target="_blank" rel="noopener"><strong>CloudSEK</strong></a> zbuloi se hacker-at (<em>mashtruesit online</em>) kanë mbledhur <strong>të paktën 23.926 token</strong> të Meta-s për WhatsApp Business, pra kodet me të cilat bizneset dërgojnë mesazhe automatike te klientët. Kush ka një kod të vlefshëm mund të shkruajë <strong>në emër të një banke, dyqani ose institucioni të vërtetë</strong>, pa fjalëkalim dhe pa telefonin e tyre.',
 burimi=dict(emri='The Hacker News', titulli='Hackers Harvest 23,900+ WhatsApp Business Tokens to Text Customers as Real Businesses', autori='Swati Khandelwal', url='https://thehackernews.com/2027/01/hackers-harvest-23900-whatsapp-business.html',
   tjeter=('CloudSEK: raporti i studiuesve', 'https://www.cloudsek.com/blog/large-scale-ai-attack-on-whatsapp-business-partners-16-000-organisations-exposed')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Sipas CloudSEK, kodet u morën kryesisht duke sulmuar kompanitë që u ofrojnë bizneseve shërbimin e mesazheve në WhatsApp: të paktën 90 të tilla u synuan dhe 55 mund të jenë komprometuar. Kode të tjera u gjetën në programe të publikuara gabimisht në internet ose te të dhënat e vjedhura nga kompjuterë të infektuar. Studiuesit thonë se mund të preken të paktën 16.000 organizata dhe se sulmi vazhdon.</p>
<p>WhatsApp nuk është hakuar dhe llogaritë personale nuk preken. Por një mesazh i dërguar me një kod të vjedhur shfaqet <strong>te biseda që keni tashmë me atë biznes</strong>, me emrin e tij dhe, te llogaritë e verifikuara, me shenjën e verifikimit. Studiuesit treguan një mesazh prove nga llogaria e verifikuar e një banke të madhe, pa e përmendur emrin. Deri tani nuk raportohet asnjë klient i mashtruar.</p>

<h2>Pse është e rrezikshme</h2>
<p>Jemi mësuar t\'u besojmë bisedave të vjetra me bankën, dyqanin ose postën. Kjo e bën mesazhin e rremë shumë më bindës se një mesazh nga një numër i panjohur.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> edhe nëse mesazhi vjen nga llogaria e vërtetë e biznesit, me shenjën e verifikimit, mos jepni kurrë PIN-in, kodin që ju vjen me SMS ose numrin e kartës në chat, dhe mos instaloni aplikacione sepse jua kërkon mesazhi.</p>
''',
 veprimi=['Për çdo kërkesë për pagesë, instalim aplikacioni ose konfirmim identiteti, verifikojeni te aplikacioni zyrtar i kompanisë ose duke telefonuar numrin e saj zyrtar.', 'Mos klikoni lidhje në mesazhe që ju nxitojnë, edhe kur vijnë nga një bisedë e vjetër me një biznes.', 'Tregojuani këtë prindërve dhe të afërmve që përdorin WhatsApp për bankën ose blerjet.', 'Për bizneset që përdorin WhatsApp Business: pyesni ofruesin tuaj nëse është prekur, ndërroni kodet e hyrjes (sidomos ato që nuk skadojnë kurrë) dhe kontrolloni mesazhet dhe ndryshimet e fundit në llogari.'],
),
dict(
 slug='iphone-d0wnp0ur-faqe-te-hakuara-perditesoni', foto='iphone-d0wnp0ur.jpg', kredi=None,
 shkurt=['Studiuesit gjetën d0wnp0ur, një grup mjetesh sulmi që synon iPhone dhe iPad me versione të vjetra përmes faqeve të hakuara, pa klikuar asgjë.','Prek iPhone-ët me versionet 27.0 deri në 27.2.1; Apple i ka mbyllur dobësitë me përditësimet e dhjetorit.','Mjafton të përditësoni telefonin: te Cilësimet › Të përgjithshme › Përditësimi i softuerit.'], etiketa='IPHONE', shtegu='iPhone',
 data_iso='2027-01-02', data_burimit='2 janar 2027', publikuar='2 janar 2027',
 titulli='iPhone: faqe të hakuara përpiqen të vjedhin të dhëna nga telefonat e papërditësuar',
 titulli_kartes='iPhone i papërditësuar? Faqe të hakuara po e provojnë',
 pershkrimi='Studiuesit gjetën d0wnp0ur, mjete sulmi që synojnë iPhone-ët e papërditësuar përmes faqeve të hakuara. Ja si mbroheni.',
 hyrja='Studiuesit e kompanive të sigurisë <a href="https://www.iverify.com/" target="_blank" rel="noopener"><strong>iVerify</strong></a> dhe <a href="https://report-uri.com/" target="_blank" rel="noopener"><strong>Report URI</strong></a> (shërbim që mbledh sinjalizimet e sigurisë nga shfletuesit për faqet e internetit) gjetën <strong>d0wnp0ur</strong>, një grup mjetesh sulmi që hacker-at (<em>mashtruesit online</em>) e kanë vendosur në faqe interneti të hakuara. Synon <strong>iPhone dhe iPad me versione të vjetra</strong> që hapin këto faqe në Safari, <strong>pa pasur nevojë të klikoni ose të shkarkoni asgjë</strong>.',
 burimi=dict(emri='The Hacker News', titulli='New d0wnp0ur Exploit Kit Targets iOS 27 Users Through Hacked Websites Without User Interaction', autori='Ravie Lakshmanan', url='https://thehackernews.com/2027/01/new-d0wnp0ur-exploit-kit-targets-ios-27.html',
   tjeter=('iVerify: raporti i studiuesve', 'https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit')),
 trupi='''
<h2>Kë prek</h2>
<p>Sipas studiuesve, mjetet synojnë iPhone-ët me versionet 27.0, 27.0.1, 27.2 dhe 27.2.1. Dobësitë që përdorin janë mbyllur nga Apple me përditësimet e tetorit dhe të dhjetorit 2026. Versioni më i ri sot është iOS 27.3.1, i 21 dhjetorit.</p>
<p>Hacker-at e përshtatën sulmin rreth 14 orë pasi një nga dobësitë u bë publike dhe e ndryshuan të paktën 449 herë në dy ditët pasuese. Sulmi u gjet në disa faqe në gjuhën turke dhe arabe, disa prej të cilave dyshohet se janë hakuar.</p>

<h2>Çfarë kërkon të vjedhë</h2>
<p>Sipas studiuesve, qëllimi është të lexojë historikun dhe cookies (<em>«biskotat» që ju mbajnë të futur në faqe</em>) e Safari-t, fjalëkalimet e ruajtura, tekstin e kopjuar, dhe të regjistrojë ekranin ose të shohë mesazhet, kontaktet, email-et dhe shënimet. Për momentin sulmi nuk funksionon mirë dhe shpesh dështon, por mund të përmirësohet shpejt.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> me këtë lloj sulmi nuk ka asnjë shenjë paralajmëruese: faqja duket normale. Mbrojtja e vetme është një telefon i përditësuar.</p>
''',
 veprimi=['Përditësoni iPhone-in dhe iPad-in te Cilësimet › Të përgjithshme › Përditësimi i softuerit.', 'Ndizni përditësimet automatike te i njëjti ekran, që të mos mbeteni pas.', 'Nëse keni në familje një iPhone ose iPad të vjetër, kontrolloni edhe atë: shpesh harrohen.', 'Për bizneset: kontrolloni që telefonat e punës të jenë të përditësuar dhe mos i lejoni në rrjetin e punës pa përditësim.'],
),
dict(
 slug='zapier-rrjedhje-kredenciale-automatizimet', foto='zapier-kredenciale.jpg', kredi=None,
 shkurt=['Zapier njoftoi se hacker-at përdorën llogarinë e një punonjësi dhe panë të dhëna klientësh dhe cilësimet e automatizimeve, nga 30 marsi deri më 27 korrik 2026.','Fjalëkalimet dhe kodet e hyrjes që janë shkruar drejtpërdrejt brenda automatizimeve duhen konsideruar të zbuluara.','Lidhjet e zakonshme me aplikacionet e tjera nuk duket të jenë prekur; ndryshoni kodet e shkruara me dorë dhe ndizni verifikimin me dy hapa.'], etiketa='BIZNES', shtegu='Biznese',
 data_iso='2027-01-01', data_burimit='31 dhjetor 2026', publikuar='1 janar 2027',
 titulli='Zapier: hacker-at panë cilësimet e automatizimeve. Ndryshoni kodet që keni shkruar brenda tyre',
 titulli_kartes='Bizneset me Zapier: ndryshoni kodet e shkruara në automatizime',
 pershkrimi='Zapier njoftoi se hacker-at panë të dhëna klientësh dhe cilësimet e automatizimeve për katër muaj. Ja çfarë duhet të bëjë biznesi juaj tani.',
 hyrja='Kompania amerikane <a href="https://zapier.com/" target="_blank" rel="noopener"><strong>Zapier</strong></a>, që lidh aplikacionet e punës me njëri-tjetrin që detyrat të kryhen vetë (p.sh. çdo email i ri të ruhet automatikisht në një tabelë), njoftoi se hacker-at (<em>mashtruesit online</em>) përdorën <strong>llogarinë e një punonjësi</strong> për të parë të dhëna klientësh dhe cilësimet e automatizimeve, <strong>nga 30 marsi deri më 27 korrik 2026</strong>.',
 burimi=dict(emri='The Hacker News', titulli='Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens', autori='Ravie Lakshmanan', url='https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html',
   tjeter=('Zapier: njoftimi zyrtar i sigurisë', 'https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool')),
 trupi='''
<h2>Çfarë mund të jetë parë</h2>
<p>Sipas njoftimit zyrtar, hacker-at hynë në një mjet të brendshëm analizash të kompanisë dhe panë emra klientësh, adresa email-i, fjalëkalime në formë të koduar (jo të lexueshme) dhe një pjesë të mesazheve me ekipin e ndihmës. Panë edhe cilësimet e Zap-eve (<em>automatizimet që krijoni në Zapier</em>), përfshirë ato të ndalura ose të fshira.</p>
<p>Rreziku më i madh: kodet e hyrjes dhe fjalëkalimet që dikush i ka shkruar <strong>drejtpërdrejt brenda hapave të një automatizimi</strong>, në vend që të lidhte aplikacionin në mënyrën e zakonshme. Zapier thotë që këto duhen konsideruar të zbuluara. Për lidhjet e zakonshme me aplikacionet e tjera, kompania thotë se nuk ka prova që janë prekur.</p>
<p>Zapier nuk ka thënë sa klientë janë prekur, as si u mor llogaria e punonjësit. Kompania thotë se e ka mbyllur hyrjen dhe do t\'i kontaktojë drejtpërdrejt klientët që duhet të bëjnë diçka.</p>

<h2>Pse ka rëndësi për bizneset e vogla</h2>
<p>Shumë biznese të vogla përdorin Zapier për të lidhur email-in, tabelat, dyqanin online ose programin e faturave. Nëse dikush ka shkruar aty një fjalëkalim ose kod hyrjeje, hacker-at mund ta përdorin për të hyrë në ato shërbime.</p>
<p>Sipas Zapier, nuk mjafton të ndalni ose të fshini automatizimin: kodi duhet ndryshuar te shërbimi ku përdoret.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> Zapier thotë se nuk ju kërkon kurrë fjalëkalime ose kode hyrjeje me email, telefon ose chat. Pas një njoftimi të tillë, hacker-at shpesh dërgojnë mesazhe të rreme «nga ekipi i sigurisë».</p>
''',
 veprimi=['Kontrolloni nëse në automatizimet tuaja ka fjalëkalime ose kode hyrjeje të shkruara me dorë; Zapier ka nxjerrë një mjet pastrimi për t\'i gjetur.', 'Ndryshoni ato fjalëkalime dhe kode te shërbimi ku përdoren, edhe nëse automatizimi është ndalur ose fshirë.', 'Lidhini aplikacionet përmes lidhjeve të zakonshme të Zapier, jo duke shkruar kodet brenda hapave.', 'Ndizni verifikimin me dy hapa në llogarinë tuaj Zapier.', 'Mos jepni kurrë fjalëkalime ose kode me email, telefon ose chat, edhe kur thonë se janë nga Zapier.'],
),
dict(
 slug='android-mbrojtje-post-kuantike-lidhjet', foto='android-post-kuantik.jpg', kredi=None,
 shkurt=['Google nisi të shtojë mbrojtjen post-kuantike te lidhjet e koduara të telefonave Android 12 e më të rinj që e mbështesin.','Qëllimi: që të dhënat që kalojnë sot në internet të mos mund të lexohen vite më vonë, kur të ekzistojnë kompjuterë kuantikë.','Për përdoruesit nuk duhet bërë asgjë; ndryshimet i bëjnë Google dhe zhvilluesit e aplikacioneve.'], etiketa='ANDROID', shtegu='Android',
 data_iso='2026-12-31', data_burimit='31 dhjetor 2026', publikuar='1 janar 2027',
 titulli='Android merr mbrojtje post-kuantike për lidhjet e koduara: një lajm i mirë që nuk kërkon asgjë nga ju',
 titulli_kartes='Lajm i mirë për Android: lidhje të koduara për epokën kuantike',
 pershkrimi='Google po shton mbrojtjen post-kuantike te lidhjet e koduara të Android 12 e më të rinj. Ja çfarë do të thotë për ju dhe pse nuk keni nevojë të bëni asgjë.',
 hyrja='Google njoftoi se telefonat <strong>Android 12 e më të rinj</strong> që e mbështesin po marrin <strong>mbrojtjen post-kuantike</strong> (<em>kodim që i reziston edhe kompjuterëve kuantikë të së ardhmes</em>) për lidhjet e koduara me faqet dhe shërbimet në internet. Ky është një lajm i mirë: <strong>ju nuk keni nevojë të bëni asgjë</strong>.',
 burimi=dict(emri='The Hacker News', titulli='Google Rolls Out Post-Quantum TLS Protection for Supported Android 12 and Newer Devices', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/google-rolls-out-post-quantum-tls.html',
   tjeter=('Android Developers: njoftimi zyrtar', 'https://developer.android.com/blog/posts/securing-androids-network-connections-for-the-quantum-era')),
 trupi='''
<h2>Pse ka rëndësi</h2>
<p>Sot, kur telefoni juaj lidhet me një faqe ose aplikacion, të dhënat kodohen që askush të mos i lexojë gjatë rrugës. Ekspertët paralajmërojnë se hacker-at (<em>mashtruesit online</em>) mund t\'i ruajnë sot të dhënat e koduara dhe t\'i zbërthejnë vite më vonë, kur të ekzistojnë kompjuterë kuantikë mjaftueshëm të fuqishëm. Mbrojtja e re e bën këtë shumë më të vështirë.</p>
<p>Sipas Google, telefonat Android që e mbështesin do ta përdorin mbrojtjen e re si zgjedhjen e parë gjatë janarit 2027. Kur faqja ose shërbimi në anën tjetër nuk e mbështet, lidhja mbetet e koduar me mënyrat e deritanishme.</p>

<h2>Kë prek</h2>
<p>Telefonat me Android 12 e më të rinj që e mbështesin. Punën kryesore e bëjnë Google dhe zhvilluesit e aplikacioneve, të cilëve Google u ka dhënë udhëzime si të përgatiten.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> mbrojtja e lidhjeve nuk ju mbron nga mashtrimet. Nëse hapni një faqe false ose instaloni një aplikacion të rremë, të dhënat shkojnë prapë te hacker-at. Instaloni aplikacione vetëm nga Google Play.</p>
''',
 veprimi=['Nuk keni nevojë të ndryshoni asnjë cilësim: mbrojtja vjen vetë.', 'Mbani telefonin të përditësuar te Cilësimet › Sistemi › Përditësimi i softuerit.', 'Përditësoni aplikacionet nga Google Play, sepse ndryshimet arrijnë edhe përmes tyre.', 'Nëse telefoni juaj ka Android më të vjetër se versioni 12, kontrolloni nëse merr ende përditësime; nëse jo, mendoni për një telefon më të ri.'],
),
dict(
 slug='zoho-hacker-te-dhena-klientesh-faturat', foto='zoho-te-dhena-klientesh.jpg', kredi=None,
 shkurt=['Zoho konfirmoi se hacker-at morën kontrollin e llogarive të punës së dy punonjësve dhe kopjuan të dhëna nga sistemi ku ruhen të dhënat e klientëve.','Mund të jenë marrë emra, email-e, numra telefoni, adresa, si dhe detaje të abonimeve, faturave, pagesave dhe kontratave.','Rreziku kryesor për bizneset janë faturat dhe kërkesat e rreme për pagesë në një llogari tjetër bankare.'], etiketa='BIZNES', shtegu='Biznese',
 data_iso='2026-12-31', data_burimit='31 dhjetor 2026', publikuar='31 dhjetor 2026',
 titulli='Zoho: hacker-at morën të dhënat e klientëve dhe të faturave. Kujdes nga kërkesat e rreme për pagesë',
 titulli_kartes='Bizneset me Zoho: kujdes nga faturat e rreme',
 pershkrimi='Zoho konfirmoi se hacker-at kopjuan të dhëna klientësh, abonimesh dhe faturash pasi morën dy llogari punonjësish. Ja si ta mbroni biznesin nga pagesat e rreme.',
 hyrja='Kompania indiane <a href="https://www.zoho.com/" target="_blank" rel="noopener"><strong>Zoho</strong></a>, që ofron email, kontabilitet dhe programe të tjera për biznese, konfirmoi se hacker-at (<em>mashtruesit online</em>) morën kontrollin e <strong>llogarive të punës së dy punonjësve</strong> përmes manipulimit të njerëzve. Me njërën prej tyre, kopjuan informacion nga sistemi ku kompania ruan të dhënat e klientëve. Zoho thotë se <strong>fjalëkalimet, kartat bankare dhe të dhënat që klientët mbajnë në aplikacionet e saj nuk janë prekur</strong>.',
 burimi=dict(emri='The Hacker News', titulli='Zoho Confirms Hackers Stole Customer Data After Compromising Two Employee Accounts', autori='Swati Khandelwal', url='https://thehackernews.com/2026/12/zoho-confirms-hackers-stole-customer.html',
   tjeter=('Zoho: njoftimi zyrtar i sigurisë', 'https://www.zoho.com/blog/general/security-notice.html')),
 trupi='''
<h2>Çfarë mund të jetë marrë</h2>
<p>Sipas njoftimit të kompanisë, mund të jenë marrë emrat, pozicionet e punës, adresat e email-it, numrat e telefonit, emrat dhe adresat e kompanive, si dhe detaje të abonimeve, rinovimeve, faturave, pagesave dhe kontratave. Mund të jenë marrë edhe shënimet e bisedave të klientëve me ekipet e shitjes dhe të ndihmës.</p>
<p>Zoho nuk ka thënë sa klientë janë prekur, as kur hynë hacker-at. Kompania thotë se i ka mbyllur hyrjet, i ka siguruar dy llogaritë dhe po i kontakton drejtpërdrejt klientët e prekur.</p>

<h2>Pse ka rëndësi për bizneset e vogla</h2>
<p>Kur hacker-at dinë kë paguani, sa paguani dhe kur ju skadon abonimi, mund të dërgojnë një faturë ose një email që duket krejt i vërtetë dhe t\'ju kërkojnë ta bëni pagesën në një llogari tjetër bankare.</p>
<p>Zoho thotë se nuk do t\'ju kërkojë kurrë fjalëkalime ose kode verifikimi me telefon a email, as të miratoni një hyrje që nuk e keni nisur ju, as pagesë në llogari personale, me karta dhuratë ose në kriptomonedha.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> çdo mesazh ose telefonatë që ju kërkon të paguani në një llogari të re bankare duhet verifikuar përpara pagesës, duke telefonuar furnitorin në numrin që e keni vetë, jo në atë që ju jep mesazhi.</p>
''',
 veprimi=['Mos paguani asnjë faturë në një llogari bankare të re pa e verifikuar me telefon te furnitori, në numrin që e keni vetë.', 'Paralajmëroni personin që merret me pagesat dhe financat në biznesin tuaj.', 'Mos jepni kurrë fjalëkalime ose kode verifikimi me telefon ose email, edhe kur thonë se janë nga Zoho.', 'Mos miratoni në telefon një hyrje në llogari që nuk e keni nisur vetë.', 'Ndizni verifikimin me dy hapa në llogarinë tuaj Zoho, nëse nuk e keni ndezur.'],
),
dict(
 slug='mac-perditesim-chrome-fals-vjedh-fjalekalime', foto='mac-chrome-fals.jpg', kredi=None,
 shkurt=['Në kompjuterët Mac po përhapet RPG Stealer, një program që shtiret si përditësim i Google Chrome dhe vjedh fjalëkalimet, mesazhet dhe portofolat kripto.','Kurthi nis kur përdoruesi mashtrohet të ngjitë një komandë në aplikacionin Terminal; pastaj dritaret false i kërkojnë fjalëkalimin e Mac-ut.','Chrome nuk ju kërkon kurrë fjalëkalimin e kompjuterit dhe nuk përditësohet përmes komandave që ngjitni vetë.'], etiketa='MAC', shtegu='Mac',
 data_iso='2026-12-30', data_burimit='30 dhjetor 2026', publikuar='31 dhjetor 2026',
 titulli='Një «përditësim» i rremë i Chrome në Mac vjedh fjalëkalimet, mesazhet dhe portofolat kripto',
 titulli_kartes='Kujdes në Mac: «përditësimi i Chrome» që vjedh fjalëkalimet',
 pershkrimi='RPG Stealer shtiret si përditësim i Chrome në Mac dhe kërkon fjalëkalimin e kompjuterit për të vjedhur fjalëkalime, mesazhe dhe portofola kripto. Ja si ta njihni.',
 hyrja='Studiuesit e kompanisë <strong>Jamf</strong> zbuluan <strong>RPG Stealer</strong>, një program i ri për Mac që shtiret si <strong>përditësim i Google Chrome</strong>. Hacker-at (<em>mashtruesit online</em>) e nisin me një truk të thjeshtë: e bindin përdoruesin të ngjitë një komandë në aplikacionin <strong>Terminal</strong> (<em>vendi ku Mac-u merr komanda me shkrim</em>). Pas kësaj, programi shfaq dritare që duken si të Chrome dhe kërkon fjalëkalimin e Mac-ut.',
 burimi=dict(emri='The Hacker News', titulli='New macOS RPG Stealer Poses as Chrome Update to Steal Passwords and Hijack Browser Sessions', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/new-macos-rpg-stealer-poses-as-chrome.html',
   tjeter=('Jamf: raporti origjinal i studiuesve', 'https://www.jamf.com/blog/rpg-stealer-signed-macos-stealer/')),
 trupi='''
<h2>Si ju mashtron</h2>
<p>Programi hap një dritare me ikonën e Chrome dhe titullin «Google Chrome needs a security update» (<em>Google Chrome ka nevojë për një përditësim sigurie</em>) dhe kërkon leje të plotë mbi skedarët. Kur hapni vetë Chrome, del një dritare tjetër që ju kërkon fjalëkalimin e Mac-ut për ta «përditësuar». Programi kërkon edhe frazat e rikuperimit të portofolave fizike kripto Ledger dhe Trezor.</p>
<p>Programi ishte i nënshkruar me një certifikatë të vlefshme zhvilluesi të Apple, prandaj në fillim dukej i besueshëm. Sipas artikullit, Apple e ka anuluar certifikatën pasi u njoftua nga studiuesit.</p>

<h2>Çfarë vjedh</h2>
<p>Fjalëkalimet dhe cookies e shfletuesve, fjalëkalimet e ruajtura në Mac, të dhëna nga aplikacionet e fjalëkalimeve si 1Password, Bitwarden dhe KeePassXC, bisedat nga Telegram, Signal, WhatsApp dhe iMessage, shënimet, kodet rezervë të verifikimit me dy hapa dhe skedarë nga dosjet Desktop, Documents dhe Downloads. Me cookies e vjedhura, hacker-at mund të hyjnë në llogaritë tuaja pa e ditur fjalëkalimin.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> asnjë faqe e vërtetë nuk ju kërkon të kopjoni dhe të ngjitni një komandë në Terminal për të «rregulluar» ose «përditësuar» diçka. Nëse një faqe ju kërkon këtë, mbylleni menjëherë.</p>
''',
 veprimi=['Mos ngjitni kurrë në Terminal komanda që ju jep një faqe interneti, një reklamë ose një mesazh.', 'Përditësoni Chrome vetëm nga brenda tij: menyja › Ndihma › Rreth Google Chrome.', 'Mos e shkruani fjalëkalimin e Mac-ut në dritare që dalin papritur për një «përditësim».', 'Mos shkruani kurrë frazën e rikuperimit të portofolit kripto në asnjë dritare ose faqe.', 'Nëse e keni ngjitur një komandë të tillë, ndryshoni fjalëkalimet e rëndësishme nga një pajisje tjetër, dilni nga të gjitha seancat dhe kërkoni ndihmë nga një specialist.'],
),
dict(
 slug='iphone-p7-faqe-video-false-vjedhje', foto='iphone-p7-faqe-video-false.jpg', kredi=None,
 shkurt=['Mijëra iPhone të papërditësuar u infektuan me P7, një program që vjedh fjalëkalimet, shënimet, fotot dhe portofolat kripto.','Kurthi janë faqe false me seriale të shkurtra, video dhe libra: mjafton të hapet faqja në një iPhone me sistem të vjetër.','Mbrojtja është e thjeshtë: përditësoni iOS në versionin 27.3.1, ose 18.7.13 për telefonat që nuk marrin versionin 27.'], etiketa='IPHONE', shtegu='iPhone',
 data_iso='2026-12-30', data_burimit='30 dhjetor 2026', publikuar='30 dhjetor 2026',
 titulli='Faqe false me seriale dhe video infektojnë iPhone-ët e papërditësuar me një program që vjedh fjalëkalimet',
 titulli_kartes='P7 vjedh nga iPhone-ët e vjetër: përditësoni sot',
 pershkrimi='Studiuesit gjetën mijëra iPhone të infektuar me P7, që vjedh fjalëkalimet, shënimet dhe portofolat kripto përmes faqeve false me video. Ja si mbroheni.',
 hyrja='Studiuesit e kompanisë <strong>iVerify</strong> zbuluan se mijëra iPhone në shumë vende janë infektuar me <strong>P7</strong>, një program që vjedh të dhëna. Kurthi janë <strong>faqe false me seriale të shkurtra, video dhe libra</strong>: kur hapen në një iPhone me sistem të vjetër, programi hyn vetë, pa asnjë shkarkim. Hacker-at (<em>mashtruesit online</em>) përdorin të njëjtën familje mjetesh si <a href="darksword-faqe-lajmesh-iphone.html">sulmi me faqet e lajmeve</a> që shkruam më 24 dhjetor.',
 burimi=dict(emri='The Hacker News', titulli='Thousands of iPhones Infected With Malware That Reads C2 Addresses Hidden in Brand Logos', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/thousands-of-iphones-infected-with.html',
   tjeter=('iVerify: raporti origjinal i studiuesve', 'https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos')),
 trupi='''
<h2>Çfarë vjedh</h2>
<p>Sipas studiuesve, P7 merr fjalëkalimet e ruajtura në iCloud Keychain, shënimet e Apple Notes, fotot dhe imazhet nga WhatsApp dhe Telegram, listën e aplikacioneve dhe të dhënat e portofolave kripto. Një version i ri lexon edhe çfarë shkruani në aplikacionet e portofolave, pesë herë në sekondë.</p>
<p>Deri më 22 dhjetor, studiuesit gjetën të paktën 107 faqe aktive që e përhapnin, kryesisht faqe false me seriale të shkurtra dhe libra. Sipas raportimeve, kurthi është shfaqur edhe përmes reklamave.</p>

<h2>Kë prek</h2>
<p>iPhone-ët që nuk janë përditësuar. Në telefonat shumë të vjetër, me versione nga 13.7 deri në 17.2.1, të njëjtat faqe përdorin një program tjetër vjedhës. iPhone-ët e përditësuar nuk preken nga ky sulm.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> faqet që ofrojnë seriale, filma ose libra falas, sidomos kur ju vijnë përmes reklamave ose mesazheve, janë kurthi më i zakonshëm. Edhe pa shkarkuar asgjë, një telefon i papërditësuar mund të infektohet.</p>
''',
 veprimi=['Përditësoni iPhone-in te Cilësimet › Të përgjithshme › Përditësimi i softuerit: versioni 27.3.1 i iOS, ose 18.7.13 për telefonat që nuk marrin versionin 27.', 'Ndizni përditësimet automatike, që telefoni të mos mbetet pas.', 'Mos hapni faqe me seriale, filma ose libra falas që ju vijnë nga reklama ose mesazhe të panjohura.', 'Nëse telefoni juaj ka qenë i vjetër dhe keni hapur faqe të tilla, ndryshoni fjalëkalimet e rëndësishme nga një pajisje tjetër dhe kontrolloni portofolat kripto.'],
),
dict(
 slug='ccc-email-te-rreme-paralajmerime-konference', foto='ccc-email-te-rreme.jpg', kredi=None,
 shkurt=['Një hacker përdori sistemin e email-it të organizatorëve të një konference të madhe në Hamburg për të dërguar paralajmërime të rreme sigurie në emër të tyre.','Brenda 18 minutave, email-et arritën në 5.144 adresa, përfshirë njerëz që kishin shkruar vite më parë dhe nuk kishin lidhje me konferencën.','Një email që vjen nga adresa e vërtetë e një organizate mund të jetë prapë i rremë: kontrolloni gjithmonë te faqja zyrtare.'], etiketa='MASHTRIM', shtegu='Mashtrime',
 data_iso='2026-12-30', data_burimit='28 dhjetor 2026', publikuar='30 dhjetor 2026',
 titulli='Email-e alarmi nga adresa e vërtetë, por të rreme: si u përdor sistemi i një konference për të përhapur panik',
 titulli_kartes='Email nga adresa e vërtetë, por i rremë: kontrolloni te faqja zyrtare',
 pershkrimi='Hacker-at dërguan paralajmërime të rreme sigurie nga sistemi i vërtetë i organizatorëve të një konference në Hamburg. Ja çfarë mëson kjo për çdo email alarmi.',
 hyrja='Më 25 dhjetor, hacker-at (<em>mashtruesit online</em>) gjetën një hyrje të pambrojtur në sistemin që organizatorët e <strong>Chaos Communication Congress</strong> në Hamburg përdorin për t\'u shkruar folësve dhe pjesëmarrësve. Përmes tij dërguan email-e që thoshin se konferenca ishte e rrezikshme dhe se njerëzit duhej të mos udhëtonin ose të largoheshin menjëherë nga qyteti. <strong>Email-et vinin nga adresa e vërtetë e organizatorëve, por paralajmërimet ishin të rreme.</strong>',
 burimi=dict(emri='The Record', titulli='Cyberattack targets Hamburg hacker conference, sends fake security warnings to attendees', autori='Daryna Antoniuk', url='https://therecord.media/cyberattack-targets-hamburg-hacker-conference',
   tjeter=('CCC: deklarata zyrtare për incidentin', 'https://www.ccc.de/en/disclosure/2026-12-25-request-tracker-incident')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Organizatorët e konferencës përdorin Request Tracker për t\'u shkruar folësve, ekipeve dhe njerëzve që kërkojnë ndihmë. Sipas deklaratës së tyre, një pikë hyrjeje e sistemit nuk kërkonte fjalëkalim. Hacker-at e përdorën për 18 minuta e 7 sekonda dhe email-et arritën në 5.144 adresa. Organizatorët ndaluan edhe 82.849 email-e të tjera para se të niseshin.</p>
<p>Disa nga marrësit nuk kishin lidhje me konferencën e këtij viti: biseda të vjetra që duhej të ishin fshirë kishin mbetur në sistem, në lista të çaktivizuara. Organizatorët thonë se hacker-at mund të dërgonin email-e, por nuk mund të lexonin bisedat e vjetra apo të merrnin adresat. Ata u dërguan të gjithëve një sqarim dhe një kërkesë për ndjesë të njëjtën mbrëmje.</p>
<p>Ndihmuan edhe vetë marrësit: disa prej tyre nuk e besuan menjëherë email-in dhe njoftuan organizatorët.</p>

<h2>Pse ka rëndësi për ju</h2>
<p>Zakonisht ju këshillojmë të kontrolloni adresën e dërguesit. Ky rast tregon se nuk mjafton: kur hacker-at hyjnë në sistemin e një organizate, email-i mashtrues vjen nga adresa e saj e vërtetë.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> një email që ju tremb ose ju kërkon të veproni menjëherë duhet kontrolluar te faqja zyrtare ose me një telefonatë, edhe kur adresa e dërguesit duket e saktë.</p>
<p>Për bizneset, mësimi është i dyfishtë: mbroni me fjalëkalim çdo hyrje të sistemeve që dërgojnë email-e në emrin tuaj dhe fshini rregullisht të dhënat e vjetra që nuk ju duhen më.</p>
''',
 veprimi=['Para se të veproni sipas një email-i alarmi, hapni vetë faqen zyrtare të organizatës dhe kontrolloni nëse ka njoftim.', 'Nëse keni dyshime, telefononi organizatën në numrin që gjeni vetë, jo në atë të email-it.', 'Mos klikoni lidhje dhe mos hapni attachment (<em>bashkëngjitje</em>) në email-e që ju bëjnë presion.', 'Nëse keni biznes, kontrolloni që çdo sistem që dërgon email-e në emrin tuaj kërkon fjalëkalim dhe fshini bisedat e vjetra që nuk ju duhen.'],
),
dict(
 slug='citrix-endpoint-management-cloud-rrjedhje', foto='citrix-endpoint-management-cloud.jpg', kredi=None,
 shkurt=['Një hacker vodhi të dhëna klientësh nga shërbimi në cloud Citrix Endpoint Management.','Mund të jenë marrë emra, email-e, numra telefoni, vendndodhje të pajisjeve dhe fjalëkalimet e çelësat që kompanitë kishin vendosur në shërbim.','Bizneset që e përdorin duhet të ndryshojnë fjalëkalimet e Wi-Fi-t, të VPN-së dhe të llogarive që kalojnë përmes shërbimit, dhe të paralajmërojnë punonjësit për mesazhe mashtruese.'], etiketa='BIZNES', shtegu='Biznesi',
 data_iso='2026-12-29', data_burimit='29 dhjetor 2026', publikuar='29 dhjetor 2026',
 titulli='Citrix: hacker-at vodhën të dhëna nga shërbimi në cloud për menaxhimin e telefonave dhe laptopëve të punës',
 titulli_kartes='Bizneset me Citrix Endpoint Management: ndryshoni fjalëkalimet dhe çelësat',
 pershkrimi='Një hacker vodhi të dhëna klientësh nga shërbimi në cloud Citrix Endpoint Management. Ja çfarë duhet të bëjnë bizneset që e përdorin.',
 hyrja='<strong>Citrix</strong> njoftoi se një hacker vodhi të dhëna klientësh nga shërbimi në cloud <strong>Citrix Endpoint Management</strong>. Kompania i konsideron të ekspozuar <strong>të gjitha fjalëkalimet, çelësat dhe certifikatat</strong> që klientët e prekur kishin vendosur në shërbim. Hacker-at (<em>mashtruesit online</em>) mund t\'i përdorin të dhënat e vjedhura edhe për mesazhe mashtruese drejt punonjësve.',
 burimi=dict(emri='The Hacker News', titulli='Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation', autori='Swati Khandelwal', url='https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html',
   tjeter=('Citrix: njoftimi zyrtar për incidentin', 'https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Sipas The Hacker News, hacker-i shfrytëzoi një dobësi në një pjesë të vjetër programi që shërbimi përdorte, mori kontrollin e një serveri dhe prej andej arriti te bazat e të dhënave të klientëve. Të dhënat u kopjuan rreth 24 dhjetorit, dhe kompania i njoftoi klientët më 28 dhjetor.</p>
<p>Në varësi të klientit, mund të jenë marrë emrat, email-et dhe numrat e telefonit të punonjësve, të dhëna për pajisjet, përfshirë historinë e vendndodhjes, si edhe fjalëkalimet, çelësat dhe certifikatat e vendosura në shërbim, për shembull fjalëkalimet e Wi-Fi-t dhe të VPN-së. Kompania nuk ka thënë sa klientë janë prekur.</p>
<p>Citrix thotë se e ka mbyllur hyrjen e hacker-it, e ka rindërtuar shërbimin dhe ka rregulluar dobësinë. Fjalëkalimet dhe çelësat që i kanë vendosur vetë klientët duhet t\'i ndryshojnë klientët.</p>

<h2>Kë prek</h2>
<p>Bizneset që përdorin Citrix Endpoint Management në cloud. Këshillat vlejnë për të gjithë klientët, edhe për ata që nuk janë kontaktuar. Kush përdor XenMobile Server duhet të instalojë menjëherë rregullimin e ri, sepse dobësia po shfrytëzohet edhe aty.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> punonjësit mund të marrin email-e, SMS ose telefonata mashtruese që përmendin emrin, email-in ose numrin e tyre. Kjo nuk është provë që mesazhi vjen nga kompania.</p>
''',
 veprimi=['Ndryshoni fjalëkalimet e Wi-Fi-t, të VPN-së dhe të llogarive të punës që kalojnë përmes shërbimit.', 'Ndërroni çelësat, token-at dhe certifikatat e lidhura me shërbimin, përfshirë ato të Apple.', 'Kontrolloni pajisjet dhe llogaritë e regjistruara përmes shërbimit për veprime të panjohura që nga 24 dhjetori.', 'Paralajmëroni punonjësit për mesazhe mashtruese që përdorin të dhënat e tyre.'],
),
dict(
 slug='papercut-perditesimet-dolen-7-dobesi', foto='papercut-perditesimet-dolen.jpg', kredi=None,
 shkurt=['PaperCut publikoi më 29 dhjetor versionet 26.0.8 dhe 25.0.15, që rregullojnë 7 dobësi, dy prej tyre kritike.','Hacker-at kishin lidhur deri në 4 nga këto dobësi për të marrë kontrollin e serverave të ekspozuar në internet.','Përditësoni sot. Përditësimi nuk e pastron një server që është sulmuar tashmë: kontrolloni për shenja ndërhyrjeje.'], etiketa='DOBËSI', shtegu='Dobësi dhe përditësime',
 data_iso='2026-12-29', data_burimit='29 dhjetor 2026', publikuar='29 dhjetor 2026',
 titulli='PaperCut publikoi rregullimet: 7 dobësi, dy kritike. Bizneset duhet të përditësojnë sot',
 titulli_kartes='PaperCut: rregullimi doli. Përditësoni në 26.0.8 ose 25.0.15',
 pershkrimi='PaperCut publikoi versionet 26.0.8 dhe 25.0.15 për PaperCut NG/MF, që rregullojnë 7 dobësi të shfrytëzuara në sulme. Ja çfarë duhet të bëjnë bizneset.',
 hyrja='Siç kishte njoftuar, <strong>PaperCut</strong> publikoi më 29 dhjetor rregullimet për programin <strong>PaperCut NG/MF</strong>. Versionet <strong>26.0.8 dhe 25.0.15</strong> mbyllin <strong>7 dobësi, dy prej tyre kritike</strong>. Hacker-at (<em>mashtruesit online</em>) kishin lidhur deri në katër prej tyre për të marrë kontrollin e serverave që shiheshin nga interneti.',
 burimi=dict(emri='The Hacker News', titulli='PaperCut Ships Urgent Patches After Attackers Chain Up to 4 Flaws for Remote Code Execution', autori='Swati Khandelwal', url='https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html',
   tjeter=('PaperCut: buletini zyrtar i sigurisë, 29 dhjetor 2026', 'https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/')),
 trupi='''
<h2>Çfarë u rregullua</h2>
<p>Dy dobësitë kritike, me pikë 9,2 nga 10, lejojnë që dikush pa llogari të ekzekutojë kod në server, ose që një përdorues i thjeshtë të marrë të drejtat e administratorit, duke regjistruar një emër që sistemi e ngatërron me emrin e një administratori. Pesë dobësitë e tjera lejojnë, ndër të tjera, ndryshimin e cilësimeve të sigurisë dhe parjen ose devijimin e dokumenteve që presin për t\'u printuar.</p>
<p>Kompania thotë se di për një numër të vogël sulmesh të synuara dhe se ende nuk e ka përcaktuar cilin kombinim dobësish përdorën hacker-at. Disa nga dobësitë u gjetën gjatë hetimit, jo në sulme.</p>

<h2>Çfarë duhet të bëni</h2>
<p>Versionet 26.0.7 dhe 25.0.14 nuk mjaftojnë. Kush ka versionin 24 ose më të vjetër duhet të kalojë drejtpërdrejt te 26.0.8. Në Linux dhe macOS rekomandohet 26.0.8.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> përditësimi nuk e pastron një server që është sulmuar tashmë. Nëse gjeni shenja ndërhyrjeje, kompania këshillon ta fshini plotësisht serverin, ta rindërtoni dhe të riktheni një kopje rezervë nga para se të nisnin problemet.</p>
''',
 veprimi=['Përditësoni sot në versionin 26.0.8 ose 25.0.15.', 'Nëse nuk mund ta përditësoni menjëherë, mbajeni serverin të bllokuar nga interneti, edhe përmes reverse proxy.', 'Kontrolloni për llogari të panjohura, llogari me emra që ngjajnë me administratorët, skedarë .jar të panjohur dhe rinisje të pashpjegueshme.', 'Ruani kopjet rezervë në një vend të sigurt para çdo ndryshimi.'],
),
dict(
 slug='ivanti-itsm-cloud-sulm-kredenciale', foto='ivanti-itsm-cloud.jpg', kredi=None,
 shkurt=['Ivanti mbylli platformën e saj në cloud për ndihmën teknike, pasi hacker-at hynë në bazën e të dhënave ku ruheshin kredencialet e klientëve.','Hacker-at i përdorën për t\'u futur në Microsoft 365 të disa kompanive kliente pa kaluar asnjë kontroll MFA.','Bizneset që e përdorin duhet t\'i ndryshojnë menjëherë fjalëkalimet dhe çelësat e lidhur me platformën, duke filluar nga email-i dhe sistemet e hyrjes.'], etiketa='BIZNES', shtegu='Biznesi',
 data_iso='2026-12-23', data_burimit='23 dhjetor 2026', publikuar='28 dhjetor 2026',
 titulli='Ivanti mbyll platformën e saj në cloud pas një sulmi të automatizuar me AI që vodhi kredencialet e klientëve',
 titulli_kartes='Bizneset me Ivanti ITSM: ndryshoni kredencialet tani',
 pershkrimi='Hacker-at vodhën kredencialet që platforma ITSM e Ivanti përdorte për t\'u lidhur me email-in dhe sistemet e kompanive kliente. Ja çfarë duhet të bëjnë bizneset.',
 hyrja='Kompania <strong>Ivanti</strong> ka mbyllur të gjitha ambientet tregtare në cloud të platformës së saj <strong>ITSM</strong>. Hacker-at (<em>mashtruesit online</em>) hynë në <strong>bazën e të dhënave me kredencialet e klientëve</strong>, ato që platforma përdor për t\'u lidhur me email-in dhe sistemet e kompanive.',
 burimi=dict(emri='Help Net Security', titulli='AI-driven attack forces Ivanti to shut down its cloud ITSM platform', autori='Sinisa Markovic', url='https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/',
   tjeter=('Ivanti: njoftimi zyrtar për incidentin', 'https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Më 17 dhjetor, kompania vuri re aktivitet të dyshimtë në një nga ambientet e saj në cloud. Në ditët në vijim, aktiviteti u përhap në ambiente të tjera dhe më 21 dhjetor kompania i pezulloi ato. Më 22 dhjetor u tha të gjithë klientëve tregtarë t'i konsiderojnë të komprometuara të dhënat e hyrjes që kishin ndarë me platformën.</p>
<p>Sipas kompanisë, sulmi ishte i automatizuar, me mjete të inteligjencës artificiale, dhe nuk përdori ndonjë dobësi të panjohur, por funksione të ligjshme. Sipas Microsoft-it, hacker-at hynë te llogaritë e disa kompanive përmes aplikacioneve që e lidhin platformën me to: kjo rrugë nuk kërkon hyrjen e një përdoruesi dhe nuk shfaq asnjë kërkesë MFA. Aty kërkuan në kutitë e email-it fjalë si «password», «secret» dhe «VPN».</p>
<p>Kompania thotë se qindra klientë kanë raportuar përpjekje sulmi, dhe se të dhënat e vjedhura janë përdorur në ambientet e një numri të kufizuar klientësh. Më 23 dhjetor, 13 ambiente ishin ende jashtë funksionit, pa një datë rikthimi.</p>

<h2>Kë prek</h2>
<p>Bizneset që përdorin këtë platformë në cloud, sidomos ato që e kanë lidhur me email-in ose sistemet e hyrjes.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> mos prisni rikthimin e platformës. Fjalëkalimet dhe çelësat e lidhur me të duhet të ndryshohen tani.</p>
''',
 veprimi=['Ndryshoni menjëherë fjalëkalimet dhe çelësat që platforma përdorte, duke filluar nga email-i dhe sistemet e hyrjes.', 'Bllokoni çdo trafik që duket se vjen nga platforma.', 'Nëse e keni lidhur me Microsoft 365, kontrolloni hyrjet e këtyre aplikacioneve nga 20 dhjetori e më herët.', 'Kontrolloni të gjitha aplikacionet aty për çelësa hyrjeje të shtuar pas 17 dhjetorit dhe hiqni ato që nuk i keni miratuar.'],
),
dict(
 slug='iphone-airdrop-dobesi-skedar-pa-prekje', foto='iphone-airdrop-dobesi.jpg', kredi=None,
 shkurt=['Një dobësi lejonte dikë pranë jush t\'i dërgonte iPhone-it një skedar me AirDrop që hapej vetë, pa e prekur ju, edhe me cilësimin «Contacts Only».','Apple e ka rregulluar në iOS 27.3.1 dhe në përditësimet e tjera të dhjetorit. Nuk ka raporte për sulme të vërteta.','Përditësoni çdo pajisje me të njëjtën llogari Apple. Ku nuk mundeni, mbyllni marrjen e skedarëve («Receiving Off»).'], etiketa='DOBËSI', shtegu='Dobësi dhe përditësime',
 data_iso='2026-12-25', data_burimit='25 dhjetor 2026', publikuar='28 dhjetor 2026',
 titulli='iPhone: një dobësi te AirDrop lejonte hapjen e skedarëve pa asnjë prekje. Përditësoni në iOS 27.3.1',
 titulli_kartes='AirDrop: përditësoni iPhone-in dhe mbylleni marrjen kur nuk ju duhet',
 pershkrimi='Studiuesit e Calif treguan si dikush pranë jush mund t\'i dërgonte iPhone-it një PDF që hapej vetë përmes AirDrop. Apple e ka rregulluar. Ja çfarë duhet të bëni.',
 hyrja='Studiuesit e kompanisë <strong>Calif</strong> treguan se një dobësi në iPhone lejonte dikë që ndodhej pranë jush të <strong>hiqej si një pajisje juaja</strong> dhe t\'i dërgonte telefonit, përmes AirDrop, një skedar që <strong>hapej vetë, pa e prekur ju</strong>. Apple e ka rregulluar në <strong>iOS 27.3.1</strong>.',
 burimi=dict(emri='The Hacker News', titulli='iOS Certificate Flaw Could Let Nearby Attackers Force iPhones to Open AirDrop PDFs Without a Tap', autori='Swati Khandelwal', url='https://thehackernews.com/2026/12/researchers-exploit-ios-certificate.html',
   tjeter=('Apple: njoftimi i sigurisë për përditësimin', 'https://support.apple.com/en-us/150281')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Kur dikush ju dërgon diçka në këtë mënyrë, iPhone-i kontrollon kush është dërguesi. Skedarët nga pajisjet tuaja, me të njëjtën llogari Apple, pranohen automatikisht, ndërsa ato nga kontaktet kërkojnë miratimin tuaj. Sipas studiuesve, ky kontroll mund të mashtrohej: një pajisje e huaj mund të hiqej si pajisja juaj dhe skedari pranohej e hapej menjëherë.</p>
<p>Në provën e tyre, një laptop i dërgoi një iPhone-i me iOS 27.3 një PDF, edhe pse marrja ishte vendosur te «Contacts Only» (<em>Vetëm kontaktet</em>), dhe telefoni e hapi vetë. Studiuesit thonë se, me dobësi të tjera që nuk i kanë publikuar, arritën të merrnin kontrollin e telefonit, por kjo nuk është verifikuar nga të tjerë.</p>
<p>Dobësia ka kodin <strong>CVE-2026-114015</strong>. Rregullimi vjen në iOS 27.3.1, si dhe në iOS 18.7.13 për iPhone XS dhe XR, dhe në përditësimet e iPad, Mac dhe pajisjeve të tjera të Apple. Deri në publikimin e artikullit nuk kishte raporte për sulme të vërteta.</p>

<h2>Çfarë mbetet</h2>
<p>Sipas studiuesve, përditësimi nuk i mbyll të gjitha rrugët: kush ka marrë tashmë kontrollin e një pajisjeje tjetër me të njëjtën llogari Apple, mund të vazhdojë të dërgojë skedarë që hapen vetë. Ata thonë gjithashtu se kanë gjetur një problem tjetër, ende pa rregullim, që po ia raportojnë Apple-it.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> mos pranoni skedarë që nuk i prisni, edhe kur emri i dërguesit ju duket i njohur.</p>
''',
 veprimi=['Përditësoni iPhone-in te Cilësimet › Të përgjithshme › Përditësimi i softuerit.', 'Përditësoni çdo pajisje tjetër me të njëjtën llogari Apple: iPad, Mac, orë.', 'Te pajisjet që nuk përditësohen dot, vendoseni marrjen te «Receiving Off» (<em>Marrja e çaktivizuar</em>).', 'Lockdown Mode e ndaloi pranimin automatik gjatë provave dhe shfaqi një pyetje.'],
),
dict(
 slug='lastpass-limolane-phishing-fjalekalimi-kryesor', foto='lastpass-limolane.jpg', kredi=None,
 shkurt=['Që nga 16 dhjetori, email-e false në emër të LastPass paralajmërojnë për «ndryshime» në llogari dhe ju kërkojnë të «rishikoni» diçka.','Faqja false ia kalon menjëherë faqes së vërtetë fjalëkalimin kryesor dhe kodin njëpërdorimësh, ndaj hacker-at hyjnë edhe kur keni verifikim me dy hapa.','Kompania nuk ju kërkon kurrë fjalëkalimin kryesor. Hapeni aplikacionin vetë, mos klikoni lidhjet.'], etiketa='PHISHING', shtegu='Mashtrime',
 data_iso='2026-12-18', data_burimit='18 dhjetor 2026', publikuar='27 dhjetor 2026',
 titulli='LastPass paralajmëron: email-e false me «njoftime sigurie» vjedhin fjalëkalimin kryesor dhe kodet',
 titulli_kartes='Email-e false të LastPass: nuk ju kërkojmë kurrë fjalëkalimin kryesor',
 pershkrimi='Fushata LimoLane dërgon email-e false në emër të LastPass dhe vjedh fjalëkalimin kryesor dhe kodet e verifikimit. Ja si e dalloni dhe çfarë të bëni.',
 hyrja='<strong>LastPass</strong> paralajmëron për një fushatë phishing që e ka quajtur <strong>LimoLane</strong>. Hacker-at (<em>mashtruesit online</em>) dërgojnë email-e që duken si njoftime sigurie të kompanisë dhe synojnë dy gjëra: <strong>fjalëkalimin kryesor</strong>, që hap të gjitha fjalëkalimet e tjera, dhe <strong>kodet e verifikimit me dy hapa</strong>.',
 burimi=dict(emri='LastPass Blog', titulli='Spotted, Traced, Shut Down: Inside LastPass\'s Response to the LimoLane Phishing Campaign', autori='ekipi TIME i LastPass', url='https://blog.lastpass.com/posts/limolane-phishing-campaign', tjeter=None),
 trupi='''
<h2>Si duket mashtrimi</h2>
<p>Fushata nisi rreth 16 dhjetorit. Email-et kanë tituj si «Your authenticator was disconnected» (<em>Aplikacioni i kodeve u shkëput</em>), «Two-step verification turned off» (<em>Verifikimi me dy hapa u çaktivizua</em>) ose «Emergency access request pending» (<em>Kërkesë për qasje emergjente në pritje</em>). Të gjitha kanë një buton të kuq që ju fton të «rishikoni ndryshimin». Dërgohen nga adresa email-i të vërteta, por që nuk kanë lidhje me kompaninë.</p>
<p>Butoni ju kalon përmes një faqeje false «Verifying you are human» (<em>Po verifikojmë që jeni njeri</em>) dhe ju çon te një kopje e faqes së hyrjes, me adresën tuaj të shkruar tashmë. Sipas kompanisë, kjo faqe <strong>ia kalon menjëherë faqes së vërtetë fjalëkalimin dhe kodin</strong> që shkruani. Kështu hacker-at hyjnë në llogari brenda pak sekondash, edhe kur keni verifikim me dy hapa me kode.</p>
<p>Kompania thotë se po i mbyll adresat e fushatës. Burimi nuk thotë nëse janë marrë llogari klientësh.</p>

<h2>Pse ka rëndësi</h2>
<p>Fjalëkalimi kryesor është çelësi i të gjitha fjalëkalimeve tuaja. Kush e merr atë dhe kodin, mund të hapë gjithë kasafortën.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> kompania shkruan qartë se askush prej saj nuk do t\'ju kërkojë kurrë fjalëkalimin kryesor. Çdo email që ju çon te një faqe ku duhet ta shkruani, trajtojeni si mashtrim.</p>
''',
 veprimi=['Mos klikoni lidhjen. Hapni vetë faqen zyrtare, duke shkruar adresën, ose aplikacionin zyrtar dhe kontrolloni aty cilësimet e sigurisë.', 'Nëse e keni shkruar fjalëkalimin kryesor ose një kod, ndryshojeni fjalëkalimin kryesor nga një pajisje tjetër, dilni nga të gjitha seancat dhe kontrolloni verifikimin me dy hapa.', 'Sipas kompanisë, passkeys ose çelësat fizikë të sigurisë janë mënyra e vetme që ky lloj mashtrimi nuk e kalon.', 'Email-et e dyshimta dërgojini te abuse@lastpass.com.'],
),
dict(
 slug='britani-vale-rrjedhjesh-krishtlindje-furnitore', foto='britani-vale-rrjedhjesh.jpg', kredi=None,
 shkurt=['Në Britani, të paktën 22 marka paralajmëruan klientët për incidente kibernetike brenda 10 ditëve para Krishtlindjeve.','Shumë prej tyre u prekën përmes të njëjtëve furnitorë teknologjie: Yotpo për marketingun, Apexx për pagesat dhe Runa për kartat e dhuratave.','Kur një kompani njofton rrjedhje, prisni email-e dhe telefonata false që përdorin të dhënat tuaja. Mos klikoni lidhje, hyni vetë te faqja zyrtare.'], etiketa='RRJEDHJE', shtegu='Rrjedhje të dhënash',
 data_iso='2026-12-18', data_burimit='18 dhjetor 2026', publikuar='27 dhjetor 2026',
 titulli='Vala e rrjedhjeve në Britani: 22 marka të prekura brenda 10 ditëve, shumë përmes të njëjtëve furnitorë',
 titulli_kartes='22 marka britanike të prekura para Krishtlindjeve: rreziku vjen nga furnitorët',
 pershkrimi='Ryanair, Tesco, Boots, Sainsbury\'s dhe të tjera paralajmëruan klientët për rrjedhje të dhënash. Shumë u prekën përmes të njëjtëve furnitorë. Ja çfarë duhet të bëni.',
 hyrja='Brenda 10 ditëve para Krishtlindjeve, <strong>të paktën 22 marka që punojnë në Britani</strong> paralajmëruan klientët për incidente kibernetike. Shumë prej tyre nuk u sulmuan drejtpërdrejt: hacker-at (<em>mashtruesit online</em>) hynë te <strong>furnitorët e teknologjisë</strong> që këto marka i përdorin për marketing, pagesa ose karta dhuratash.',
 burimi=dict(emri='The Record', titulli='More than 20 brands hit in 10 days as Britain\'s Christmas cyber breach wave spreads', autori='Alexander Martin', url='https://therecord.media/british-brands-report-wave-of-christmas-breaches', tjeter=None),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Disa nga rastet lidhen me të njëjtin furnitor. Përmes Yotpo u prekën TM Lewin, Liverpool FC, dyqani i turneut Wimbledon dhe Ann Summers. Kompania thotë se e zbuloi ndërhyrjen më 10 dhjetor dhe e ndali katër ditë më vonë. Përmes Apexx mund të jenë prekur të dhënat e rreth 575.000 pasagjerëve të Ryanair, Jet2 dhe Virgin Atlantic. Te Runa u fshinë bilancet e disa kartave të Sainsbury's, John Lewis dhe Marks & Spencer.</p>
<p>Edhe Tesco, Boots, Sainsbury's, Travelodge, Gumtree, New Look dhe të tjera njoftuan incidente. Të dhënat që mund të jenë marrë ndryshojnë nga rasti në rast: emra, email-e, numra telefoni, adresa shtëpie dhe, te shërbimi mjekësor online i Boots, receta dhe rezultate konsultash. Burimi nuk thotë se janë prekur karta bankare ose fjalëkalime.</p>

<h2>Pse ka rëndësi edhe për ju</h2>
<p>Një dyqan mund të jetë i kujdesshëm, por të dhënat tuaja kalojnë edhe te kompanitë që punojnë për të. Pas çdo rrjedhjeje vijnë mesazhe false që përmendin blerjen, fluturimin ose porosinë tuaj të vërtetë, ndaj duken të besueshme.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> një email që përmend saktë emrin, adresën ose blerjen tuaj nuk është provë se vjen nga kompania. Hacker-at mund t'i kenë këto të dhëna nga rrjedhja.</p>
''',
 veprimi=['Nëse jeni klient i një kompanie që njofton rrjedhje, ndiqni udhëzimet e saj vetëm nga faqja zyrtare ose aplikacioni.', 'Përdorni fjalëkalim të fortë dhe të ndryshëm për çdo llogari.', 'Aktivizoni verifikimin me dy hapa ose passkeys kudo ku mundeni.', 'Kontrolloni bilancin e kartave të dhuratave dhe të pikëve të besnikërisë.'],
),
dict(
 slug='govee-drita-krishtlindjesh-dobesi-14-milione', foto='govee-drita-krishtlindjesh.jpg', kredi=None,
 shkurt=['Një studiues gjeti në aplikacionin Govee Home një dobësi që lejonte kontrollin e çdo pajisjeje të lidhur: drita, ibrikë, ngrohëse, priza.','Sipas burimit, preken 14,7 milionë klientë dhe 37 milionë pajisje. Kompania e ka rregulluar dobësinë dhe thotë se nuk ka prova që hacker-at ta kenë përdorur.','Para se të ndizni dritat e festave, përditësoni aplikacionin dhe hiqni llogaritë e ndarjet që nuk i njihni.'], etiketa='DOBËSI', shtegu='Dobësi dhe përditësime',
 data_iso='2026-12-18', data_burimit='18 dhjetor 2026', publikuar='26 dhjetor 2026',
 titulli='Dritat «smart» të Krishtlindjeve: një dobësi te Govee mund t\'u jepte hacker-ave kontrollin e shtëpisë',
 titulli_kartes='Dritat Govee të festave: përditësoni aplikacionin dhe kontrolloni kush ka qasje',
 pershkrimi='Një dobësi në aplikacionin Govee Home lejonte kontrollin e dritave, ibrikëve dhe pajisjeve të tjera të 14,7 milionë klientëve. U rregullua, por ja çfarë duhet të kontrolloni.',
 hyrja='Studiuesi <strong>Sammy Azdoufal</strong> gjeti një dobësi në aplikacionin <strong>Govee Home</strong>, me të cilin miliona njerëz drejtojnë dritat e Krishtlindjeve dhe pajisje të tjera të shtëpisë. Me të, hacker-at (<em>mashtruesit online</em>) mund të <strong>kontrollonin çdo pajisje të lidhur me aplikacionin</strong> dhe të shihnin vendndodhjen e shtëpisë. Dobësia është rregulluar.',
 burimi=dict(emri='Security Affairs', titulli='Christmas Smart Lights Could Have Exposed 14.7 Million Govee Users to Hackers', autori='Pierluigi Paganini', url='https://securityaffairs.com/205905/hacking/christmas-smart-lights-could-have-exposed-14-7-million-govee-users-to-hackers.html',
   tjeter=('Raporti i studiuesit Sammy Azdoufal', 'https://github.com/xn0tsa/make-yourself-at-home')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Studiuesi zbuloi se një çelës i vetëm qasjeje, i fshehur në aplikacionin për Android, mund të hapte <strong>çdo llogari të përdoruesve</strong>. Kështu mund të kontrolloheshin 629 lloje pajisjesh të markës: drita, ibrikë elektrikë, ngrohëse, pastrues ajri, priza «smart» dhe kohëmatës për ujitjen e kopshtit.</p>
<p>Me lejen e një gazetareje, ai shkroi me dritat në oborrin e saj «I See You» (<em>Të shoh</em>), fiku dritat, ndezi ujitjen e kopshtit dhe ndezi një ibrik bosh. Gjeti edhe vendndodhjen e saktë të shtëpisë së saj, sepse aplikacioni e ruan për të llogaritur lindjen dhe perëndimin e diellit.</p>
<p>Sipas studiuesit, kompania e rregulloi problemin kryesor më 5 nëntor dhe rregullimi u verifikua më 15 nëntor. Kompania thotë se nuk ka prova që hacker-at e kanë përdorur dobësinë para rregullimit.</p>

<h2>Kë prek</h2>
<p>Sipas burimit, ishin të rrezikuar <strong>14,7 milionë klientë dhe 37 milionë pajisje</strong> në të gjithë botën. Por studiuesi kujton se rregullimi nuk zhbën ndryshimet që dikush mund të ketë bërë më parë në llogarinë tuaj.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> një pajisje «smart» që ngroh, si ibriku ose ngrohësja, nuk duhet lënë në prizë dhe e lidhur me internetin kur nuk është askush në shtëpi.</p>
''',
 veprimi=['Përditësoni aplikacionin Govee Home.', 'Hapni cilësimet e ndarjes për çdo pajisje dhe hiqni llogaritë që nuk i njihni.', 'Fshini automatizimet dhe skenat që nuk i keni krijuar ju.', 'Shkëputni asistentët zanorë që nuk i përdorni më.', 'Studiuesi këshillon dhjetë minuta kontroll para se të lidhni dekorimet e festave.'],
),
dict(
 slug='papercut-dobesi-te-shfrytezuara-serverat-e-printimit', foto='papercut-serverat-printimit.jpg', kredi=None,
 shkurt=['PaperCut paralajmëron se hacker-at po përdorin disa dobësi ende pa rregullim në serverat e saj që shihen nga interneti.','Rregullimi vjen më 29 dhjetor, në orën 00:00 sipas orës së Shqipërisë, me versionet 26.0.8 dhe 25.0.15.','Deri atëherë, kompania këshillon që serverat të hiqen nga interneti dhe të kontrollohen për shenja ndërhyrjeje.'], etiketa='DOBËSI', shtegu='Dobësi dhe përditësime',
 data_iso='2026-12-24', data_burimit='24 dhjetor 2026', publikuar='26 dhjetor 2026',
 titulli='PaperCut: hacker-at po sulmojnë serverat e printimit para se të dalë rregullimi',
 titulli_kartes='Bizneset me PaperCut: hiqeni serverin nga interneti deri më 29 dhjetor',
 pershkrimi='PaperCut paralajmëron për sulme aktive ndaj serverave PaperCut NG/MF që shihen nga interneti. Rregullimi del më 29 dhjetor, sipas orës së Shqipërisë. Ja çfarë duhet të bëjnë bizneset deri atëherë.',
 hyrja='Kompania <strong>PaperCut</strong> paralajmëron se hacker-at (<em>mashtruesit online</em>) po shfrytëzojnë <strong>disa dobësi ende pa rregullim</strong> në programet e saj <strong>PaperCut NG/MF</strong>. Rrezikohen serverat që mund të arrihen nga interneti. Rregullimi del vetëm më 29 dhjetor, sipas orës së Shqipërisë.',
 burimi=dict(emri='The Hacker News', titulli='PaperCut Warns of Active Exploitation of Multiple Unpatched Flaws in Internet-Facing NG/MF Servers', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html',
   tjeter=('PaperCut: njoftimi zyrtar për përditësimin', 'https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Më 24 dhjetor, kompania njoftoi se di për <strong>sulme të synuara ndaj serverave që mund të arrihen nga interneti</strong>. Sipas kompanisë, sulmet janë ndërtuar me ndihmën e inteligjencës artificiale dhe kalojnë nëpër disa hapa. Kompania mendon se koha është zgjedhur qëllimisht, kur shumë punonjës janë me pushime për festat. Numrat e dobësive do të publikohen bashkë me përditësimin.</p>
<p>Përditësimi me versionet <strong>26.0.8 dhe 25.0.15</strong> del më <strong>28 dhjetor 2026, në orën 23:00 UTC</strong>, pra më 29 dhjetor, ora 00:00 sipas orës së Shqipërisë. Versionet 26.0.7 dhe 25.0.14 nuk mjaftojnë. Për versionin 24 e më të vjetra nuk do të ketë rregullim të veçantë: duhet kaluar fillimisht te versioni 26.</p>

<h2>Kë prek</h2>
<p>Preken vetëm PaperCut NG/MF. Nuk preken shërbimet e tjera të kompanisë: Hive, Pocket, Mobility Print dhe Print Deploy. Sipas kompanisë, nuk mjafton të mos përdorni një funksion të caktuar, dhe as të fshehni adresën ose të ndryshoni portën e serverit.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> nëse biznesi juaj përdor PaperCut NG/MF dhe serveri mund të hapet nga interneti, mos prisni përditësimin. Bllokojeni qasjen nga interneti sot.</p>
''',
 veprimi=['Pyesni personin ose kompaninë që ju mirëmban kompjuterët nëse përdorni PaperCut NG/MF.', 'Nëse serveri mund të hapet nga interneti, bllokoni çdo qasje nga jashtë, edhe përmes reverse proxy, derisa të instaloni përditësimin.', 'Kontrolloni për llogari administratori që nuk i njihni, skedarë të panjohur ose rinisje të pashpjegueshme të shërbimit.', 'Më 29 dhjetor instaloni versionin 26.0.8 ose 25.0.15 sa më shpejt.'],
),
dict(
 slug='ftesa-krishtlindjesh-false-screenconnect', foto='ftesa-krishtlindjesh-screenconnect.jpg', kredi=None,
 shkurt=['Email-e me ftesa për festa, darka Krishtlindjesh dhe takime me miq ju kërkojnë të «shihni kartolinën» ose të «konfirmoni pjesëmarrjen».','Butoni nuk hap asnjë ftesë: shkarkon ScreenConnect, që i lejon hacker-at të hyjnë në kompjuterin tuaj.','Asnjë ftesë apo kartolinë nuk kërkon të instaloni një program. Nëse ju kërkohet, mbylleni.'], etiketa='MASHTRIM', shtegu='Mashtrime',
 data_iso='2026-12-21', data_burimit='21 dhjetor 2026', publikuar='25 dhjetor 2026',
 titulli='Ftesa false për Krishtlindje u japin hacker-ave kontrollin e kompjuterit tuaj',
 titulli_kartes='Kujdes nga ftesat e festave që kërkojnë të instaloni diçka',
 pershkrimi='Email-e me ftesa për festa dhe darka Krishtlindjesh instalojnë ScreenConnect, një program për ndihmë nga larg, që u jep hacker-ave qasje në kompjuter. Ja si i dalloni.',
 hyrja='Studiuesit e kompanisë <strong>Sublime Security</strong> kanë gjetur email-e me <strong>ftesa false për festa kompanie, darka Krishtlindjesh dhe takime me miq</strong>. Ato duken si kartolina festive, me Santa Klausin dhe me një buton «shikoni kartolinën». Por butoni nuk hap asnjë ftesë: <strong>shkarkon një program që u jep hacker-ave (<em>mashtruesve online</em>) kontrollin e kompjuterit tuaj</strong>.',
 burimi=dict(emri='Security Affairs', titulli='Fake Christmas invitations used to install remote control software ScreenConnect', autori='Pierluigi Paganini', url='https://securityaffairs.com/206082/security/fake-christmas-invitations-used-to-install-remote-control-software-screenconnect.html',
   tjeter=('Sublime Security: raporti origjinal i studiuesve', 'https://sublime.security/blog/deck-the-halls-with-boughs-of-rmms-fake-holiday-invitations-deliver-remote-access/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Që nga fundi i nëntorit 2026, studiuesit kanë parë email-e që njoftojnë festa kompanie, darka Krishtlindjesh ose takime me miq. Disa imitojnë Paperless Post, deri edhe te teksti i sigurisë në fund të mesazhit. Shumë prej tyre vijnë nga kuti email-i të vërteta, disa nga adresa kompanish, ndaj studiuesit mendojnë se ato llogari janë marrë nga hacker-at.</p>
<p>Kur klikoni për të parë kartolinën ose për të konfirmuar pjesëmarrjen, faqja thotë se kartolina hapet «vetëm në kompjuter me Windows» dhe shkarkon skedarin <strong>ScreenConnect.ClientSetup.exe</strong>. Programi vjen nga kompania ConnectWise dhe vetë nuk është i dëmshëm. Skedari ka nënshkrimin digjital të prodhuesit, prandaj antivirusi shpesh nuk e ndalon.</p>
<p>Pasi e instaloni dhe e miratoni, programi lidhet me llogarinë e hacker-ave. Ata mund të hapin një seancë në kompjuterin tuaj, të shohin ekranin dhe të punojnë në të sikur të ishin ulur para tij.</p>

<h2>Kë prek</h2>
<p>Burimi nuk përmend vende apo sektorë të caktuar: ftesat i dërgohen kujtdo, duke përdorur festat si pretekst. Rrezikohen sidomos përdoruesit e Windows, si në shtëpi ashtu edhe në zyrë.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> një ftesë ose kartolinë që kërkon të shkarkoni dhe të instaloni një program nuk është ftesë. Edhe kur vjen nga adresa e një miku ose e një kolegu, telefonojeni dhe pyeteni.</p>
''',
 veprimi=['Mos instaloni kurrë programe për të parë një ftesë, kartolinë ose dokument.', 'Nëse ftesa vjen nga dikush që njihni, konfirmojeni me telefon ose me një mesazh të veçantë, jo duke iu përgjigjur email-it.', 'Nëse e keni instaluar tashmë, shkëputeni kompjuterin nga interneti, çinstaloni ScreenConnect dhe ndryshoni fjalëkalimet nga një pajisje tjetër.', 'Bizneset që nuk përdorin ScreenConnect le të kontrollojnë nëse është instaluar diku në kompjuterët e tyre.'],
),
dict(
 slug='kfc-japan-rrjedhje-te-dhenash', foto='kfc-japan-rrjedhje.jpg', kredi=None,
 shkurt=['KFC Japan njofton se dikush hyri më 18 dhjetor në një shërbim të jashtëm që kompania përdor për analizën e të dhënave, dhe nxori të dhëna të klientëve.','Mund të jenë prekur deri në 17,45 milionë anëtarë të aplikacionit: emri, numri i telefonit, data e lindjes, për disa edhe email-i dhe numrat e kartave të parapaguara me PIN-in e tyre.','Pas rrjedhjeve të tilla vijnë telefonata, SMS dhe email-e false. Asnjë kompani nuk ju kërkon PIN-in, fjalëkalimin ose kartën me telefon a me mesazh.'], etiketa='RRJEDHJE', shtegu='Rrjedhje të dhënash',
 data_iso='2026-12-24', data_burimit='24 dhjetor 2026', publikuar='25 dhjetor 2026',
 titulli='Rrjedhje te KFC Japan: mund të jenë prekur të dhënat e 17,45 milionë anëtarëve të aplikacionit',
 titulli_kartes='KFC Japan: 17,45 milionë anëtarë nën hetim pas një rrjedhjeje',
 pershkrimi='KFC Japan njofton se dikush hyri në një shërbim të jashtëm analize dhe nxori të dhëna klientësh. Ja çfarë mund të jetë marrë dhe si t\'i dalloni mashtrimet që vijnë pas.',
 hyrja='<strong>KFC Japan</strong> njofton se më <strong>18 dhjetor 2026</strong> dikush hyri pa leje në një shërbim në cloud (<em>shërbim në internet, në serverët e një kompanie tjetër</em>) që një furnitor i saj përdor për analizën e të dhënave. Kompania po heton nëse janë prekur të dhënat e deri në <strong>17,45 milionë anëtarëve</strong> të aplikacionit. Ky lajm vjen nga Japonia, por mësimi vlen kudo: pas çdo rrjedhjeje vijnë mesazhet e rreme.',
 burimi=dict(emri='Security Affairs', titulli='KFC Japan Data Breach May Expose Personal Information of 17.45 Million Users', autori='Pierluigi Paganini', url='https://securityaffairs.com/206366/uncategorized/kfc-japan-data-breach-may-expose-personal-information-of-17-45-million-users.html',
   tjeter=('KFC Japan: njoftimi zyrtar (japonisht)', 'https://japan.kfc.co.jp/news_release/8208')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Hyrja ndodhi më 18 dhjetor, te një shërbim analize i një furnitori të jashtëm, jo te sistemet e vetë KFC-së. Të nesërmen kompania zbuloi se ishin nxjerrë të dhëna klientësh. KFC Japan e mbylli rrugën e hyrjes bashkë me kompaninë e cloud-it, pezulloi disa funksione të kartave të saj të parapaguara për shkak të rrezikut të mashtrimit dhe njoftoi autoritetin japonez për mbrojtjen e të dhënave personale.</p>
<p>Mund të jenë marrë:</p>
<ul>
<li>numri i anëtarësisë, emri, numri i telefonit dhe data e lindjes;</li>
<li>për disa klientë, adresa e email-it;</li>
<li>numrat e kartave të parapaguara të KFC-së dhe PIN-et e tyre;</li>
<li>identifikuesit e llogarive të lidhura me shërbime të tjera, si Ponta dhe V Member.</li>
</ul>
<p>Sipas kompanisë, të dhënat e kartave bankare nuk janë prekur, sepse KFC nuk i ruan. Aplikacioni hyn me kod në email dhe nuk ruan fjalëkalime.</p>

<h2>Kë prek</h2>
<p>Deri në 17,45 milionë anëtarë të aplikacionit të KFC-së në Japoni. Ky është numri që po hetohet, jo numri i konfirmuar i të prekurve. Shqiptarët që jetojnë ose kanë qenë në Japoni dhe e kanë përdorur aplikacionin le të tregohen të kujdesshëm.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> me emrin, telefonin dhe datën e lindjes tuaj, një mesazh mashtrimi duket shumë më i besueshëm. Nëse dikush ju telefonon «nga KFC» ose nga çdo kompani tjetër dhe ju kërkon PIN-in, fjalëkalimin ose kartën, mbylleni.</p>
''',
 veprimi=['Mos jepni kurrë PIN-in, fjalëkalimin ose të dhënat e kartës me telefon, SMS ose email, kushdo qoftë ai që ju i kërkon.', 'Mos hapni lidhje dhe attachment-e (<em>bashkëngjitje</em>) në mesazhe që flasin për rrjedhjen ose për «rimbursim».', 'Nëse përdorni aplikacionin, kontrolloni kartën e parapaguar dhe llogaritë e lidhura për lëvizje që nuk i njihni.', 'Nëse shihni diçka të dyshimtë, kontaktoni kompaninë vetë, nga aplikacioni ose nga faqja zyrtare.'],
),
dict(
 slug='darksword-faqe-lajmesh-iphone', foto='darksword-faqe-lajmesh.jpg', kredi=None,
 shkurt=['Hacker-at fshehën kod të dëmshëm në nëntë faqe lajmesh në Emiratet e Bashkuara Arabe, Turqi, Argjentinë, Venezuelë, Nigeri dhe Gjeorgji, mes tyre Khaleej Times.','Mjaftonte të hapje faqen në Safari me një iPhone me iOS 18.7.2 ose më të vjetër: pa asnjë klikim, programi merrte fjalëkalimet, mesazhet, fotot e fshehura dhe portofolat kripto.','Apple i ka rregulluar këto dobësi. Përditësoni iPhone-in në versionin më të ri dhe ndizni përditësimet automatike.'], etiketa='IPHONE', shtegu='iPhone',
 data_iso='2026-12-23', data_burimit='23 dhjetor 2026', publikuar='24 dhjetor 2026',
 titulli='Faqe lajmesh të infektuara vidhnin fjalëkalimet dhe mesazhet e iPhone-ëve të papërditësuar',
 titulli_kartes='Mjaftonte të lexoje lajmet: sulm ndaj iPhone-ëve të vjetër',
 pershkrimi='Hacker-at fshehën kodin DarkSword në nëntë faqe lajmesh. Në iPhone-ët me iOS të vjetër, vetëm hapja e faqes mjaftonte për t\'u vjedhur fjalëkalimet, mesazhet dhe portofolat kripto. Ja si mbroheni.',
 hyrja='Studiuesit e kompanisë <strong>iVerify</strong> zbuluan se hacker-at (<em>mashtruesit online</em>) kishin fshehur kod të dëmshëm në <strong>nëntë faqe lajmesh</strong> në gjashtë vende. Kush i hapte këto faqe me <strong>Safari në një iPhone me iOS 18.7.2 ose më të vjetër</strong>, mund të humbiste fjalëkalimet, mesazhet dhe portofolat kripto, <strong>pa klikuar asgjë</strong>. Apple i ka rregulluar dobësitë, ndaj mbrojtja është e thjeshtë: përditësimi.',
 burimi=dict(emri='The Hacker News', titulli='Hackers Deploy DarkSword on News Sites to Steal iPhone Passwords, Messages and Crypto Wallets', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/hackers-deploy-darksword-on-news-sites.html',
   tjeter=('iVerify: raporti origjinal i studiuesve', 'https://www.iverify.com/blog/ios-exploit-kits-global-news-sites')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Hacker-at futën një dritare të padukshme në faqet e nëntë mediave në Emiratet e Bashkuara Arabe, Turqi, Argjentinë, Venezuelë, Nigeri dhe Gjeorgji. Te Khaleej Times, të gjithë 37 skedarët JavaScript (<em>kodi që i bën faqet interaktive</em>) të faqes e mbanin këtë dritare nga 28 nëntori deri më 10 dhjetor 2026. Te tetë faqet e tjera kodi u pa për herë të parë nga 2 deri më 7 dhjetor. Më 12 dhjetor ai ishte hequr nga të gjitha faqet.</p>
<p>Dritarja kontrollonte versionin e iPhone-it të vizitorit. Telefonave me iOS 18.4 deri në 18.7.2 u dërgonte <strong>DarkSword</strong>, një exploit chain (<em>varg sulmesh që shfrytëzojnë disa dobësi njëra pas tjetrës</em>), që më parë ishte parë në sulme spiunazhi. Telefonave me iOS 13 deri në 17.2.1 u dërgonte një tjetër, të quajtur <strong>Coruna</strong>. iPhone-ët me iOS 26 ose më të ri nuk merrnin asgjë.</p>
<p>Programi që instalohej merrte, ndër të tjera:</p>
<ul>
<li>fjalëkalimet e ruajtura në iCloud Keychain (<em>vendin ku iPhone ruan fjalëkalimet</em>) dhe fjalëkalimet e Wi-Fi;</li>
<li>mesazhet e SMS, iMessage, WhatsApp dhe Telegram, email-et, shënimet, kontaktet dhe listën e telefonatave;</li>
<li>vendndodhjet, historinë e Safari-t, skedarët në iCloud Drive dhe fotot e fshehura;</li>
<li>të dhënat e portofolave të kriptomonedhave.</li>
</ul>

<h2>Kë prek</h2>
<p>Rrezikohen vetëm iPhone-ët me versione të vjetra të iOS që i hapnin këto faqe me Safari. Sipas burimit, të gjitha infektimet e zbuluara deri tani kanë qenë në iOS 18.7.2 ose më të vjetër. Në Chrome dhe brenda aplikacioneve si Facebook e Instagram sulmi nuk mbaronte, por faqja i kërkonte vizitorit ta hapte në Safari. Faqet e përmendura nuk janë shqiptare, por e njëjta mënyrë mund të përdoret në çdo faqe.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> nëse një faqe ju shkruan «kjo faqe funksionon më mirë në Safari» dhe ju kërkon ta rihapni, mos e bëni. Faqet e zakonshme nuk kanë nevojë për këtë.</p>
''',
 veprimi=['Hapni Settings (<em>Cilësimet</em>) › General (<em>Të përgjithshme</em>) › Software Update (<em>Përditësimi i programit</em>) dhe instaloni versionin më të ri të iOS.', 'Ndizni Automatic Updates (<em>përditësimet automatike</em>), që telefoni të përditësohet vetë.', 'Nëse iPhone-i juaj nuk merr më përditësime, mos e përdorni për bankën, portofolat kripto ose email-in e punës.', 'Gazetarët, aktivistët dhe kushdo që mund të jetë objektiv i veçantë le të ndezin Lockdown Mode (<em>Modaliteti i bllokimit</em>) te Settings (<em>Cilësimet</em>) › Privacy &amp; Security (<em>Privatësia dhe siguria</em>).', 'Ndihmoni prindërit dhe të afërmit e moshuar të përditësojnë telefonin.'],
),
dict(
 slug='whatsapp-kodim-post-kuantik-bisedat', foto='whatsapp-post-kuantike.jpg', kredi=None,
 shkurt=['WhatsApp ka nisur të shtojë mbrojtjen post-kuantike (<em>kodim që i reziston edhe kompjuterëve kuantikë të së ardhmes</em>) te bisedat një me një, në telefon dhe në web.','Ndryshimi bëhet automatikisht: nuk ka asnjë cilësim për të ndezur. Pjesë të tjera të shërbimit vijnë në gjysmën e parë të 2027-s.','Qëllimi: që mesazhet që dikush mund t\'i ruajë sot, të mos lexohen dot pas disa vitesh me kompjuterë më të fuqishëm.'], etiketa='WHATSAPP', shtegu='WhatsApp',
 data_iso='2026-12-23', data_burimit='23 dhjetor 2026', publikuar='24 dhjetor 2026',
 titulli='WhatsApp nis mbrojtjen post-kuantike për bisedat një me një',
 titulli_kartes='WhatsApp forcon kodimin e bisedave për të ardhmen',
 pershkrimi='Meta njoftoi se WhatsApp ka nisur të shtojë mbrojtje post-kuantike te kodimi end-to-end i bisedave një me një. Ja çfarë do të thotë për ju.',
 hyrja='Meta njoftoi se <strong>WhatsApp</strong> ka nisur të shtojë <strong>mbrojtjen post-kuantike</strong> (<em>kodim që i reziston edhe kompjuterëve kuantikë të së ardhmes</em>) te end-to-end encryption (<em>kodimi nga skaji në skaj</em>) i bisedave një me një, në telefon dhe në web. Ky është një lajm i mirë: ju nuk keni nevojë të bëni asgjë.',
 burimi=dict(emri='The Hacker News', titulli='WhatsApp Begins Rolling Out Hybrid Post-Quantum Encryption for One-on-One Chats', autori='Swati Khandelwal', url='https://thehackernews.com/2026/12/whatsapp-begins-rolling-out-hybrid-post.html',
   tjeter=('Meta Engineering: migrimi drejt kriptografisë post-kuantike', 'https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Që nga prilli 2016, mesazhet në WhatsApp janë të koduara end-to-end (<em>nga skaji në skaj</em>): vetëm ju dhe personi me të cilin flisni mund t\'i lexoni. Tani Meta po i shton këtij kodimi një shtresë të dytë, «hibride», që është ndërtuar për t\'u rezistuar edhe kompjuterëve kuantikë.</p>
<ul>
<li><strong>Tani:</strong> bisedat një me një, në telefon dhe në web.</li>
<li><strong>Më vonë:</strong> sipas Meta, pjesë të tjera të shërbimit dhe platforma të tjera vijnë në gjysmën e parë të 2027-s.</li>
<li><strong>Për ju:</strong> nuk ka asnjë cilësim për të ndezur. Meta nuk ka thënë ende sa biseda e kanë marrë tashmë këtë mbrojtje, as si mund ta kontrolloni për një bisedë të caktuar.</li>
</ul>

<h2>Pse ka rëndësi</h2>
<p>Ekspertët paralajmërojnë për rrezikun «harvest now, decrypt later» (<em>mblidh tani, zbërtheje më vonë</em>): dikush mund t\'i ruajë sot mesazhet e koduara dhe t\'i zbërthejë pas disa vitesh, kur kompjuterët kuantikë të jenë mjaft të fuqishëm. Mbrojtja e re synon që kjo të mos ndodhë. Meta thotë se do ta përfundojë kalimin në kriptografinë post-kuantike në të gjitha shërbimet e saj deri në fund të 2027-s.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> kodimi mbron mesazhet gjatë rrugës, por jo telefonin tuaj. Nëse dikush merr llogarinë tuaj me një kod verifikimi të vjedhur, ai i lexon mesazhet njësoj si ju.</p>
''',
 veprimi=['Mbani WhatsApp-in të përditësuar nga Google Play ose App Store.', 'Ndizni Two-step verification (<em>verifikimin me dy hapa</em>) te Settings (<em>Cilësimet</em>) › Account (<em>Llogaria</em>).', 'Mos ia jepni askujt kodin me gjashtë shifra që ju vjen me SMS nga WhatsApp, edhe nëse jua kërkon një «mik».', 'Vendosni një kod ose gjurmë gishti për të hapur telefonin.'],
),
dict(
 slug='demon-cookies-phishing-microsoft-365-mfa', foto='demon-cookies-microsoft365.jpg', kredi=None,
 shkurt=['Një kit i ri phishing (<em>mjet për vjedhje të dhënash me faqe false</em>), i quajtur Demon Cookies, merr llogaritë e Microsoft 365 edhe kur ato kanë MFA (<em>verifikim me shumë hapa</em>).','Mashtrimi nis me një email false «Adobe Sign» për një marrëveshje financimi dhe të çon te një faqe hyrjeje që duket si e Microsoft-it.','Për bizneset: kontrolloni gjithmonë adresën e faqes para se të vendosni fjalëkalimin, dhe kaloni te passkeys (<em>çelësat pa fjalëkalim</em>) aty ku mundeni.'], etiketa='PHISHING', shtegu='Bizneset',
 data_iso='2026-12-22', data_burimit='22 dhjetor 2026', publikuar='23 dhjetor 2026',
 titulli='Demon Cookies: kit i ri phishing merr llogaritë e Microsoft 365 edhe me verifikim me shumë hapa',
 titulli_kartes='Email false «Adobe Sign» që merr llogarinë e Microsoft 365',
 pershkrimi='Kompania ZeroBEC zbuloi Demon Cookies, një kit phishing që merr llogaritë e Microsoft 365 edhe kur kanë MFA. Ja si duket emaili dhe si mbrohet biznesi juaj.',
 hyrja='Kompania e sigurisë së emailit <strong>ZeroBEC</strong> ka zbuluar një kit të ri phishing (<em>mjet për vjedhje të dhënash me faqe false</em>) të quajtur <strong>Demon Cookies</strong>. Sipas saj, hacker-at (<em>mashtruesit online</em>) e përdorin për të marrë llogaritë e <strong>Microsoft 365</strong>, pra email-in, dokumentet dhe kalendarin e punës, <strong>edhe kur llogaria ka MFA</strong> (<em>verifikim me shumë hapa</em>). Ky është lajm i rëndësishëm për çdo biznes të vogël që punon me Outlook ose Teams.',
 burimi=dict(emri='The Hacker News', titulli='New Demon Cookies Phishing Kit Enables Microsoft 365 Account Takeover Despite MFA', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/new-demon-cookies-phishing-kit-enables.html', tjeter=None),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>ZeroBEC e vuri re fushatën më 11 dhjetor 2026. Gjithçka nis me një email që duket si kërkesë për nënshkrim nga <strong>Adobe Sign</strong>: një PDF për një «marrëveshje financimi» dhe një ftesë në kalendar për një «kujtesë pagese». Si te dokumenti, si te butoni për t\'u futur në takim, lidhja të çon te e njëjta faqe false.</p>
<ul>
<li>Fillimisht shfaqet një faqe e rreme e Adobe-s, që kërkon adresën e email-it dhe një «kod verifikimi» me nëntë shifra. Ky kod nuk vjen nga Microsoft: e krijon vetë faqja false, që gjithçka të duket më e besueshme.</li>
<li>Pastaj shfletuesi të çon te një faqe që duket si hyrja në Microsoft 365, por që ndodhet në një adresë krejt tjetër.</li>
<li>Ky lloj kiti quhet adversary-in-the-middle (<em>sulmuesi në mes</em>): faqja false qëndron mes jush dhe Microsoft-it, prandaj edhe kodi i MFA-së që vendosni kalon te hacker-at.</li>
</ul>

<h2>Kë prek</h2>
<p>Objektivi janë llogaritë e punës në Microsoft 365. ZeroBEC gjeti panele kontrolli të këtij kiti në Francë, Turqi, Gjermani, Holandë, Rumani, Spanjë dhe Singapor. Burimi nuk tregon sa llogari janë marrë.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> Microsoft nuk ju kërkon kurrë të vendosni fjalëkalimin pasi keni hapur një dokument të Adobe-s. Nëse një faqe e tillë ju kërkon hyrjen në Microsoft, mbylleni dhe hyni vetë te office.com.</p>
''',
 veprimi=['Para se të vendosni fjalëkalimin, shikoni adresën lart në shfletues: hyrja e vërtetë e Microsoft 365 është te login.microsoftonline.com.', 'Mos hapni dokumente «për nënshkrim» që nuk i prisni. Nëse ju duket i vërtetë, telefononi dërguesin në numrin që e njihni.', 'Aty ku mundeni, kaloni nga kodet me SMS ose në aplikacion te passkeys (<em>çelësat pa fjalëkalim</em>): ato funksionojnë vetëm në faqen e vërtetë dhe janë shumë më të vështira për t\'u mashtruar.', 'Nëse dikush në ekip e vendosi fjalëkalimin në një faqe të tillë, ndryshojeni menjëherë dhe kërkojini personit që menaxhon Microsoft 365 të mbyllë të gjitha seancat e hapura të asaj llogarie.'],
),
dict(
 slug='iphone-ios-27-3-1-dobesi-e-perdorur-ne-sulme', foto='iphone-ios-27-3-1.jpg', kredi=None,
 shkurt=['Apple nxori iOS 27.3.1 për të mbyllur një dobësi që, sipas saj, mund të jetë përdorur në sulme shumë të sofistikuara kundër personave të caktuar.','I njëjti përditësim rregullon edhe një gabim që mund të lejonte dikë në të njëjtin rrjet të përgjonte trafikun, dhe një tjetër që zbulonte adresën IP edhe me Private Relay të ndezur.','Përditësoni sot iPhone-in, iPad-in dhe Mac-un te Settings (<em>Cilësimet</em>) › General (<em>Të përgjithshme</em>) › Software Update (<em>Përditësimi i programit</em>).'], etiketa='PËRDITËSIM', shtegu='iPhone',
 data_iso='2026-12-22', data_burimit='22 dhjetor 2026', publikuar='23 dhjetor 2026',
 titulli='Apple rregullon një dobësi të iPhone-it që mund të jetë përdorur në sulme: përditësoni në iOS 27.3.1',
 titulli_kartes='iOS 27.3.1: përditësim urgjent sigurie për iPhone',
 pershkrimi='Apple nxori iOS 27.3.1 dhe përditësime për iPad, Mac, Apple Watch e Safari. Një nga dobësitë mund të jetë përdorur në sulme ndaj personave të caktuar. Ja çfarë duhet të bëni.',
 hyrja='Apple ka nxjerrë <strong>iOS 27.3.1</strong> dhe përditësime për pothuajse të gjitha pajisjet e saj. Arsyeja kryesore është një dobësi që, sipas Apple, <strong>mund të jetë përdorur në një sulm «jashtëzakonisht të sofistikuar» kundër personave të caktuar</strong>. Shumica e njerëzve nuk janë objektiv i sulmeve të tilla, por mënyra e vetme për t\'u mbrojtur është e njëjtë për të gjithë: përditësimi.',
 burimi=dict(emri='The Hacker News', titulli='Apple Patches iPhone Zero-Day Vulnerability Suspected of Exploitation in Targeted Attacks', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html',
   tjeter=('Apple: njoftimet e sigurisë', 'https://support.apple.com/en-us/100100')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Dobësia kryesore (CVE-2026-145459) ndodhet te pjesa e iPhone-it që merret me kopjet rezervë dhe mund të lejonte ekzekutimin e kodit të hacker-ave (<em>mashtruesve online</em>) përmes një skedari të përgatitur posaçërisht. Apple thotë se është në dijeni të një raporti që kjo dobësi <strong>mund të jetë shfrytëzuar</strong> kundër personave të caktuar në versione të iOS para 27.3. Ajo u raportua, ndër të tjerë, nga Citizen Lab, një grup studiuesish që ndjek programet spiune. Apple nuk ka dhënë hollësi të tjera për sulmet.</p>
<p>I njëjti përditësim rregullon edhe dy gabime të tjera:</p>
<ul>
<li>një gabim në verifikimin e certifikatave, që mund të lejonte dikë në të njëjtin rrjet, p.sh. në një Wi-Fi publik, të përgjonte trafikun;</li>
<li>një gabim në Safari që i lejonte një faqeje të mësonte adresën IP të përdoruesit edhe kur Private Relay (<em>shërbimi i Apple që e fsheh adresën IP</em>) ishte i ndezur.</li>
</ul>

<h2>Kë prek</h2>
<p>Përditësimet janë për iPhone, iPad, Mac, Apple Watch, Apple TV, Vision Pro dhe Safari. Për pajisjet më të vjetra që nuk marrin iOS 27, Apple ka nxjerrë edhe iOS 18.7.13. Agjencia amerikane e sigurisë kibernetike CISA e shtoi dobësinë në listën e dobësive që po shfrytëzohen.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> përditësimet merren vetëm nga Settings (<em>Cilësimet</em>) të telefonit. Mos klikoni lidhje në SMS ose email që ju thonë se «iPhone juaj duhet përditësuar urgjentisht».</p>
''',
 veprimi=['Hapni Settings (<em>Cilësimet</em>) › General (<em>Të përgjithshme</em>) › Software Update (<em>Përditësimi i programit</em>) dhe instaloni iOS 27.3.1, ose iOS 18.7.13 në telefonat më të vjetër.', 'Bëni të njëjtën gjë për iPad-in, Mac-un dhe Apple Watch-in.', 'Ndizni Automatic Updates (<em>përditësimet automatike</em>), që herën tjetër telefoni të përditësohet vetë.', 'Ndihmoni prindërit dhe të afërmit e moshuar ta bëjnë përditësimin: zakonisht ata e shtyjnë më shumë.'],
),
dict(
 slug='auroraex-aplikacion-investimi-i-rreme', foto='auroraex-investim-i-rreme.jpg', kredi=None,
 shkurt=['AuroraEx paraqitej si platformë investimesh në kripto, forex dhe metale të çmuara, por sipas ESET është pjesë e një mashtrimi «pig butchering» (<em>therja e derrit</em>).','Aplikacioni për Android merr kontrollin e plotë të telefonit, ndërsa një «VPN falas» për iPhone vjedh të dhënat e mbi 150 aplikacioneve të portofolave kripto.','Mos instaloni aplikacione investimesh nga lidhje që ju dërgojnë të panjohurit, edhe kur ju premtojnë fitime të mëdha.'], etiketa='MASHTRIM', shtegu='Mashtrime',
 data_iso='2026-12-21', data_burimit='21 dhjetor 2026', publikuar='22 dhjetor 2026',
 titulli='Aplikacion investimesh i rremë merr kontrollin e telefonave Android dhe vjedh portofolat kripto në iPhone',
 titulli_kartes='Investim «i sigurt» që merr telefonin: kujdes me AuroraEx',
 pershkrimi='Kompania e sigurisë ESET zbuloi se AuroraEx, një «platformë investimesh», përhap programe të dëmshme për Android dhe iPhone. Ja si funksionon mashtrimi dhe si mbroheni.',
 hyrja='Studiuesit e kompanisë së sigurisë <strong>ESET</strong> kanë zbuluar se <strong>AuroraEx</strong>, që paraqitej si platformë investimesh në kriptomonedha, forex dhe metale të çmuara, është pjesë e një mashtrimi të njohur si <strong>pig butchering</strong> (<em>therja e derrit</em>). Hacker-at (<em>mashtruesit online</em>) fitojnë besimin e viktimës, e bindin të investojë dhe pastaj nuk e lënë t\'i tërheqë paratë. Këtë herë, sipas ESET, aplikacioni sillte edhe <strong>programe të dëmshme për Android dhe iPhone</strong>.',
 burimi=dict(emri='The Hacker News', titulli='Investment Scam Spreads Android Rooting and iOS Malware Targeting 150+ Crypto Wallet Apps', autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/investment-scam-spreads-android-rooting.html',
   tjeter=('ESET: raporti origjinal i studiuesve', 'https://www.eset.com/blog/en/research/trading-trouble-ghostbroker-roots-android-devices-darkswordbroker-targets-ios/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>AuroraEx funksiononte të paktën që nga maji 2025, dhe regjistrimi bëhej vetëm me kod ftese. Në fund të tetorit 2026, platforma e mbylli versionin në web, duke përmendur «shqetësime për sigurinë e fondeve», dhe i shtyu përdoruesit të instalonin aplikacionin. Sipas ESET, pikërisht aty ishte kurthi.</p>
<ul>
<li><strong>Në Android</strong>, programi GhostBroker përdor dobësi të sistemit për të marrë root (<em>kontroll të plotë mbi telefonin</em>). Pastaj shikon ekranin drejtpërdrejt dhe mund të prekë, të rrëshqasë dhe të shkruajë në telefon nga larg, sikur të ishte vetë hacker-i në dorë me të.</li>
<li><strong>Në iPhone</strong>, programi DarkSwordBroker paraqitet si një VPN falas me emrin «AuraTunnel». Ai mbledh keychain-in (<em>vendin ku iPhone ruan fjalëkalimet</em>), shënimet në Notes dhe të dhënat e mbi 150 aplikacioneve të portofolave kripto, si Trust Wallet, MetaMask dhe Coinbase, dhe ia dërgon një serveri të jashtëm.</li>
</ul>

<h2>Kë prek</h2>
<p>Sipas ESET, ndërfaqja në gjuhën kineze tregon se objektivi kryesor janë përdoruesit që flasin kinezisht. Sa njerëz janë prekur nuk dihet. Por mënyra, pra një «mik» ose «këshilltar» online që ju fton të investoni në një aplikacion të veçantë, përdoret kudo në botë.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> një platformë që ju tregon fitime të mëdha, por nuk ju lë të tërhiqni paratë ose ju kërkon «tarifa» për t\'i tërhequr, është mashtrim. Mos dërgoni më asnjë para.</p>
''',
 veprimi=['Mos instaloni aplikacione investimesh nga lidhje që ju dërgojnë të panjohurit në rrjete sociale, aplikacione njohjesh ose mesazhe.', 'Kur dikush që e keni njohur online fillon t\'ju flasë për investime «të sigurta», ndaluni: kjo është shenja klasike e pig butchering (<em>therjes së derrit</em>).', 'Shkarkoni aplikacione vetëm nga Google Play dhe App Store, dhe mbani telefonin të përditësuar.', 'Nëse keni instaluar AuroraEx ose «AuraTunnel», hiqini, dhe nga një pajisje tjetër ndryshoni fjalëkalimet. Nëse keni portofol kripto në atë telefon, kaloni fondet në një portofol të ri.', 'Nëse keni humbur para, raportojeni në polici dhe mos u besoni atyre që premtojnë t\'jua «kthejnë» paratë me pagesë.'],
),
dict(
 slug='konami-style-rrjedhje-te-dhenash', foto='konami-style-rrjedhje.jpg', kredi=None,
 shkurt=['Hacker-at hynë më 16 dhjetor në Konami Style, dyqanin online japonez të kompanisë së lojërave Konami.','Mund të jenë prekur të dhënat e deri në rreth 2,24 milionë klientëve të regjistruar që nga viti 2003: emri, datëlindja, telefoni, adresa, email-i dhe ID-ja e hyrjes.','Fjalëkalimet dhe kartat e kreditit nuk u prekën, sipas Konami. Rreziku kryesor tani janë mesazhet dhe telefonatat e rreme «nga Konami».'], etiketa='RRJEDHJE', shtegu='Rrjedhje të dhënash',
 data_iso='2026-12-21', data_burimit='21 dhjetor 2026', publikuar='22 dhjetor 2026',
 titulli='Konami: hacker-at morën të dhënat e deri në 2,24 milionë klientëve të dyqanit online',
 titulli_kartes='Rrjedhje te dyqani online i Konami: 2,24 milionë llogari',
 pershkrimi='Kompania e lojërave Konami thotë se një sulm në dyqanin e saj online Konami Style mund të ketë nxjerrë të dhënat e deri në 2,24 milionë klientëve. Ja çfarë u mor dhe si të ruheni nga mashtrimet që pasojnë.',
 hyrja='<strong>Konami</strong>, kompania japoneze e lojërave video, njofton se hacker-at (<em>mashtruesit online</em>) hynë më <strong>16 dhjetor</strong> në <strong>Konami Style</strong>, dyqanin e saj online. Mund të jenë prekur të dhënat e deri në rreth <strong>2,24 milionë klientëve</strong> që janë regjistruar që nga 24 korriku 2003. Sipas kompanisë, <strong>fjalëkalimet dhe kartat e kreditit nuk u prekën</strong>.',
 burimi=dict(emri='Help Net Security', titulli='Konami data breach may have exposed up to 2.24 million accounts dating back to 2003', autori='Sinisa Markovic', url='https://www.helpnetsecurity.com/2026/12/21/konami-data-breach-2-24-million-accounts/',
   tjeter=('Konami: njoftimi zyrtar, në japonisht', 'https://www.konami.com/games/corporate/ja/news/notice/20261217/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Sapo e zbuloi sulmin, Konami e mbylli dyqanin për qasje nga jashtë dhe e nxori offline (<em>jashtë linje</em>) për mirëmbajtje urgjente. Më 17 dhjetor e njoftoi autoritetin japonez për mbrojtjen e të dhënave personale. Si hynë hacker-at nuk është bërë ende publike, dhe hetimi vazhdon.</p>
<p>Sipas Help Net Security, mund të jenë prekur:</p>
<ul>
<li><strong>të dhënat e regjistrimit:</strong> emri, datëlindja, numri i telefonit, adresa, email-i dhe ID-ja e hyrjes;</li>
<li><strong>historiku i blerjeve:</strong> produktet, shumat dhe datat;</li>
<li>deri në rreth <strong>6 milionë të dhëna dërgesash</strong> (emra, telefona, adresa), të numëruara për çdo blerje, ndaj mund të mbivendosen me llogaritë;</li>
<li>një pjesë e <strong>kodeve digjitale të lojërave</strong> që ishin shitur tashmë.</li>
</ul>
<p>Fjalëkalimet e hyrjes nuk ishin pjesë e të dhënave të marra, dhe Konami thotë se nuk rrodhi asnjë e dhënë karte krediti.</p>

<h2>Kë prek</h2>
<p>Klientët e regjistruar në Konami Style, dyqanin online japonez të kompanisë, nga viti 2003 deri në ditën e sulmit. Konami do t\'u shkruajë me email të prekurve, kur të qartësohet shtrirja e rrjedhjes.</p>
<p>Edhe pa fjalëkalime dhe karta, këto të dhëna janë të vlefshme për hacker-at. Me emrin, adresën dhe blerjet tuaja të vërteta, një mesazh i rremë duket shumë më i besueshëm.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> pas çdo rrjedhjeje të dhënash vijnë mesazhet e rreme. Konami vetë i paralajmëron klientët të mos hapin lidhje, të mos u përgjigjen mesazheve dhe të mos japin të dhëna personale në telefonata, email-e ose SMS që thonë se vijnë nga kompania.</p>
''',
 veprimi=['Nëse keni blerë ndonjëherë në Konami Style, prisni email-in zyrtar të Konami dhe mos klikoni lidhje në mesazhe të tjera që flasin për këtë rrjedhje.', 'Mos u besoni mesazheve që përmendin blerjet tuaja të vërteta: këto të dhëna mund t\'i kenë tashmë edhe hacker-at.', 'Nëse jeni pyetur për «verifikim llogarie» ose «rimbursim», hyni vetë në faqen zyrtare duke e shkruar adresën, jo nga lidhja.', 'Edhe pse fjalëkalimet nuk u prekën, ndryshojeni fjalëkalimin nëse e përdorni të njëjtin edhe diku tjetër, dhe aktivizoni verifikimin me dy hapa aty ku mundeni.'],
),
dict(
 slug='gpuscope-skedat-e-shfletuesit', foto='gpuscope-skedat-shfletuesi.jpg', kredi=None,
 shkurt=['Studiues në Gjermani treguan se një faqe e hapur në një skedë mund të marrë vesh cilën faqe ose cilin video shikoni në një skedë tjetër.','Sulmi, GPUScope, mat sa shpejt punon karta grafike (GPU) që ndajnë të gjitha skedat. Funksionon në Chrome, Safari dhe Firefox, dhe VPN-ja nuk ndihmon.','Është studim: burimi nuk thotë që po përdoret nga hacker-at. Deri në një rregullim, mbyllni skedat që nuk u besoni.'], etiketa='SHFLETUES', shtegu='Shfletuesit',
 data_iso='2026-12-21', data_burimit='21 dhjetor 2026', publikuar='21 dhjetor 2026',
 titulli='GPUScope: një skedë në shfletues mund të marrë vesh çfarë shikoni në skedën tjetër',
 titulli_kartes='Skedat e shfletuesit mund të «përgjojnë» njëra-tjetrën',
 pershkrimi='Studiuesit kanë treguar se një faqe e dëmshme mund të zbulojë cilën faqe ose cilin video keni hapur në një skedë tjetër, duke matur kartën grafike. Ja çfarë do të thotë dhe si mbroheni.',
 hyrja='Studiues nga Ruhr University Bochum dhe Max Planck Institute for Security and Privacy kanë treguar një sulm të ri të quajtur <strong>GPUScope</strong>. Me të, një faqe e hapur në një skedë të shfletuesit mund të marrë vesh <strong>cilën faqe ose cilin video shikoni në një skedë tjetër</strong>. Funksionon në <strong>Chrome, Safari dhe Firefox</strong>. Për momentin është një studim: burimi nuk përmend raste që po ndodhin realisht.',
 burimi=dict(emri='Help Net Security', titulli='Your browser tabs can spy on each other through the GPU', autori='Mirko Zorz', url='https://www.helpnetsecurity.com/2026/12/21/research-gpu-side-channel-attack/',
   tjeter=('Studimi i plotë i studiuesve (arXiv, në anglisht)', 'https://arxiv.org/pdf/2612.21982')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Të gjitha skedat e shfletuesit ndajnë të njëjtën GPU (<em>kartë grafike</em>). GPUScope i jep kartës grafike punë të vogla dhe mat sa kohë i duhen. Kur një skedë tjetër është e zënë, për shembull me një video, punët vonohen, dhe çdo faqe ose video lë një «gjurmë» pak a shumë të veten. Një program i mësuar me inteligjencë artificiale i dallon këto gjurmë. Ky lloj sulmi quhet side channel (<em>kanal anësor</em>): nuk vjedh të dhënat drejtpërdrejt, por i nxjerr nga shenja indirekte.</p>
<p>Sipas Help Net Security, nga një listë me 100 faqe të njohura, GPUScope e gjeti faqen e hapur afërsisht nëntë herë nga dhjetë, pas vetëm disa sekondash. Një video muzikore të njohur në YouTube e njohu pas rreth gjysmë minute, me rezultate shumë të ndryshme nga një kompjuter te tjetri. Kur ishin hapur disa skeda të tjera, saktësia ra shumë, por mbeti më e mirë se një hamendje e rastit.</p>

<h2>Kë prek</h2>
<p>Përdoruesit e Chrome, Safari dhe Firefox. Faqja e dëmshme mund të vijë, për shembull, përmes një reklame të dëmshme ose të një kodi të huaj në një faqe të zakonshme. VPN-ja nuk ndihmon, sepse rrjedhja ndodh brenda vetë pajisjes. Sulmi ka edhe kufizime: hacker-at (<em>mashtruesit online</em>) duhet ta mësojnë programin paraprakisht në një kompjuter si i juaji, dhe ai njeh vetëm faqe ose video që i ka «parë» më parë.</p>
<p>Google, Mozilla dhe Apple e kanë pranuar rrezikun, por, sipas burimit, kanë vendosur të mos e rregullojnë menjëherë. Studiuesit propozojnë që shfletuesi të kufizojë sa punë mund t\'i japë një faqe kartës grafike dhe, mbi atë kufi, t\'ju kërkojë leje, si për kamerën.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> ky sulm nuk ju merr fjalëkalimet apo paratë. Por mund të zbulojë çfarë po lexoni ose po shikoni. Nëse shikoni diçka të ndjeshme, mos mbani hapur njëkohësisht skeda që nuk u besoni.</p>
''',
 veprimi=['Mbyllni skedat e faqeve që nuk i njihni ose nuk u besoni, sidomos ato që hapen vetë nga reklamat.', 'Kur lexoni diçka të ndjeshme (shëndet, banka, dokumente personale), mbani hapur vetëm atë skedë, ose përdorni një dritare të veçantë të shfletuesit vetëm për to.', 'Mbani shfletuesin të përditësuar, që rregullimet të vijnë sapo të publikohen.', 'Mos instaloni extension-a (<em>shtojca</em>) dhe mos lejoni njoftime nga faqe që nuk i njihni.'],
),
dict(
 slug='vishing-bankat-sms-telefonata', foto='vishing-bankat-sms-telefonata.jpg', kredi=None,
 shkurt=['Hacker-at dërgojnë një SMS si nga banka dhe ju kërkojnë të përgjigjeni YES ose NO. Kush përgjigjet, merr pas pak një telefonatë nga «banka».','Gjatë telefonatës ju çojnë në një faqe false që ju kërkon të dhënat me radhë: fjalëkalimin, kodin 6-shifror, të dhënat e kartës dhe PIN-in.','Banka nuk ju kërkon kurrë në telefon kodin 6-shifror, PIN-in ose fjalëkalimin. Mbyllni dhe telefononi vetë numrin zyrtar.'], etiketa='MASHTRIM', shtegu='Mashtrime',
 data_iso='2026-12-18', data_burimit='18 dhjetor 2026', publikuar='20 dhjetor 2026',
 titulli='SMS «nga banka», pastaj një telefonatë: një kit vishing synon klientët e rreth 40 bankave',
 titulli_kartes='SMS «nga banka» dhe pastaj telefonata: si funksionon mashtrimi',
 pershkrimi='Studiuesit kanë zbuluar një mjet që hacker-at e përdorin gjatë telefonatave false «nga banka» për të marrë fjalëkalimin, kodin 6-shifror dhe të dhënat e kartës. Ja si funksionon dhe si mbroheni.',
 hyrja='Studiuesit e kompanisë <strong>urlscan</strong> kanë zbuluar një kit phishing (<em>paketë gati për faqe mashtruese</em>) që hacker-at e përdorin <strong>gjatë një telefonate</strong>, ndërsa ju flasin si «punonjës të bankës». Sipas Help Net Security, synohen klientët e <strong>rreth 40 bankave në SHBA dhe në Mbretërinë e Bashkuar</strong>. Bankat shqiptare nuk përmenden, por e njëjta mënyrë mashtrimi mund të përdoret kudo.',
 burimi=dict(emri='Help Net Security', titulli='Cloaked phishing kit built for live vishing calls targets customers of some 40 banks', autori='Zeljka Zorz', url='https://www.helpnetsecurity.com/2026/12/18/vishing-phishing-kit-us-uk-banks/',
   tjeter=('urlscan: raporti origjinal i studiuesve', 'https://urlscan.io/blog/2026/12/15/Jugged-Vishing-Toolkit/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Vishing (<em>mashtrim me telefonatë</em>) do të thotë që hacker-at (<em>mashtruesit online</em>) ju telefonojnë dhe paraqiten si bankë, policia ose një kompani e njohur. Ky kit është ndërtuar pikërisht për këtë: një person ju flet në telefon dhe ju udhëheq hap pas hapi në një faqe false që duket si faqja e bankës.</p>
<p>Sipas studiuesve, kiti përdoret së bashku me mjete të tjera: një program për të dërguar SMS «nga banka», një aplikacion për të telefonuar dhe një shërbim për thirrje të automatizuara «Shtypni 1». Ky i fundit luan një paralajmërim të regjistruar për mashtrim dhe e kalon te një «operator» këdo që shtyp 1.</p>

<h2>Si funksionon</h2>
<ul>
<li><strong>SMS-i:</strong> studiuesit gjetën 96 mesazhe të gatshme, për pagesa në pritje, hyrje të bllokuara, fjalëkalime të ndryshuara ose transferta. Mesazhet shkruajnë edhe numrin e vërtetë të bankës, por shumë prej tyre ju kërkojnë të përgjigjeni <strong>YES</strong> ose <strong>NO</strong>. Kush përgjigjet, shënohet për një telefonatë.</li>
<li><strong>Telefonata:</strong> «punonjësi i bankës» ju dërgon në faqen false. Sipas studiuesve, aplikacioni i hacker-ave mund të shfaqë në ekranin tuaj numrin e bankës, edhe pse kjo nuk është konfirmuar.</li>
<li><strong>Faqja false:</strong> ju kërkon të dhënat me radhë, ndërsa hacker-i i shikon dhe i miraton një nga një: emrin e përdoruesit dhe fjalëkalimin, numrin e telefonit, kodin 6-shifror, datëlindjen, adresën, numrin e kartës me datën dhe CVV-në, dhe PIN-in e bankomatit.</li>
<li><strong>«Numri i referencës»:</strong> në fund ju jepet një kod «konfirmimi», që t\'ia lexoni telefonuesit si provë se «procesi mbaroi». Gjithçka është bërë për t\'ju dukur zyrtare.</li>
</ul>
<p>Faqja shfaqet vetëm kur hacker-i është aktiv. Në kohë të tjera, e njëjta adresë tregon një faqe të padëmshme, që të mos e kapin programet e sigurisë.</p>

<h2>Kë prek</h2>
<p>Burimi përmend klientët e bankave si Chase, Wells Fargo, Bank of America, Barclays dhe Santander. Nuk jepet numër viktimash. Por mënyra, pra SMS-i që ju kërkon përgjigje dhe pastaj telefonata «nga banka», është e njohur edhe në Shqipëri dhe në Kosovë.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> as banka, as policia nuk ju kërkojnë kurrë në telefon kodin 6-shifror, PIN-in ose fjalëkalimin. Kushdo që jua kërkon, edhe nëse numri në ekran duket i bankës, është mashtrues.</p>
''',
 veprimi=['Mos iu përgjigjni SMS-ve «nga banka» që ju kërkojnë të shkruani YES, NO ose një numër. Mjafton përgjigjja për t\'ju shënuar si objektiv.', 'Nëse ju telefonon «banka», mbyllni dhe telefononi vetë numrin që keni në kartë ose në aplikacionin zyrtar të bankës.', 'Mos hapni faqe që ju dikton dikush në telefon dhe mos shkruani kode, PIN apo të dhëna karte ndërsa jeni në telefonatë.', 'Nëse keni dhënë të dhëna, telefononi menjëherë bankën nga numri zyrtar, bllokoni kartën dhe ndryshoni fjalëkalimin.', 'Tregojuni prindërve dhe të moshuarve në familje: banka nuk ju kërkon kurrë kodin që ju vjen me SMS.'],
),
dict(
 slug='keenadu-tableta-android-program-nga-fabrika', foto='keenadu-tableta-android.jpg', kredi=('BasilicumTree, CC0','https://commons.wikimedia.org/wiki/User:BasilicumTree','https://commons.wikimedia.org/wiki/File:Android_back_button_on_a_Samsung_tablet.jpg','Wikimedia Commons'),
 shkurt=['Disa tableta Android të lira, kryesisht nga prodhues pak të njohur, vijnë nga fabrika me një backdoor (<em>derë të fshehtë</em>) të quajtur Keenadu.','Gjermania po u shfaq paralajmërim direkt në ekran pronarëve të tabletave të infektuara. Paralajmërimi i vërtetë nuk ju kërkon asgjë.','Programi nuk hiqet me antivirus apo me rikthim në gjendjen e fabrikës: duhet firmware (<em>softuer bazë i pajisjes</em>) i pastër nga prodhuesi, ose një pajisje tjetër.'], etiketa='ANDROID', shtegu='Android',
 data_iso='2026-12-16', data_burimit='16 dhjetor 2026', publikuar='20 dhjetor 2026',
 titulli='Tableta Android të lira vijnë me program të dëmshëm nga fabrika: Gjermania po i paralajmëron pronarët në ekran',
 titulli_kartes='Tableta të lira me program të dëmshëm nga fabrika',
 pershkrimi='Keenadu është një backdoor që vjen i instaluar nga fabrika në disa tableta Android të lira. Gjermania po u shfaq paralajmërim pronarëve në ekran. Ja si e njihni paralajmërimin e vërtetë dhe çfarë duhet të bëni.',
 hyrja='Disa <strong>tableta Android të lira</strong>, kryesisht nga prodhues pak të njohur, dalin nga fabrika me një program të dëmshëm brenda. Quhet <strong>Keenadu</strong> dhe u jep hacker-ave (<em>mashtruesve online</em>) kontroll pothuajse të plotë mbi pajisjen. Që më 16 dhjetor, zyra gjermane e sigurisë kibernetike (BSI) po u shfaq <strong>një paralajmërim direkt në ekran</strong> pronarëve të tabletave të infektuara.',
 burimi=dict(emri='The Hacker News', titulli='Germany Sends Security Alerts to Keenadu-Infected Android Devices Using the Backdoor Itself', autori='Swati Khandelwal', url='https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html',
   tjeter=('BSI (Gjermani): njoftimi zyrtar, në gjermanisht', 'https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/260316_BSI_informiert_Betroffene_Keenadu.html')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p><strong>Keenadu</strong> është një backdoor (<em>derë e fshehtë</em>) që gjendet në firmware-in (<em>softuerin bazë</em>) dhe në aplikacionet e parainstaluara të disa tabletave Android të lira. Sipas Kaspersky, kodi u fut gjatë ndërtimit të firmware-it, para se tableta të shitej. Në disa raste, ai mbërriti edhe përmes përditësimeve zyrtare të sistemit.</p>
<p>Deri tani është përdorur kryesisht për mashtrime me reklama dhe për të devijuar kërkimet në internet. Por BSI paralajmëron se ai mund të shkarkojë programe të tjera të dëmshme dhe u jep hacker-ave akses të plotë në pajisje.</p>

<h2>Paralajmërimi në ekran</h2>
<p>Që nga maji, BSI e ka devijuar lidhjen mes tabletave të infektuara dhe serverave të hacker-ave drejt serverave të vet. Kështu hacker-at nuk i kontrollojnë më ato pajisje përmes kësaj rruge. Tani BSI po e përdor këtë lidhje për t\'u shfaqur pronarëve një njoftim në ekran, në gjermanisht ose anglisht, sipas gjuhës së tabletës. Sipas BSI, gjatë kësaj nuk preken të dhënat në pajisje.</p>
<p>Ky operacion vlen për pajisjet në Gjermani. Por tableta të tilla shiten në shumë vende: sipas Kaspersky, Keenadu u gjet në mbi 220 000 pajisje në dhjetë muajt e parë të 2026.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> paralajmërimi i vërtetë nuk ju kërkon të klikoni lidhje, të shkruani fjalëkalime ose të dhëna bankare. Një dritare që ju kërkon diçka të tillë nuk vjen nga BSI, por mund të jetë vetë mashtrim.</p>

<h2>Kë prek</h2>
<p>Sipas BSI, kryesisht tableta të lira nga prodhues pak të njohur. Sophos gjeti programin në afro 50 modele të lira në 40 vende, ndër to edhe pajisje të markave BLU dhe Ulefone. Një listë e plotë modelesh nuk është publikuar. Nëse një tabletë nuk shfaq paralajmërim, kjo nuk do të thotë patjetër që është e pastër.</p>
''',
 veprimi=['Nëse tableta juaj shfaq paralajmërimin, fikni Wi-Fi-n dhe internetin e celularit dhe mos shkruani më në të fjalëkalime ose të dhëna bankare.', 'Nga një pajisje tjetër e sigurt, ndryshoni fjalëkalimet e email-it, të llogarisë Google, të bankës dhe të llogarive të tjera që keni përdorur në tabletë.', 'Pyesni prodhuesin nëse ka firmware të pastër për modelin tuaj të saktë. Nëse nuk ka, zëvendësojeni pajisjen.', 'Antivirusi dhe rikthimi në gjendjen e fabrikës nuk e heqin Keenadu, sepse ai ndodhet në vetë sistemin e tabletës.', 'Kur blini tableta, sidomos për fëmijët, zgjidhni markë të njohur dhe dyqan të besueshëm, edhe nëse kushton pak më shumë.'],
),
dict(
 slug='aplikacione-false-meta-muse-facebook', foto='aplikacione-false-meta-muse.jpg', kredi=None,
 shkurt=['Pesë aplikacione të rreme në App Store paraqiteshin si «Muse», agjenti AI i Meta-s, dhe vidhnin llogaritë e Facebook.','Hyrja bëhej në faqen e vërtetë të Facebook, prandaj as verifikimi me dy hapa nuk i ndalte hacker-at.','Apple i ka hequr të pesë aplikacionet. Nëse keni instaluar ndonjërin, fshijeni, dilni nga sesionet e tjera dhe ndryshoni fjalëkalimin.'], etiketa='IPHONE', shtegu='iPhone',
 data_iso='2026-12-19', data_burimit='19 dhjetor 2026', publikuar='19 dhjetor 2026',
 titulli='Aplikacione të rreme «Meta Muse» në App Store vidhnin llogaritë e Facebook, edhe me verifikim me dy hapa',
 titulli_kartes='Aplikacione të rreme «Muse» në iPhone vidhnin llogaritë e Facebook',
 pershkrimi='Pesë aplikacione në App Store paraqiteshin si mjete AI të Meta-s dhe merrnin llogaritë e Facebook pa e ditur fjalëkalimin. Apple i ka hequr. Ja si funksiononin dhe çfarë duhet të bëni.',
 hyrja='Një studiues sigurie ka gjetur në <strong>App Store</strong> të iPhone-it pesë aplikacione që paraqiteshin si mjete të inteligjencës artificiale të Meta-s, kompanisë që zotëron Facebook-un. Në fakt, ato <strong>merrnin llogaritë e Facebook</strong> të atyre që hynin përmes tyre, <strong>edhe kur llogaria kishte verifikimin me dy hapa</strong>. Apple i ka hequr nga dyqani.',
 burimi=dict(emri='The Hacker News', titulli="Five Fake Meta Muse Apps on Apple's App Store Hijack Facebook Accounts Despite 2FA", autori='Ravie Lakshmanan', url='https://thehackernews.com/2026/12/five-fake-meta-muse-apps-on-apples-app.html',
   tjeter=('Hussein Saleh: raporti origjinal i studiuesit', 'https://husseinsaleh.com/2026/12/17/fake-meta-muse-ai-apps-steal-facebook-accounts/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p><strong>Muse</strong> është AI agent-i (<em>agjenti AI</em>) i Meta-s. Hacker-at përfituan nga emri i tij: publikuan në App Store aplikacione me logon e vërtetë të Muse, por nga një botues që nuk është Meta. Sipas studiuesit Hussein Saleh, që i zbuloi, mjafton të kërkoni në App Store «Muse», «Facebook» ose «ads manager», dhe rezultati i paguar në krye mund të jetë njëri prej tyre.</p>
<p>Pesë aplikacionet ishin:</p>
<ul>
<li>Muse Agent - Advertisers</li>
<li>Agen AI – Profit Tracker</li>
<li>Business Manager Pilot AI</li>
<li>Muse: AI Agent - AI Assistant</li>
<li>Muse Ai Prompt Helper: Agent</li>
</ul>

<h2>Si e merrnin llogarinë</h2>
<p>Aplikacionet kalonin kontrollin e Apple si mjete të padëmshme AI. Pasi publikoheshin, sjellja e tyre ndryshohej nga larg, nga një server i hacker-ave. Atëherë aplikacioni shfaqte një buton për hyrjen me Facebook, që hapte <strong>faqen e vërtetë të hyrjes në Facebook</strong> brenda aplikacionit.</p>
<p>Ju shkruani fjalëkalimin dhe kodin e verifikimit me dy hapa si zakonisht. Por, pasi hyni, aplikacioni kap <strong>session-in (<em>sesionin</em>)</strong>, pra «biletën» që Facebook ju jep pas hyrjes, dhe ia dërgon hacker-ave. Me të, hacker-at janë brenda llogarisë suaj nga kompjuteri i tyre, pa fjalëkalimin dhe pa kodin.</p>
<p>Sipas Saleh, verifikimi me dy hapa nuk e ndalon këtë sulm, sepse kodi është përdorur tashmë para se të merret sesioni. Për të njëjtën arsye, edhe vetëm ndryshimi i fjalëkalimit mund të mos mjaftojë.</p>

<h2>Kë prek</h2>
<p>Synimi kryesor ishin personat dhe bizneset që menaxhojnë faqe dhe reklama në Facebook: me llogarinë e marrë, hacker-at mund të arrijnë te faqet, llogaritë e reklamave dhe buxhetet, si dhe te Instagram-i dhe WhatsApp-i i lidhur përmes Accounts Center (<em>Qendrës së llogarive</em>). Burimi nuk jep numër shkarkimesh ose viktimash.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> verifikimi me dy hapa mbetet një nga mbrojtjet më të mira, por nuk ju mbron nëse hyni përmes një aplikacioni të rremë. Shkruani fjalëkalimin e Facebook vetëm në aplikacionin zyrtar ose në faqen zyrtare.</p>
''',
 veprimi=['Kontrolloni në iPhone nëse keni ndonjë nga pesë aplikacionet e mësipërme. Nëse po, fshijeni menjëherë.', 'Nga një pajisje e sigurt, dilni nga të gjitha sesionet e tjera: në Facebook, Accounts Center (<em>Qendra e llogarive</em>) › Password and security (<em>Fjalëkalimi dhe siguria</em>) › Where you\'re logged in (<em>Ku jeni të lidhur</em>).', 'Pastaj ndryshoni fjalëkalimin e Facebook dhe kontrolloni faqet, llogaritë e reklamave dhe pagesat që menaxhoni.', 'Para se të shkarkoni një aplikacion që mban emrin e një kompanie të njohur, shikoni emrin e developer-it (<em>botuesit</em>) poshtë titullit. Aplikacionet e Meta-s botohen nga Meta.', 'Mos hyni me Facebook në aplikacione që nuk i njihni mirë, edhe nëse faqja e hyrjes duket e vërtetë.'],
),
dict(
 slug='1password-sulm-oferte-pune-e-rreme', foto='1password-sulmi.jpg', kredi=None,
 shkurt=['Sulmi nisi me një «ofertë pune» të rreme në LinkedIn për një zhvillues të 1Password.','Hacker-at morën emra, email-e dhe të dhëna llogarie të një pjese të klientëve në SHBA (1Password.com).','Vaults (<em>kasafortat</em>), fjalëkalimet e ruajtura dhe çelësat që i mbrojnë nuk u prekën. 1Password thotë se nuk keni nevojë të ndryshoni asgjë.'], etiketa='RRJEDHJE', shtegu='Rrjedhje të dhënash',
 data_iso='2026-12-18', data_burimit='18 dhjetor 2026', publikuar='19 dhjetor 2026',
 titulli='1Password: një ofertë pune e rreme u hapi derën hacker-ave. Kasafortat e klientëve nuk u prekën',
 titulli_kartes='1Password: sulmi nisi me një ofertë pune të rreme',
 pershkrimi='1Password ka publikuar si ndodhi sulmi i nëntorit: hacker-at morën të dhëna llogarie të një pjese të klientëve, por jo kasafortat dhe fjalëkalimet e ruajtura. Ja çfarë dihet dhe çfarë duhet të bëni.',
 hyrja='<strong>1Password</strong>, një nga menaxherët e fjalëkalimeve më të njohur, ka publikuar më 17 dhjetor dy raporte për sulmin që pësoi në nëntor. Hacker-at morën <strong>të dhëna llogarie të një pjese të klientëve</strong>, por, sipas kompanisë, <strong>kasafortat me fjalëkalime nuk u prekën</strong>. Gjithçka nisi me diçka që mund t\'i ndodhë kujtdo: një ofertë pune që dukej e vërtetë.',
 burimi=dict(emri='The Hacker News', titulli='1Password Hack Began With a Fake Job Interview and Led to Customer Account Data Theft', autori='Swati Khandelwal', url='https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html',
   tjeter=('1Password: November 2026 security incident, root cause and remediation', 'https://1password.com/blog/security-incident-root-cause-remediation-nov-2026')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Në fillim të nëntorit 2026, një «rekrutues» në LinkedIn kontaktoi një zhvillues të 1Password për një vend pune në një kompani të madhe financiare europiane. Si pjesë e «intervistës», i dërgoi një detyrë programimi. Brenda saj ishte fshehur kod i dëmshëm.</p>
<p>Sipas raportit teknik të 1Password:</p>
<ul>
<li>më <strong>14 nëntor</strong>, zhvilluesi e hapi detyrën në kompjuterin e tij personal;</li>
<li>prej aty, hacker-at kaluan te kompjuteri i punës, që kishte vetëm një pjesë të mjeteve të sigurisë, dhe vodhën një token (<em>çelës qasjeje</em>) te GitHub, ku ruhet kodi i kompanisë;</li>
<li>më <strong>19 nëntor</strong> arritën të vendosnin kod të dëmshëm në një shërbim të brendshëm. Pas 24 minutash, 1Password e ktheu shërbimin në versionin e mëparshëm.</li>
</ul>

<h2>Çfarë u mor</h2>
<p>Hacker-at shkarkuan një pjesë të rreshtave nga dy tabela të bazës së të dhënave, vetëm nga mjedisi amerikan <strong>1Password.com</strong>. Mjediset 1Password.ca (Kanada) dhe 1Password.eu (Europë) nuk u prekën. Të dhënat përfshijnë:</p>
<ul>
<li>emrin, mbiemrin, adresën e email-it dhe gjuhën;</li>
<li>identifikues dhe të dhëna teknike të llogarisë, si dhe disa parametra që përdoren gjatë hyrjes;</li>
<li>kodet që gjenden në lidhjet e email-eve për ftesat dhe rikuperimin e llogarisë.</li>
</ul>
<p>U kopjua edhe kod burimor nga depot private të kompanisë. 1Password nuk ka thënë sa klientë janë prekur. Kompania thotë se përfundoi njoftimin e të gjithë klientëve të prekur më 1 dhjetor.</p>

<h2>Çfarë nuk u prek</h2>
<p>Sipas 1Password, <strong>vaults (<em>kasafortat</em>)</strong>, artikujt brenda tyre dhe çelësat që i mbrojnë <strong>nuk u shkarkuan</strong>. Account Password (<em>fjalëkalimi i llogarisë</em>) dhe Secret Key (<em>çelësi sekret</em>) nuk ruhen fare në serverat e kompanisë. Aplikacionet dhe extensions (<em>shtesat</em>) e shfletuesit nuk u prekën. Kompania CrowdStrike u angazhua për ta verifikuar hetimin.</p>
<p>Pas sulmit, 1Password i zgjati kodet e konfirmimit që dërgon me email, nga 6 shifra në 10 shkronja dhe shifra.</p>

<h2>Mësimi për të gjithë ne</h2>
<p>Ky sulm nuk nisi me një dobësi në program, por me <strong>një ofertë pune</strong>. Mashtrimet me «rekrutues» dhe «detyra testimi» përdoren gjithnjë e më shumë kundër njerëzve që punojnë me kompjuter.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> të dhënat e marra (emri dhe email-i) mund të përdoren për mesazhe mashtrimi që duken shumë bindëse. Çdo email, SMS ose telefonatë e papritur që përmend 1Password, një ftesë ose rikuperimin e llogarisë, trajtojeni me dyshim.</p>
''',
 veprimi=['Nëse përdorni 1Password, kompania thotë se nuk keni nevojë të ndryshoni asgjë në llogari.', 'Mos klikoni lidhje në email-e të papritura për ftesa ose rikuperim llogarie. Hapni vetë aplikacionin ose faqen zyrtare të 1Password.', 'Mbani mend: 1Password nuk ju kërkon kurrë fjalëkalimin e llogarisë ose Secret Key (<em>çelësin sekret</em>). Ato shkruhen vetëm në aplikacionin zyrtar ose në faqen zyrtare.', 'Për bizneset: mos lejoni që në kompjuterët e punës të hapen skedarë ose «detyra testimi» nga rekrutues të panjohur, dhe sigurohuni që çdo kompjuter pune të ketë mjetet e plota të sigurisë.', 'Diçka e dyshimtë? 1Password kërkon ta raportoni te support@1password.com.'],
),
dict(
 slug='booking-rrjedhje-verifikimi-identitetit', foto='booking-verifikimi-identitetit.jpg',
 kredi=('Nicole Geri','https://unsplash.com/@nicolegeri','https://unsplash.com/photos/passport-booklet-on-top-of-white-paper-gMJ3tFOLvnA'),
 shkurt=['Hacker-at hynë te një kompani e jashtme që Booking.com e përdor për të verifikuar identitetin e klientëve.','Mund të jenë parë të dhëna nga dokumentet e identitetit, fotot e dërguara dhe rezultati i verifikimit.','Booking.com thotë se sistemet e veta nuk janë prekur dhe se nuk ju kërkon kurrë fjalëkalime ose të dhëna karte me email, telefon, SMS apo WhatsApp.'], etiketa='RRJEDHJE', shtegu='Rrjedhje të dhënash',
 data_iso='2026-12-18', data_burimit='18 dhjetor 2026', publikuar='18 dhjetor 2026',
 titulli='Booking.com: rrjedhje te kompania që verifikon identitetin. Mund të jenë prekur të dhënat e dokumenteve',
 titulli_kartes='Booking.com: rrjedhje e të dhënave të verifikimit të identitetit',
 pershkrimi='Booking.com po njofton disa klientë se të dhënat që dërguan për verifikimin e identitetit mund të jenë parë nga persona të paautorizuar. Ja çfarë dihet dhe si të ruheni nga mashtrimet.',
 hyrja='Booking.com, faqja që shumë prej nesh e përdorin për hotele dhe apartamente, po u dërgon disa klientëve një njoftim: të dhënat që ata dërguan për të <strong>verifikuar identitetin</strong> mund të jenë parë nga persona të paautorizuar. Rrjedhja ndodhi te një kompani e jashtme që kryen këtë verifikim për Booking.com.',
 burimi=dict(emri='Help Net Security', titulli="Booking.com discloses second breach this year, customers' ID verification data exposed", autori='Sinisa Markovic', url='https://www.helpnetsecurity.com/2026/12/18/booking-com-identity-verification-data-breach/'),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Sipas njoftimit që Booking.com u dërgoi klientëve të prekur, rrjedhja ndodhi te «një ofrues i pavarur i shërbimit të verifikimit të identitetit», që Booking.com e përdor. Kompania nuk e ka bërë publik emrin e këtij ofruesi.</p>
<p>Të dhënat që mund të jenë parë janë:</p>
<ul>
<li>të dhëna personale nga dokumentet e identitetit;</li>
<li>fotot (imazhet) e dërguara gjatë verifikimit;</li>
<li>rezultati i verifikimit.</li>
</ul>
<p>Booking.com thotë se <strong>sistemet e veta nuk janë prekur</strong>. Sipas njoftimit, ofruesi ka marrë masa për ta hetuar dhe kufizuar incidentin dhe ka shtuar masa të reja sigurie, ndërsa Booking.com po e ndjek situatën.</p>

<h2>Çfarë nuk dihet ende</h2>
<p>Booking.com nuk ka treguar kur ndodhi qasja, si hynë hacker-at dhe sa klientë janë prekur. Nuk dihet as cilat lloje dokumentesh (pasaporta, karta identiteti) dhe sa nga secili. Do ta përditësojmë këtë lajm nëse del informacion i ri i konfirmuar.</p>
<p>Sipas Help Net Security, ky është njoftimi i dytë i Booking.com për një rrjedhje të dhënash këtë vit.</p>

<h2>Pse të dhënat e identitetit janë të ndjeshme</h2>
<p>Një fjalëkalim mund ta ndryshoni brenda një minute. Pasaportën, kartën e identitetit ose fytyrën tuaj jo. Michael Centrella, nga kompania e sigurisë SecurityScorecard, i tha Help Net Security se, kur të dhëna të tilla bashkohen me të dhëna nga rrjedhje të tjera, kriminelët mund të krijojnë një pamje shumë më të plotë për një person. Me të tilla njohuri, një mashtrues mund të duket shumë më bindës kur ju shkruan ose ju telefonon.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> mesazhet që përmendin rezervimin tuaj, emrin e hotelit ose datat e udhëtimit nuk janë provë që mesazhi vjen nga Booking.com. Kontrolloni gjithmonë vetë, në aplikacionin zyrtar.</p>
''',
 veprimi=['Mos u besoni email-eve, telefonatave ose mesazheve të papritura që ju kërkojnë të konfirmoni të dhëna, të klikoni një lidhje ose të bëni një pagesë me bankë.', 'Mbani mend: Booking.com thotë se nuk ju kërkon kurrë të dhënat e kartës, emrin e përdoruesit, fjalëkalimin ose kodet PIN të verifikimit me dy hapa me email, telefon, SMS apo WhatsApp.', 'Nëse dikush ju telefonon dhe ju kërkon të dhëna personale, mbyllni telefonin dhe kontrolloni vetë në aplikacion ose në faqen zyrtare.', 'Përdorni një fjalëkalim të ndryshëm për çdo llogari dhe aktivizoni verifikimin me dy hapa.', 'Kontrolloni rregullisht lëvizjet në llogarinë bankare dhe në kartë.'],
),
dict(
 slug='chrome-159-perditesim-sigurie', foto='chrome-159-perditesim.jpg', kredi=None,
 shkurt=['Google ka nxjerrë një përditësim sigurie për Chrome në kompjuter, me 16 dobësi të rregulluara.','Njëra prej tyre vlerësohet kritike dhe 13 të tjera me rrezikshmëri të lartë.','Chrome për Android ka marrë të njëjtat rregullime. Mjafton ta rinisni shfletuesin pas përditësimit.'], etiketa='CHROME', shtegu='Chrome',
 data_iso='2026-12-17', data_burimit='17 dhjetor 2026', publikuar='17 dhjetor 2026',
 titulli='Chrome rregullon 16 dobësi sigurie, njëra kritike: përditësoni shfletuesin',
 titulli_kartes='Chrome: përditësim sigurie me 16 rregullime',
 pershkrimi='Google ka publikuar Chrome 159.0.8154.112 për Windows, Mac, Linux dhe Android, me 16 rregullime sigurie. Ja si ta kontrolloni nëse e keni versionin e ri.',
 hyrja='Google ka publikuar një përditësim sigurie për <strong>Chrome</strong>, shfletuesin që përdorin shumica e kompjuterëve dhe telefonave Android. Përditësimi rregullon <strong>16 dobësi</strong>, njëra prej të cilave vlerësohet kritike. Chrome zakonisht përditësohet vetë, por rregullimi hyn në fuqi vetëm kur e rinisni shfletuesin.',
 burimi=dict(emri='Google Chrome Releases', titulli='Stable Channel Update for Desktop', autori='Srinivas Sista, Google Chrome', url='https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01147941507.html',
   tjeter=('Google Chrome Releases: Chrome for Android Update', 'https://chromereleases.googleblog.com/2026/12/chrome-for-android-update_01616861603.html')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Më 17 dhjetor, Google njoftoi në blogun zyrtar të Chrome se versioni Stable (<em>i qëndrueshëm</em>) u përditësua në <strong>159.0.8154.112/.113</strong> për Windows dhe Mac dhe në <strong>159.0.8154.112</strong> për Linux. Përditësimi po shpërndahet gradualisht «gjatë ditëve dhe javëve në vijim».</p>
<p>Sipas Google, përditësimi përfshin 16 rregullime sigurie:</p>
<ul>
<li>1 dobësi <strong>kritike</strong> (CVE-2026-155242), një gabim use after free (<em>në mënyrën si Chrome përdor kujtesën</em>) te pjesa që merret me skedarët (FileAPI);</li>
<li>13 dobësi me rrezikshmëri të lartë;</li>
<li>1 me rrezikshmëri mesatare dhe 1 me rrezikshmëri të ulët.</li>
</ul>
<p>Si zakonisht, Google i mban detajet e dobësive të mbyllura derisa shumica e përdoruesve të jenë përditësuar. Në njoftim nuk thuhet që ndonjë prej këtyre dobësive po shfrytëzohet nga hacker-at.</p>

<h2>Po në telefon?</h2>
<p>Po të njëjtën ditë, Google publikoi Chrome 159.0.8154.112 për Android. Sipas njoftimit, versionet për Android përmbajnë të njëjtat rregullime sigurie si versionet për kompjuter, përveç nëse thuhet ndryshe. Përditësimi do të dalë në Google Play gjatë ditëve në vijim.</p>

<h2>Pse ka rëndësi</h2>
<p>Shfletuesi është dera kryesore nga e cila hyni në internet: aty hapni bankën, emailin dhe rrjetet sociale. Dobësitë kritike në shfletues janë ndër më të kërkuarat nga hacker-at, ndaj sa më shpejt ta keni versionin e ri, aq më mirë.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> përditësimet e Chrome merren vetëm nga vetë shfletuesi ose nga Google Play. Një faqe që ju del papritur dhe ju thotë «shkarkoni përditësimin e Chrome» është pothuajse gjithmonë mashtrim.</p>
''',
 veprimi=['Në kompjuter: hapni Chrome, shtypni menynë ⋮ lart djathtas › Ndihmë › Rreth Google Chrome (Help › About Google Chrome). Chrome kontrollon vetë dhe shkarkon versionin e ri.', 'Shtypni «Relaunch» (<em>Rinis</em>) që përditësimi të hyjë në fuqi. Skedat e hapura rikthehen vetë.', 'Kontrolloni që versioni të jetë 159.0.8154.112 ose më i ri.', 'Në Android: hapni Google Play, kërkoni Chrome dhe shtypni «Përditëso» kur t\'ju dalë.', 'Mos shkarkoni kurrë «përditësime të Chrome» nga faqe ose mesazhe që ju dalin papritur.'],
),
dict(
 slug='iphone-ios-27-3-perditesim-sigurie', foto='ios-27-3-perditesim.jpg',
 kredi=('Lala Azizli','https://unsplash.com/@lazizli','https://unsplash.com/photos/wgCvZgCNKBU'),
 shkurt=['Apple ka publikuar iOS 27.3 dhe iPadOS 27.3, me rregullime sigurie për iPhone 11 e më të rinj.','Disa nga dobësitë mund të lejonin një aplikacion të merrte kontroll të plotë mbi pajisjen ose një faqe interneti të dëmtonte kujtesën.','Apple nuk thotë që ndonjë prej tyre po shfrytëzohet. Megjithatë, ia vlen të përditësoni sa më shpejt.'], etiketa='IPHONE', shtegu='iPhone',
 data_iso='2026-12-16', data_burimit='14 dhjetor 2026', publikuar='16 dhjetor 2026',
 titulli='iOS 27.3 sjell rregullime sigurie për iPhone dhe iPad: ja si ta përditësoni',
 titulli_kartes='iOS 27.3: përditësim sigurie për iPhone dhe iPad',
 pershkrimi='Apple ka publikuar iOS 27.3 dhe iPadOS 27.3 me rregullime sigurie, si dhe iPadOS 26.7.4 për iPad-ët më të vjetër. Ja kush preket dhe si ta bëni përditësimin.',
 hyrja='Më 14 dhjetor, Apple publikoi <strong>iOS 27.3</strong> dhe <strong>iPadOS 27.3</strong>. Përveç ndryshimeve të zakonshme, përditësimi rregullon një sërë dobësish sigurie në pjesë të rëndësishme të sistemit, si kernel-i (<em>bërthama e sistemit</em>) dhe mënyra si hapen faqet e internetit dhe fotot.',
 burimi=dict(emri='Apple Support', titulli='About the security content of iOS 27.3 and iPadOS 27.3', autori='Apple', url='https://support.apple.com/en-us/150141',
   tjeter=('Apple: Apple security releases', 'https://support.apple.com/en-us/100100')),
 trupi='''
<h2>Çfarë rregullon</h2>
<p>Në faqen e saj të sigurisë, Apple liston dobësitë e rregulluara bashkë me pasojat e mundshme. Disa shembuj:</p>
<ul>
<li><strong>Kernel-i (<em>bërthama e sistemit</em>):</strong> «një aplikacion mund të arrijë të marrë të drejtat root (<em>më të larta</em>)», pra kontroll të plotë mbi pajisjen;</li>
<li><strong>Faqet e internetit:</strong> «përpunimi i përmbajtjes së përgatitur me qëllim të keq në internet mund të shkaktojë dëmtim të kujtesës»;</li>
<li><strong>Fotot (AppleJPEG):</strong> «përpunimi i një imazhi të përgatitur me qëllim të keq mund të mbyllë papritur aplikacionin».</li>
</ul>
<p>Apple nuk thotë që ndonjë nga këto dobësi është shfrytëzuar nga hacker-at. Kjo është një arsye më pak për panik, por jo arsye për ta shtyrë përditësimin.</p>

<h2>Kush preket</h2>
<ul>
<li><strong>iOS 27.3:</strong> iPhone 11 dhe modelet më të reja;</li>
<li><strong>iPadOS 27.3:</strong> iPad Pro 12,9 inç (gjenerata 4) e më të rinj, iPad Pro 11 inç (gjenerata 2) e më të rinj, iPad Air (gjenerata 4) e më të rinj, iPad (gjenerata 9) e më të rinj dhe iPad mini (gjenerata 6) e më të rinj;</li>
<li><strong>iPadOS 26.7.4</strong> (po atë ditë), për iPad-ët më të vjetër: iPad Pro 12,9 inç (gjenerata 3), iPad Pro 11 inç (gjenerata 1), iPad Air (gjenerata 3), iPad (gjenerata 8) dhe iPad mini (gjenerata 5).</li>
</ul>

<h2>Pse ia vlen ta bëni tani</h2>
<p>Kur Apple publikon listën e dobësive të rregulluara, hacker-at e lexojnë po aq sa ne. Pajisjet që mbeten pa përditësim bëhen objektivi më i lehtë. Përditësimi zakonisht zgjat 10–20 minuta.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> Apple nuk ju dërgon kurrë SMS ose email me lidhje për të «përditësuar iPhone-in». Përditësimet bëhen vetëm nga Cilësimet e telefonit.</p>
''',
 veprimi=['Bëni një kopje rezervë në iCloud ose në kompjuter para përditësimit.', 'Lidheni telefonin me karikuesin dhe me Wi-Fi.', 'Hapni Cilësimet › Të përgjithshme › Përditësimi i softuerit (Settings › General › Software Update) dhe shtypni «Shkarko dhe instalo».', 'Aktivizoni te i njëjti ekran Automatic Updates (<em>përditësimet automatike</em>).', 'Bëni të njëjtën gjë edhe në iPad.'],
),
dict(
 slug='wizz-air-rrjedhje-te-dhenash', foto='wizz-air-rrjedhje.jpg',
 kredi=('felirbe','https://unsplash.com/@felirbe','https://unsplash.com/photos/airplane-window-uvlvl0XqQl0'),
 shkurt=['Janë prekur adresat e email-it dhe fjalëkalimet në formë «hash», jo vetë fjalëkalimet.','Sipas kompanisë, të dhënat e kartave të pagesës nuk janë prekur.','Ndryshoni fjalëkalimin te Wizz Air dhe kudo ku keni përdorur të njëjtin fjalëkalim.'], etiketa='RRJEDHJE', shtegu='Rrjedhje të dhënash',
 data_iso='2026-12-15', data_burimit='12 dhjetor 2026',
 titulli='Wizz Air: dikush hyri te email-et dhe fjalëkalimet e koduara të klientëve. Ndryshoni fjalëkalimin',
 titulli_kartes='Rrjedhje të dhënash te Wizz Air: ndryshoni fjalëkalimin',
 pershkrimi='Wizz Air konfirmoi se një palë e paautorizuar hyri te email-et e klientëve dhe te fjalëkalimet në formë të koduar. Ja çfarë duhet të bëni nëse keni llogari.',
 hyrja='Wizz Air, linja ajrore me çmime të ulëta që e përdorin edhe shumë shqiptarë, i ka njoftuar klientët se më 10 dhjetor 2026 zbuloi një qasje të paautorizuar te <strong>adresat e email-it</strong> të llogarive dhe te <strong>fjalëkalimet në formë të koduar</strong>.',
 burimi=dict(emri='Security Affairs', titulli="Ryanair Wasn't Alone: Wizz Air and Jet2 Confirm Data Breaches", autori='Pierluigi Paganini', url='https://securityaffairs.com/205338/data-breach/ryanair-wasnt-alone-wizz-air-and-jet2-confirm-data-breaches.html',
   tjeter=('Ynetnews', 'https://www.ynetnews.com/article/s1u00fg5xqg')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Në njoftimin që u dërgoi klientëve të prekur, Wizz Air shkruan se më 10 dhjetor zbuloi që një palë e tretë e paautorizuar kishte pasur qasje te adresa e email-it e lidhur me llogarinë në wizzair.com dhe te një «varg karakteresh i krijuar nga fjalëkalimi juaj me një proces matematikor njëdrejtimësh», pra te <em>hash</em>-i i fjalëkalimit.</p>
<p>Sipas kompanisë, vetë fjalëkalimet dhe të dhënat e kartave të pagesës nuk janë prekur. Wizz Air thotë se e ndaloi qasjen, siguroi sistemin dhe njoftoi autoritetet përkatëse. Sa klientë janë prekur nuk është bërë publike.</p>
<p>Njoftimin e Wizz Air nuk e gjetëm të publikuar në faqen e kompanisë; e citojmë ashtu siç e ka botuar Security Affairs.</p>

<h2>Çfarë është një «hash» dhe pse duhet ta ndryshoni fjalëkalimin</h2>
<p>Faqet serioze nuk e ruajnë fjalëkalimin tuaj ashtu siç e shkruani. E kthejnë në një varg karakteresh që nuk kthehet dot mbrapsht drejtpërdrejt. Por hacker-at mund të provojnë miliona fjalëkalime të zakonshme në kompjuterët e tyre, derisa njëri prej tyre të japë të njëjtin hash. Sa më i thjeshtë fjalëkalimi, aq më shpejt gjendet. Wizz Air nuk ka treguar si ishin mbrojtur këto hash-e.</p>
<p>Rreziku më i madh është për ata që e përdorin <strong>të njëjtin fjalëkalim</strong> edhe për email-in, rrjetet sociale apo bankën.</p>

<h2>Kujdes nga email-et «nga Wizz Air»</h2>
<p>Tani që hacker-at kanë adresat e email-it të klientëve, presim mesazhe false në emër të kompanisë: «rimbursim», «problem me rezervimin», «konfirmoni llogarinë». Edhe vetë Wizz Air i paralajmëroi klientët se email-et ose SMS-të që duken sikur vijnë prej saj mund të jenë mashtrim. Hyni në llogari vetëm duke shkruar vetë adresën e faqes, ose nga aplikacioni zyrtar.</p>

<h2>Nuk lidhet me rastin e Ryanair</h2>
<p>Këto ditë njoftuan rrjedhje të dhënash edhe Ryanair dhe Jet2, të lidhura me platformën e pagesave Apexx. Sipas raportimeve, nuk ka asnjë lidhje të konfirmuar mes rastit të Wizz Air dhe atyre të Ryanair e Jet2.</p>
''',
 veprimi=['Ndryshoni fjalëkalimin te Wizz Air, nga faqja ose aplikacioni zyrtar, jo nga lidhjet në email.', 'Nëse të njëjtin fjalëkalim e keni përdorur diku tjetër, ndryshojeni edhe atje, duke filluar nga email-i.', 'Përdorni një menaxher fjalëkalimesh, që çdo llogari të ketë fjalëkalimin e vet.', 'Aktivizoni verifikimin me dy hapa në email dhe në llogaritë e rëndësishme.', 'Mos klikoni lidhje në mesazhe për «rimbursime» ose «probleme me rezervimin». Kontrolloni vetë në aplikacion.'],
),
dict(
 slug='whatsapp-dobesi-adresa-ip', foto='whatsapp-dobesi-ip.jpg',
 kredi=('Jonas Leupe','https://unsplash.com/@jonasleupe','https://unsplash.com/photos/person-holding-black-android-smartphone-wK-elt11pF0'),
 shkurt=['Prek WhatsApp dhe WhatsApp Business për Android, para versionit 2.26.17.4.','Një mesazh i përgatitur posaçërisht mund t\'i zbulonte hacker-it adresën IP të telefonit tuaj.','Mjafton ta përditësoni aplikacionin nga Google Play.'], etiketa='WHATSAPP', shtegu='WhatsApp',
 data_iso='2026-12-15', data_burimit='9 dhjetor 2026', data_ne_burim='përditësimi i nëntorit 2026',
 titulli='Një dobësi në WhatsApp për Android zbulonte adresën IP: përditësoni aplikacionin',
 titulli_kartes='Dobësi në WhatsApp për Android: përditësoni tani',
 pershkrimi='Një mesazh i përgatitur posaçërisht mund të zbulonte adresën IP të telefonit tuaj. WhatsApp e ka rregulluar në versionin 2.26.17.4. Ja çfarë duhet të bëni.',
 hyrja='WhatsApp ka rregulluar një dobësi në aplikacionin për Android që mund t\'i tregonte një hacker-i <strong>adresën IP</strong> të telefonit tuaj, vetëm duke ju dërguar një mesazh të përgatitur posaçërisht. Më 9 dhjetor, agjencia amerikane e sigurisë kibernetike (CISA) e futi këtë dobësi në listën e atyre që dihet se po shfrytëzohen.',
 burimi=dict(emri='WhatsApp, këshillat e sigurisë', titulli='WhatsApp Security Advisories 2026 (November Update)', autori='Ekipi i sigurisë së WhatsApp', url='https://www.whatsapp.com/security/advisories/2026',
   tjeter=('Gridinsoft, Brendan Smith', 'https://blog.gridinsoft.com/whatsapp-android-ip-address-cve-2026-23871/')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Dobësia ka kodin <strong>CVE-2026-23871</strong>. Sipas WhatsApp, aplikacioni nuk i kontrollonte plotësisht lidhjet e jashtme në mesazhet që vijnë si përgjigje nga reklamat «Click to WhatsApp», pra reklamat në Facebook ose Instagram që hapin një bisedë në WhatsApp. Një sulmues mund të përgatiste një mesazh të tillë me media nga një server i tij. Kur mesazhi shfaqej në bisedë, telefoni mund t\'i zbulonte atij serveri adresën IP.</p>
<p>WhatsApp shkruan se kjo mund të jetë keqpërdorur bashkë me disa mesazhe spam. Në këshillën e saj nuk thuhet që përdoruesi duhej të klikonte diçka: mjaftonte që mesazhi të shfaqej në bisedë.</p>

<h2>Pse ka rëndësi adresa IP</h2>
<p>Adresa IP nuk u jep sulmuesve mesazhet, fotot apo fjalëkalimet tuaja. Por ajo tregon afërsisht qytetin ose zonën ku ndodheni dhe kompaninë që ju jep internetin. Për hacker-at dhe për ata që ndjekin dikë, kjo është një pikënisje: për mesazhe më bindëse, për sulme të tjera ose për të ditur ku jeni.</p>

<h2>Kush preket</h2>
<ul>
<li>WhatsApp për Android, para versionit 2.26.17.4</li>
<li>WhatsApp Business për Android, para versionit 2.26.17.4</li>
</ul>
<p>Këshilla e WhatsApp përmend vetëm versionet për Android; aplikacioni për iPhone nuk përmendet.</p>

<h2>Pse po flitet tani</h2>
<p>WhatsApp e publikoi rregullimin në përditësimin e saj të nëntorit. Më 9 dhjetor, CISA e shtoi dobësinë në katalogun e saj të dobësive që dihet se po shfrytëzohen. Kur një dobësi futet në këtë listë, do të thotë se hacker-at e kanë përdorur tashmë në praktikë. Prandaj, nëse përditësimet automatike në telefonin tuaj janë të fikura, tani është koha t\'i ndizni.</p>
''',
 veprimi=['Hapni Google Play, kërkoni WhatsApp dhe shtypni «Përditëso» nëse ju del.', 'Bëni të njëjtën gjë për WhatsApp Business, nëse e përdorni.', 'Kontrolloni versionin te Cilësimet › Ndihma › Informacioni i aplikacionit: duhet të jetë 2.26.17.4 ose më i ri (emrat mund të ndryshojnë pak sipas versionit).', 'Aktivizoni përditësimet automatike në Google Play.', 'Mos u përgjigjni mesazheve-reklamë nga numra të panjohur dhe raportojini si spam.'],
),
dict(
 slug='google-mashtrimet-e-festave', foto='google-mashtrimet-festave.jpg',
 kredi=('rupixen','https://unsplash.com/@rupixen','https://unsplash.com/photos/person-using-laptop-computer-holding-card-Q59HmzK38eQ'),
 shkurt=['Hacker-at po përdorin AI për dyqane false, mesazhe me kode QR dhe video «deepfake».','Një video-telefonatë nuk vërteton më se personi është ai që thotë.','Mos jepni kurrë kode verifikimi dhe shkoni vetë te faqet zyrtare.'], etiketa='MASHTRIME',
 data_iso='2026-12-15', data_burimit='10 dhjetor 2026',
 titulli='Google: 5 mashtrimet që po shtohen këto festa, nga dyqanet false te videot «deepfake»',
 titulli_kartes='5 mashtrimet që po shtohen këto festa, sipas Google',
 pershkrimi='Google paralajmëron për mashtrime me kode QR, dashuri false me video «deepfake», numra të rremë ndihme dhe dyqane false festash. Ja si i dalloni.',
 hyrja='Ekipet e sigurisë së Google kanë publikuar paralajmërimin e tyre të fundit për mashtrimet online. Hacker-at po përdorin inteligjencën artificiale për të krijuar dyqane false, për të folur me viktimat si «të dashur» dhe madje për t\'u shfaqur në video me fytyrën e dikujt tjetër.',
 burimi=dict(emri='Google · The Keyword', titulli='Our latest fraud and scams advisory', autori='Laurie Richardson (Vice President, Trust & Safety, Google)', url='https://blog.google/innovation-and-ai/technology/safety-security/fraud-scams-advisory-december-2026/'),
 trupi='''
<h2>1. Mesazhe nga «banka» me kod QR</h2>
<p>Hacker-at krijojnë profile false biznesi në aplikacionet e mesazheve dhe dërgojnë mesazhe urgjente për «kredi bankare» ose detyrime të papaguara, me një kod QR bashkë. Kur e skanoni kodin ose hapni lidhjen, në telefon mund të futet një program që regjistron çfarë shkruani dhe shfaq dritare false të bankës për t\'ju vjedhur hyrjen.</p>
<p><strong>Si mbroheni:</strong> asnjë bankë apo operator i vërtetë nuk ju kërkon të skanoni një kod QR nga një mesazh i papritur për të «siguruar» llogarinë. Aty ku mundeni, kaloni te <em>passkey</em>-t (çelësat e kalimit).</p>

<h2>2. Dashuri false dhe video «deepfake»</h2>
<p>Rrjete mashtruesish përdorin AI për të shkruar mesazhe të personalizuara për javë të tëra, duke përdorur moshën, punën dhe familjen e viktimës. Kur viktima kërkon një video-telefonatë, ata përdorin programe që ndërrojnë fytyrën dhe zërin në kohë reale, për t\'u dukur si personi i rremë.</p>
<p><strong>Si mbroheni:</strong> sipas Google, një video-telefonatë e shkurtër <strong>nuk është më provë</strong> se dikush është ai që thotë. Ndërpriteni bisedën nëse ju shtyjnë të kaloni në një aplikacion tjetër, të ndani ekranin ose të dërgoni para për «investime».</p>

<h2>3. Numra të rremë të shërbimit të klientit</h2>
<p>Kur anulohet një fluturim, bllokohet një llogari banke ose vonon një pako, njerëzit kërkojnë në internet numrin e ndihmës. Hacker-at fusin numra të rremë në faqe të hakuara, në forume dhe në dokumente PDF të fshehura.</p>
<p><strong>Si mbroheni:</strong> merrni numrin vetëm nga faqja ose aplikacioni zyrtar i kompanisë. Një punonjës i vërtetë nuk ju kërkon kurrë të instaloni program për kontroll nga larg, të blini karta dhuratë ose t\'i jepni kodin e verifikimit në telefon.</p>

<h2>4. Karta juaj në telefonin e dikujt tjetër</h2>
<p>Faqe false të postës ose të pagesave mbledhin të dhënat e kartës dhe kodin e verifikimit nga banka. Me atë kod, hacker-i e shton kartën tuaj në portofolin dixhital të telefonit të tij dhe paguan me të në dyqane.</p>
<p><strong>Si mbroheni:</strong> mos e jepni kurrë kodin njëpërdorimësh (OTP) dhe mos e shkruani në një lidhje që ju erdhi papritur me SMS, email ose telefon.</p>

<h2>5. Mashtrimet e festave</h2>
<p>Në këtë periudhë, të njëjtat grupe kalojnë te mashtrimet sezonale: dyqane online false për dhuratat më të kërkuara, të ndërtuara shpejt me AI; njoftime false për pako me kod QR; dhe mesazhe që hiqen si zyra e tatimeve ose si kompania që paguan rrogat, për të vjedhur hyrjet dhe rimbursimet.</p>
<p><strong>Si mbroheni:</strong> shkoni vetë te faqja zyrtare e dyqanit, e korrierit ose e institucionit, në vend që të klikoni lidhje nga mesazhe urgjente. Para se të dhuroni për një fushatë bamirësie, verifikoni organizatën.</p>

<h2>Çfarë thotë Google për veten</h2>
<p>Google thotë se, pas një padie që ngriti në qershor 2026 bashkë me autoritetet amerikane kundër një rrjeti mashtrimi, u mbyllën mijëra faqe mashtruese dhe ekspozimi ndaj këtyre mesazheve ra me mbi 40%. Këto janë shifra të vetë Google. Kompania përmend edhe mbrojtjet e saj në Android, Gmail, Chrome dhe Google Messages, si zbulimin e mashtrimeve dhe Safe Browsing.</p>
''',
 veprimi=['Mos skanoni kode QR nga mesazhe të papritura.', 'Mos ia jepni askujt kodin e verifikimit, as «bankës» në telefon.', 'Numrat e ndihmës merrini vetëm nga faqja ose aplikacioni zyrtar.', 'Një video-telefonatë nuk vërteton se personi është i vërtetë.', 'Aktivizoni passkey-t aty ku ofrohen.'],
),
dict(
 slug='whatsapp-scam-alert', foto='whatsapp-scam-alert.jpg',
 kredi=('Brett Wharton','https://unsplash.com/@brettwharton','https://unsplash.com/photos/hand-holding-a-smartphone-displaying-a-text-message-conversation-vMuA-OoDReo'),
 shkurt=['Scam Alert ndalon bisedat e dyshimta nga numra të panjohur dhe ju paralajmëron.','Kontrolli bëhet vetëm në telefonin tuaj; mesazhet mbeten të enkriptuara.','Fillimisht vjen në vendet anglishtfolëse; për gjuhët e tjera pritet vitin e ardhshëm.'], etiketa='WHATSAPP', shtegu='WhatsApp',
 data_iso='2026-12-15', data_burimit='8 dhjetor 2026',
 titulli='WhatsApp do t\'ju paralajmërojë kur një i panjohur përpiqet t\'ju mashtrojë',
 titulli_kartes='WhatsApp do t\'ju paralajmërojë për mashtrimet',
 pershkrimi='WhatsApp ka nisur Scam Alert, një veçori që ndalon bisedat e dyshimta nga numra të panjohur dhe ju paralajmëron. Ja si funksionon dhe kur vjen.',
 hyrja='WhatsApp ka nisur të shpërndajë <strong>Scam Alert</strong>, një veçori e re që ju paralajmëron kur një mesazh nga dikush që nuk e njihni mund të jetë mashtrim. Kontrolli bëhet vetëm në telefonin tuaj dhe mesazhet mbeten të enkriptuara.',
 burimi=dict(emri='Blogu zyrtar i WhatsApp', titulli='Scam Alert: your new scam-spotting sidekick', autori='WhatsApp', url='https://blog.whatsapp.com/scam-alert-your-new-scam-spotting-sidekick',
   tjeter=('The Hacker News, Ravie Lakshmanan', 'https://thehackernews.com/2026/12/whatsapp-rolls-out-on-device-scam.html')),
 trupi='''
<h2>Çfarë ndodhi</h2>
<p>Më 8 dhjetor 2026, WhatsApp njoftoi se po nis Scam Alert, një veçori që e aktivizoni vetë. Kur ju shkruan një numër që nuk e keni në kontakte dhe mesazhi duket si mashtrim, <strong>biseda ndalet</strong> dhe ju shfaqet një paralajmërim me më shumë informacion: për shembull, nga cili vend po ju shkruan personi dhe nëse keni grupe të përbashkëta me të.</p>
<p>Pastaj vendosni ju: e <strong>bllokoni dhe e raportoni</strong> bisedën, ose e shënoni si bisedë që doni ta vazhdoni. Nëse paralajmërimi del gabimisht, bisedën mund ta shënoni si të besueshme.</p>
<p>Si shembuj mashtrimi, vetë WhatsApp përmend një numër të rastësishëm që premton para të lehta, ose një mesazh që thotë se një pako që nuk e keni porositur është bllokuar derisa të paguani një tarifë.</p>

<h2>Po privatësia?</h2>
<ul>
<li>Scam Alert punon <strong>tërësisht në telefonin tuaj</strong>.</li>
<li>Mesazhet mbeten të mbrojtura me enkriptim nga skaji në skaj: sipas WhatsApp, askush jashtë bisedës, as vetë WhatsApp, nuk mund t\'i lexojë.</li>
<li>Sipas inxhinierëve të Meta, asnjë përmbajtje nuk i dërgohet automatikisht WhatsApp-it, Meta-s apo palëve të treta.</li>
<li>Personi që ju shkruan <strong>nuk e sheh</strong> paralajmërimin.</li>
</ul>

<h2>Kur vjen në Shqipëri?</h2>
<p>WhatsApp po e nis fillimisht në vendet ku flitet gjerësisht anglisht dhe thotë se do ta zgjerojë në gjuhë të tjera vitin e ardhshëm. Pra, në telefonat në shqip mund të mos e shihni ende. Nëse keni të afërm që jetojnë në vende anglishtfolëse, tregojuni për të.</p>
<p>Për ta aktivizuar, kur t\'ju vijë: <strong>Cilësimet › Llogaria › Scam Alert</strong> (në anglisht: Settings › Account › Scam Alert).</p>
''',
 veprimi=['Kontrolloni te Cilësimet › Llogaria nëse e keni Scam Alert, dhe aktivizojeni.', 'Aktivizoni verifikimin me dy hapa te Cilësimet › Llogaria. WhatsApp e rekomandon si mbrojtje shtesë.', 'Te privatësia, zgjidhni kush mund t\'ju shtojë në grupe dhe heshtni thirrjet nga numra të panjohur.', 'Mos klikoni lidhje nga numra të panjohur dhe mos ia jepni askujt kodin 6-shifror të WhatsApp.'],
),
dict(
 slug='sim-swap-numri-i-telefonit', foto='sim-swap.jpg',
 kredi=('Brett Jordan','https://unsplash.com/@brett_jordan','https://unsplash.com/photos/o0kPG3RirHs'),
 shkurt=['Hacker-at bindin operatorin ta kalojë numrin tuaj në një kartë SIM që e kontrollojnë ata.','Kështu marrin kodet e bankës dhe të email-it që ju vijnë me SMS.','Mbrohuni me passkey ose me aplikacion autentifikimi, dhe telefononi menjëherë operatorin nëse telefoni mbetet papritur pa sinjal.'], etiketa='TELEFONI',
 data_iso='2026-12-15', data_burimit='8 dhjetor 2026',
 titulli='Hacker-at po «vjedhin» numrin e telefonit: si funksionon SIM swap dhe si mbroheni',
 titulli_kartes='Si e vjedhin hacker-at numrin e telefonit tuaj',
 pershkrimi='Qendra Kombëtare e Sigurisë Kibernetike e Britanisë shpjegon si hacker-at e kalojnë numrin tuaj në kartën e tyre SIM, për të marrë kodet e bankës dhe të email-it.',
 hyrja='Qendra Kombëtare e Sigurisë Kibernetike e Britanisë së Madhe (NCSC) paralajmëron për një mashtrim që nuk kërkon as që ju të klikoni diçka. Hacker-at e kalojnë numrin tuaj të telefonit në një kartë SIM ose eSIM që e kontrollojnë ata, dhe kështu marrin kodet që banka dhe email-i jua dërgojnë me SMS.',
 burimi=dict(emri='NCSC, Qendra Kombëtare e Sigurisë Kibernetike (Mbretëria e Bashkuar)', titulli='SIM swap fraud: how criminals use phone numbers to access your online accounts', autori='Caz M (NCSC Telecoms Security Consultant)', url='https://www.ncsc.gov.uk/blogs/sim-swap-fraud-how-criminals-use-phone-numbers-to-access-your-online-accounts'),
 trupi='''
<h2>Si funksionon</h2>
<p>Kalimi i numrit në një kartë të re është një shërbim i zakonshëm i operatorëve, për shembull kur humbni telefonin. Hacker-at e keqpërdorin këtë proces: <strong>hiqen si ju</strong> te operatori, duke përdorur të dhëna personale që i kanë marrë nga mashtrime të tjera, nga rrjedhje të dhënash ose nga ato që ndani në rrjetet sociale. NCSC përmend edhe sulme ndaj vetë operatorëve.</p>

<h2>Pse është kaq e rrezikshme</h2>
<p>Kur e kontrollojnë numrin tuaj, hacker-at marrin thirrjet dhe SMS-të tuaja: kodet njëpërdorimëshe, kodet e verifikimit me dy hapa, mesazhet për rivendosjen e fjalëkalimit dhe njoftimet e bankës. Kështu mund të hyjnë në email, në bankë dhe në rrjetet sociale, të ndryshojnë fjalëkalimet, të miratojnë pagesa dhe t\'ju bllokojnë jashtë llogarive tuaja.</p>
<p>NCSC thekson veçanërisht <strong>email-in</strong>: kur merret email-i, shpesh merren pas tij edhe shumë llogari të tjera.</p>

<h2>Shenjat paralajmëruese</h2>
<ul>
<li>Ju vjen njoftim për ndryshim të kartës SIM që nuk e keni kërkuar.</li>
<li>Telefoni papritur mbetet pa sinjal ose shfaq «Vetëm SOS», aty ku zakonisht keni rrjet.</li>
<li>Nuk ju vijnë thirrjet ose mesazhet që prisni.</li>
<li>Ju vijnë njoftime për ndryshim fjalëkalimi në shërbime ku nuk keni provuar të hyni.</li>
<li>Dilni papritur nga llogaritë tuaja online.</li>
</ul>

<h2>Si mbroheni</h2>
<ul>
<li><strong>Përdorni passkey-t</strong> (çelësat e kalimit) aty ku ofrohen. Ato ruhen në pajisjet tuaja dhe nuk dërgohen me SMS, ndaj nuk vidhen me numrin.</li>
<li>Për verifikimin me dy hapa, zgjidhni një <strong>aplikacion autentifikimi</strong> në vend të kodeve me SMS.</li>
<li>Përdorni fjalëkalime të ndryshme për llogaritë e rëndësishme, me ndihmën e një menaxheri fjalëkalimesh.</li>
<li><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> mendohuni mirë para se të ndani të dhëna personale online.</li>
<li>Mos ia jepni kurrë kodet e sigurisë dikujt që ju kontakton papritur.</li>
<li>Nëse nuk i bëni dot të gjitha menjëherë, filloni me <strong>bankën dhe email-in</strong>.</li>
</ul>
<p>Një sqarim i rëndësishëm nga NCSC: verifikimi me kod në SMS është ende <strong>më i sigurt se vetëm fjalëkalimi</strong>. Mos e çaktivizoni; kur të mundeni, kaloni te passkey-t ose te aplikacioni.</p>
<p><strong>Këshilla jonë:</strong> pyesni operatorin tuaj celular nëse ofron një fjalëkalim ose PIN shtesë para çdo ndryshimi të kartës SIM. Udhëzimi është britanik, por mashtrimi funksionon njësoj kudo.</p>
''',
 veprimi=['Telefononi menjëherë operatorin dhe thoni se dyshoni për SIM swap.', 'Siguroni llogaritë e rëndësishme, duke filluar nga email-i.', 'Ndryshoni fjalëkalimet e llogarive të prekura.', 'Kontrolloni nëse në llogaritë tuaja janë shtuar pajisje që nuk i njihni.', 'Lajmëroni bankën nëse rrezikohen llogaritë financiare, dhe denoncojeni në polici.'],
 veprimi_titulli='Nëse mendoni se ju ka ndodhur',
),
]

def fjale(s): return len(re.sub('<[^>]+>',' ',s).split())
def meta_lajmi(l):
    min_ = max(2, round((fjale(l['trupi'])+fjale(l['hyrja']))/200))
    return min_


def karta(l, rel_lajme, h='h3', rel_img=''):
    return f'''                    <a class="karta karta-lajmi shfaq" href="{rel_lajme}{l['slug']}.html">
                        <div class="karta-lajmi-foto"><img src="{rel_img}assets/img/lajme/{l['foto']}" alt="" loading="lazy" width="1200" height="630"></div>
                        <div class="karta-lajmi-trupi">
                            <p class="lajmi-meta"><span class="etiketa">{l['etiketa']}</span><span>{l['data_burimit']}</span><span>burimi: {html.escape(l['burimi']['emri'].split(',')[0])}</span></p>
                            <{h}>{html.escape(l['titulli_kartes'])}</{h}>
                            <p>{html.escape(l['pershkrimi'])}</p>
                            <span class="lexo-me-shume">Lexoni lajmin <span aria-hidden="true">→</span></span>
                        </div>
                    </a>'''

out = REPO/'lajme'; out.mkdir(exist_ok=True)
for l in LAJMET:
    url = f"{BAZA}lajme/{l['slug']}.html"
    b = l['burimi']
    tjeter = ''
    if b.get('tjeter'):
        tjeter = f'''\n            <p>Raportuar edhe nga: <a href="{b['tjeter'][1]}" target="_blank" rel="noopener">{html.escape(b['tjeter'][0])}</a></p>'''
    te_tjera = '\n'.join(f'''                <li><a href="{o['slug']}.html">{html.escape(o['titulli_kartes'])}<small>{o['data_burimit']} · {html.escape(o['burimi']['emri'].split(',')[0])}</small></a></li>''' for o in [o for o in LAJMET if o is not l][:4])
    veprimet = '\n'.join(f'                <li>{v}</li>' for v in l['veprimi'])
    shkurt = '\n'.join(f'                    <li>{v}</li>' for v in l['shkurt'])
    faqja = head(l['titulli'], l['pershkrimi'], '../', url, 'lajme/'+l['foto'], 'article', l['data_iso']) + koka_faqes('../') + f'''
    <main id="kryesore">
        <article class="artikulli">
            <header class="artikulli-koka">
                <p class="shtegu"><a href="../">Kreu</a> / <a href="./">Lajme</a> / {l.get('shtegu', l['etiketa'].capitalize())}</p>
                <p class="lajmi-meta"><span class="etiketa">{l['etiketa']}</span><span>{l['data_burimit']}</span><span>{meta_lajmi(l)} min lexim</span></p>
                <h1>{html.escape(l['titulli'])}</h1>
                <p class="hyrja">{l['hyrja']}</p>
            </header>
            <figure class="artikulli-foto">
                <img src="../assets/img/lajme/{l['foto']}" alt="" width="1200" height="630">
                <figcaption>{f'Foto: <a href="{l["kredi"][2]}" target="_blank" rel="noopener">{html.escape(l["kredi"][0])}</a> / {l["kredi"][3] if len(l["kredi"])>3 else "Unsplash"}' if l.get('kredi') else 'Ilustrim: Cyberilly'}</figcaption>
            </figure>
            <aside class="shkurt" aria-label="Në pak fjalë">
                <p class="kod-etikete">// në pak fjalë</p>
                <ul>
{shkurt}
                </ul>
            </aside>
            <div class="artikulli-teksti">
{l['trupi']}
            <section class="kutia-veprimit">
                <h2>{l.get('veprimi_titulli','Çfarë të bëni ju')}</h2>
                <ol>
{veprimet}
                </ol>
            </section>

            <footer class="kutia-burimit">
                <p class="kod-etikete">// burimi i lajmit</p>
                <p><strong>{html.escape(b['emri'])}</strong>: «<a href="{b['url']}" target="_blank" rel="noopener">{html.escape(b['titulli'])}</a>», {l.get('data_ne_burim', l['data_burimit'])}.</p>
                <p>Autori: {html.escape(b['autori'])}. Burimi është në anglisht; përkthimi dhe përmbledhja janë të Cyberilly. Publikuar te Cyberilly më {l.get('publikuar', PUBLIKUAR)}.</p>{tjeter}
            </footer>
            </div>

            <nav class="lajme-te-tjera" aria-label="Lajme të tjera">
                <h2>Lexoni edhe</h2>
                <ul>
{te_tjera}
                </ul>
            </nav>
        </article>
    </main>
''' + fundi_faqes('../')
    (out/f"{l['slug']}.html").write_text(shpjego(faqja), encoding='utf-8')

kartat = '\n'.join(karta(l, '', 'h2', '../') for l in LAJMET)
lista = head('Lajmet e sigurisë kibernetike, në shqip', 'Lajmet më të rëndësishme të sigurisë kibernetike nga bota, të shpjeguara shkurt në shqip: çfarë ndodhi, kë prek dhe çfarë duhet të bëni ju.', '../', BAZA+'lajme/', 'og-cyberilly.jpg') + koka_faqes('../') + f'''
    <main id="kryesore">
        <section class="seksion faqja-lajmeve">
            <div class="enve">
                <header class="seksion-koka shfaq">
                    <p class="kod-etikete">// lajme</p>
                    <h1 style="font-size:clamp(2.2rem,5vw,3.4rem)">Lajmet E <span class="gradient-teksti">Sigurisë</span>, Në Shqip</h1>
                    <p class="seksion-hyrja">Lajmet më të rëndësishme nga bota e sigurisë kibernetike, të shpjeguara shkurt: çfarë ndodhi, kë prek dhe çfarë duhet të bëni ju. Për çdo lajm tregojmë burimin.</p>
                </header>
                <div class="lista-lajmeve">
{kartat}
                </div>
            </div>
        </section>
    </main>
''' + fundi_faqes('../')
(out/'index.html').write_text(shpjego(lista), encoding='utf-8')

# Seksioni në kreu
seksioni = '''        <!-- ===================== LAJME ===================== -->
        <section class="seksion" id="lajme">
            <div class="enve">
                <header class="seksion-koka shfaq">
                    <p class="kod-etikete">// 05 · lajme</p>
                    <h2>Lajmet e <span class="gradient-teksti">sigurisë</span></h2>
                    <p class="seksion-hyrja">Çfarë ndodh në botën e sigurisë kibernetike, e shpjeguar shkurt në shqip: çfarë ndodhi, kë prek dhe çfarë duhet të bëni ju. Për çdo lajm tregojmë burimin.</p>
                </header>
                <div class="lista-lajmeve">
''' + '\n'.join(karta(l, 'lajme/') for l in LAJMET[:3]) + '''
                </div>
                <p class="te-gjitha-lajmet shfaq"><a class="btn btn-skeleti" href="lajme/">Të gjitha lajmet <span aria-hidden="true">→</span></a></p>
            </div>
        </section>

'''
idx = (REPO/'index.html').read_text(encoding='utf-8')
idx = re.sub(r'        <!-- ===================== LAJME ===================== -->.*?</section>\n\n', '', idx, flags=re.S)
anchor = '        <!-- ===================== ÇFARË PO VJEN ===================== -->'
assert idx.count(anchor) == 1
idx = idx.replace(anchor, seksioni + anchor)
(REPO/'index.html').write_text(shpjego(idx), encoding='utf-8')
print('gati:', [l['slug'] for l in LAJMET])
