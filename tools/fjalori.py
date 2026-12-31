# Fjalori i Cyberilly: çdo shkurtim, kompani, institucion, person ose term i huaj
# shpjegohet në shqip të thjeshtë ÇDO HERË që del në tekstin e faqes.
# Shkurtimet kanë edhe emrin e plotë; kompanitë dhe institucionet kanë lidhjen e faqes zyrtare.
# Shtoni këtu çdo emër a term të ri para se ta përdorni në një lajm, kuriozitet ose trend.
import re

def _l(url):
    return f' · <a href="{url}" target="_blank" rel="noopener">faqja zyrtare</a>'

# (shprehja e rregullt, shpjegimi në HTML, zëvendëso shpjegimin ekzistues?)
# Rendi ka rëndësi: shprehjet më të gjata para më të shkurtrave.
FJALORI = [
    # --- shkurtime teknike ---
    (r'AI', 'Artificial Intelligence: inteligjenca artificiale', True),
    (r'SMS', 'Short Message Service: mesazh i shkurtër me tekst në telefon', True),
    (r'PIN', 'Personal Identification Number: kodi personal me shifra', True),
    (r'Wi-Fi', 'lidhja me internetin pa kabllo', True),
    (r'PDF', 'Portable Document Format: lloj dokumenti që duket njësoj në çdo pajisje', True),
    (r'QR', 'Quick Response: kodi katror me pika që skanohet me kamerën e telefonit', True),
    (r'IP', 'Internet Protocol: numri që e dallon pajisjen tuaj në internet, si adresa e shtëpisë', True),
    (r'SIM swap', 'ndërrimi i kartës SIM: hacker-at e kalojnë numrin tuaj të telefonit në një kartë SIM të tyre', True),
    (r'SIM', 'Subscriber Identity Module: karta e vogël e operatorit që vendoset në telefon', True),
    (r'MFA fatigue', 'lodhja nga verifikimi', True),
    (r'MFA', 'Multi-Factor Authentication: verifikimi me shumë hapa, p.sh. fjalëkalimi dhe një kod në telefon', True),
    (r'VPN', 'Virtual Private Network: lidhje e koduar që e kalon trafikun tuaj përmes një serveri tjetër', True),
    (r'CVE(?:-\d{4}-\d+)?', 'Common Vulnerabilities and Exposures: numri zyrtar me të cilin regjistrohet çdo dobësi', True),
    (r'GPU', 'Graphics Processing Unit: karta grafike', True),
    (r'USB', 'Universal Serial Bus: porta dhe «çelësi» i vogël ku ruhen skedarë', True),
    (r'KB', 'kilobajt: njësi për madhësinë e të dhënave', True),
    (r'iOS(?: \d+(?:\.\d+)*)?', 'sistemi operativ i iPhone-it', True),
    (r'Harvard Mark II', 'një nga kompjuterët e parë, i ndërtuar në Universitetin e Harvardit në SHBA', True),
    (r'IBM PC', 'IBM Personal Computer: kompjuteri personal i kompanisë amerikane IBM', True),
    (r'[Kk]it(?:-?in?|et)? (?:phishing|vishing)', 'paketë e gatshme që hacker-at e përdorin për të ngritur faqe false dhe për t\'ju vjedhur fjalëkalimet e të dhënat', True),
    (r'[Kk]it(?:-?in?|et)?', 'paketë e gatshme me mjete për të mashtruar njerëzit', True),
    (r'[Vv]ishing', 'mashtrim me telefonatë: hacker-at ju telefonojnë dhe hiqen si bankë, polici ose kompani e njohur', True),
    (r'[Ss]mishing', 'mashtrim me SMS: mesazh që ju çon te një faqe false', True),
    (r'[Pp]hishing', 'mashtrim me mesazhe ose faqe false për t\'ju vjedhur fjalëkalimet dhe të dhënat', True),
    (r'[Mm]alware', 'program i dëmshëm', True),
    (r'[Ss]pam', 'mesazhe të padëshiruara', True),
    (r'[Pp]asskeys?', 'çelësat pa fjalëkalim: hyni me gjurmën e gishtit, me fytyrën ose me kodin e telefonit, pa shkruar fjalëkalim', True),
    (r'worm', 'krimb kompjuterik: program që përhapet vetë nga një kompjuter te tjetri. Emri vjen nga romani «The Shockwave Rider» i John Brunner (1975), ku një program i tillë quhej «krimb», sepse lëviz vetë nëpër rrjet si krimbi', True),
    # --- institucione ---
    (r'CISA', 'Cybersecurity and Infrastructure Security Agency: agjencia amerikane e sigurisë kibernetike' + _l('https://www.cisa.gov/'), True),
    (r'BSI', 'Bundesamt für Sicherheit in der Informationstechnik: zyra federale gjermane e sigurisë kibernetike' + _l('https://www.bsi.bund.de/'), True),
    (r'NCSC', 'National Cyber Security Centre: Qendra Kombëtare e Sigurisë Kibernetike e Britanisë' + _l('https://www.ncsc.gov.uk/'), True),
    (r'AKCESK', 'Autoriteti Kombëtar për Certifikimin Elektronik dhe Sigurinë Kibernetike i Shqipërisë', True),
    (r'FBI', 'Federal Bureau of Investigation: policia federale amerikane' + _l('https://www.fbi.gov/'), True),
    (r'NORAD', 'North American Aerospace Defense Command: komanda ushtarake që mbron qiellin e SHBA-së dhe të Kanadasë', True),
    (r'MIT', 'Massachusetts Institute of Technology: një nga universitetet më të njohura të teknologjisë në botë' + _l('https://www.mit.edu/'), True),
    (r'CTSS', 'Compatible Time-Sharing System: sistem që lejonte disa njerëz të përdornin të njëjtin kompjuter në të njëjtën kohë', True),
    (r'BBN', 'Bolt, Beranek and Newman: kompani amerikane që ndihmoi në ndërtimin e rrjetit nga lindi interneti', True),
    (r'Citizen Lab', 'laborator i Universitetit të Torontos që studion programet spiune' + _l('https://citizenlab.ca/'), True),
    # --- kompani ---
    (r'KPMG', 'Klynveld Peat Marwick Goerdeler, nga emrat e themeluesve: një nga katër kompanitë më të mëdha në botë për auditim dhe këshillim' + _l('https://kpmg.com/'), True),
    (r'Hoxhunt', 'kompani finlandeze që i trajnon punonjësit të dallojnë mashtrimet' + _l('https://hoxhunt.com/'), True),
    (r'Cloudflare', 'kompani amerikane që mbron dhe shpejton faqet e internetit' + _l('https://www.cloudflare.com/'), True),
    (r'Harris Poll', 'kompani amerikane sondazhesh' + _l('https://theharrispoll.com/'), True),
    (r'Alloy', 'kompani amerikane që i ndihmon bankat të verifikojnë klientët dhe të ndalin mashtrimet' + _l('https://www.alloy.com/'), True),
    (r'Deutsche Bank', 'banka më e madhe gjermane' + _l('https://www.db.com/'), True),
    (r'Root Evidence', 'kompani amerikane e sigurisë kibernetike, e themeluar në 2025, që studion cilat dobësi janë përdorur në sulme të ndodhura' + _l('https://rootevidence.com/'), True),
    (r'Bitdefender', 'kompani rumune antivirusi' + _l('https://www.bitdefender.com/'), True),
    (r'Gen(?: Digital)?', 'kompania që zotëron antiviruset Norton dhe Avast' + _l('https://www.gendigital.com/'), True),
    (r'WatchGuard', 'kompani amerikane e pajisjeve dhe programeve të sigurisë për bizneset' + _l('https://www.watchguard.com/'), True),
    (r'FIDO Alliance', 'Fast IDentity Online: grup kompanish që zhvillon hyrjen pa fjalëkalim' + _l('https://fidoalliance.org/'), True),
    (r'ESET', 'kompani sllovake e sigurisë kibernetike dhe antiviruseve' + _l('https://www.eset.com/'), True),
    (r'Kaspersky', 'kompani antivirusi me origjinë ruse' + _l('https://www.kaspersky.com/'), True),
    (r'ZeroBEC', 'kompani e sigurisë së email-it' + _l('https://zerobec.com/'), True),
    (r'Meta', 'kompania që zotëron Facebook, Instagram dhe WhatsApp' + _l('https://about.meta.com/'), True),
    (r'Adobe Sign', 'shërbimi i Adobe për nënshkrimin e dokumenteve online', True),
    (r'Adobe', 'kompani amerikane e programeve për dokumente dhe foto' + _l('https://www.adobe.com/'), True),
    (r'FireEye', 'kompani amerikane e sigurisë kibernetike', True),
    (r'Bloomberg Businessweek', 'revistë ekonomike amerikane', True),
    (r'MySpace', 'rrjeti social më i njohur para Facebook-ut', True),
    (r'Outlook', 'programi i email-it i Microsoft-it', True),
    (r'urlscan', 'shërbim online që kontrollon nëse një faqe interneti është e rrezikshme' + _l('https://urlscan.io/'), True),
    (r'Help Net Security', 'faqe lajmesh për sigurinë kibernetike' + _l('https://www.helpnetsecurity.com/'), True),
    (r'ARPANET', 'rrjeti ushtarak amerikan nga i cili lindi interneti', True),
    (r'Konami', 'kompani japoneze e lojërave video' + _l('https://www.konami.com/'), True),
    (r'Wizz Air', 'kompani ajrore me bileta të lira' + _l('https://wizzair.com/'), True),
    (r'Ruhr University Bochum', 'universitet në Gjermani', True),
    (r'Max Planck Institute', 'institut gjerman i kërkimeve shkencore', True),
    (r'Digital Equipment Corporation', 'kompani amerikane kompjuterash, e njohur si DEC', True),
    (r'DECSYSTEM-20', 'kompjuter i madh i kompanisë DEC', True),
    (r'WOPR', 'kompjuteri ushtarak i filmit', True),
    (r'NSDD-145', 'urdhër i presidentit amerikan për sigurinë e kompjuterëve', True),
    (r'VirusBlokAda', 'kompani antivirusi nga Bjellorusia', True),
    (r'Siemens', 'kompani gjermane që prodhon pajisje industriale' + _l('https://www.siemens.com/'), True),
    (r'Sony', 'kompani japoneze elektronike, prodhuesi i PlayStation' + _l('https://www.sony.com/'), True),
    (r'PlayStation Network', 'shërbimi online i lojërave të Sony-t', True),
    (r'OpenSSL', 'program falas që kodon lidhjet e sigurta të shumë faqeve të internetit', True),
    (r'Dyn', 'kompani amerikane që ndihmonte shfletuesit të gjenin adresat e faqeve', True),
    (r'Target', 'zinxhir i madh dyqanesh në SHBA', True),
    (r'Carnegie Mellon', 'universitet amerikan i njohur për informatikën', True),
    (r'iVerify', 'kompani amerikane që mbron telefonat nga programet spiune' + _l('https://www.iverify.com/'), True),
    (r'Khaleej Times', 'gazetë e njohur në Emiratet e Bashkuara Arabe', True),
    (r'Lockdown Mode', 'modalitet i iPhone-it që mbyll shumë funksione për t\'u mbrojtur nga sulmet e rralla e shumë të sofistikuara' + _l('https://support.apple.com/en-us/105120'), True),
    (r'iMessage', 'mesazhet e Apple mes pajisjeve iPhone', True),
    (r'Twitter', 'rrjeti social që sot quhet X', True),
    (r'[Bb]itcoin', 'kriptomonedha më e njohur: para digjitale pa bankë', True),
    (r'[Kk]redencial(?:et|eve|e)', 'emri i përdoruesit dhe fjalëkalimi për të hyrë në një sistem', True),
    (r'KFC Japan', 'dega japoneze e zinxhirit të restoranteve KFC' + _l('https://japan.kfc.co.jp/'), True),
    (r'Ponta', 'program japonez pikësh besnikërie për blerjet', True),
    (r'V Member', 'program japonez anëtarësie dhe pikësh', True),
    (r'Zimperium', 'kompani amerikane që mbron telefonat e bizneseve' + _l('https://www.zimperium.com/'), True),
    (r'Colonial Pipeline', 'kompania amerikane që drejton tubacionin më të madh të karburantit në SHBA', True),
    (r'Security Affairs', 'faqe lajmesh për sigurinë kibernetike', True),
    (r'Sublime Security', 'kompani amerikane që mbron email-in nga mashtrimet' + _l('https://sublime.security/'), True),
    (r'ScreenConnect', 'program që teknikët e përdorin për të kontrolluar një kompjuter nga larg' + _l('https://www.screenconnect.com/'), True),
    (r'ConnectWise', 'kompani amerikane e programeve për teknikët e informatikës' + _l('https://www.connectwise.com/'), True),
    (r'Paperless Post', 'shërbim online për ftesa dhe kartolina' + _l('https://www.paperlesspost.com/'), True),
    (r'Wired', 'revistë amerikane për teknologjinë' + _l('https://www.wired.com/'), True),
    (r'Fiat Chrysler', 'grup prodhuesish makinash, pronar i markës Jeep, sot pjesë e Stellantis', True),
    (r'Uconnect', 'sistemi i radios, hartës dhe internetit në makinat e Fiat Chrysler', True),
    (r'Jeep Cherokee', 'model makine i markës amerikane Jeep', True),
    (r'PaperCut NG/MF', 'programi i PaperCut për menaxhimin e printerëve në zyra, shkolla dhe institucione' + _l('https://www.papercut.com/'), True),
    (r'PaperCut', 'kompani australiane e programeve për menaxhimin e printerëve në zyra dhe shkolla' + _l('https://www.papercut.com/'), True),
    (r'Check Point Research', 'ekipi i studiuesve të kompanisë izraelite të sigurisë Check Point' + _l('https://research.checkpoint.com/'), True),
    (r'DDoS', 'Distributed Denial of Service: shumë kompjuterë njëkohësisht mbushin një faqe me kërkesa derisa ajo nuk hapet më', True),
    (r'reverse proxy', 'server ndërmjetës që merr kërkesat nga interneti dhe ia kalon serverit të brendshëm', True),
    (r'UTC', 'Coordinated Universal Time: ora botërore e referencës, një orë më pak se ora e Shqipërisë në dimër', True),
    (r'Govee Home', 'aplikacioni i Govee për të drejtuar dritat dhe pajisjet e shtëpisë nga telefoni', True),
    (r'Govee', 'kompani kineze që prodhon drita dhe pajisje «smart» për shtëpinë' + _l('https://www.govee.com/'), True),
    (r'Yotpo', 'kompani e programeve të marketingut për dyqanet online' + _l('https://www.yotpo.com/'), True),
    (r'Apexx', 'platformë për pagesat online', True),
    (r'Runa', 'kompani e kartave të dhuratave digjitale', True),
    (r'TM Lewin', 'markë britanike këmishash dhe kostumesh', True),
    (r'Liverpool FC', 'klubi i futbollit Liverpool', True),
    (r'Wimbledon', 'turneu i njohur i tenisit në Londër', True),
    (r'Ann Summers', 'zinxhir britanik dyqanesh me të brendshme', True),
    (r'Travelodge', 'zinxhir britanik hotelesh me çmime të ulëta', True),
    (r'Gumtree', 'faqe britanike njoftimesh për blerje dhe shitje', True),
    (r'New Look', 'zinxhir britanik dyqanesh veshjesh', True),
    (r'Ryanair', 'kompani ajrore irlandeze me çmime të ulëta', True),
    (r'Jet2', 'kompani ajrore britanike', True),
    (r'Virgin Atlantic', 'kompani ajrore britanike', True),
    (r'Tesco', 'zinxhiri më i madh i supermarketeve në Britani', True),
    (r'Boots', 'zinxhir britanik farmacish', True),
    (r"Sainsbury's", 'zinxhir britanik supermarketesh', True),
    (r'Marks &amp; Spencer|Marks & Spencer', 'zinxhir britanik dyqanesh veshjesh dhe ushqimesh', True),
    (r'John Lewis', 'zinxhir britanik dyqanesh të mëdhenj', True),
    (r'McAfee', 'kompani amerikane e programeve antivirus' + _l('https://www.mcafee.com/'), True),
    (r'Temu', 'dyqan online kinez me çmime të ulëta', True),
    (r'Marriott', 'zinxhir amerikan hotelesh, një nga më të mëdhenjtë në botë', True),
    (r'Starwood', 'zinxhir hotelesh që Marriott e bleu', True),
    (r'ICO', "Information Commissioner's Office: autoriteti britanik për mbrojtjen e të dhënave personale", True),
    (r'LimoLane', 'emri që LastPass i dha kësaj fushate phishing', True),
    (r'AOL', 'America Online: kompani amerikane interneti dhe email-i, shumë e njohur në vitet 1990–2000', True),
    (r'The New York Times', 'gazetë e njohur amerikane', True),
    (r'LastPass', 'aplikacion që ruan fjalëkalimet' + _l('https://www.lastpass.com/'), True),
    (r'AirDrop', 'funksioni i Apple për të dërguar skedarë me valë te pajisjet afër', True),
    (r'Calif', 'kompani kërkimesh për sigurinë kibernetike', True),
    (r'Internet Explorer', 'shfletuesi i vjetër i Microsoft-it, sot i zëvendësuar nga Edge', True),
    (r'Gmail', 'shërbimi i email-it i Google-it', True),
    (r'Sophos', 'kompani britanike e sigurisë kibernetike' + _l('https://www.sophos.com/'), True),
    (r'[Rr]ansomware', 'skedarët peng për pagesë', True),
    (r'Ivanti', 'kompani amerikane e programeve për menaxhimin e kompjuterëve dhe të ndihmës teknike në kompani' + _l('https://www.ivanti.com/'), True),
    (r'ITSM', 'IT Service Management: platformë për help desk dhe kërkesat për ndihmë teknike në një kompani', True),
    (r'help desk', 'zyra e ndihmës teknike', True),
    (r'Microsoft 365', 'paketa e Microsoft-it me email, Word, Excel, Teams dhe ruajtje në cloud', True),
    (r'Lapsus\$', 'grup hacker-ash, kryesisht të rinj, që sulmoi kompani të mëdha teknologjie në 2021–2022', True),
    (r'Uber', 'aplikacion amerikan për taksi dhe dërgesa', True),
    (r'Nvidia', 'kompani amerikane që prodhon procesorë grafikë', True),
    (r'Samsung', 'kompani koreano-jugore e telefonave dhe elektronikës', True),
    (r'MOVEit', 'program që kompanitë e përdorin për të dërguar skedarë të mëdhenj në mënyrë të sigurt', True),
    (r'Clop', 'grup ransomware i njohur për vjedhjen e të dhënave në masë', True),
    (r'Progress Software', 'kompani amerikane e programeve, prodhuesja e MOVEit', True),
    (r'TechCrunch', 'faqe e njohur amerikane lajmesh për teknologjinë', True),
    (r'macOS', 'sistemi operativ i kompjuterëve Mac', True),
    (r'Linux', 'sistem operativ falas, i përdorur shumë në serverë', True),
    (r'Citrix Endpoint Management', 'shërbimi i Citrix për menaxhimin e telefonave dhe laptopëve të punonjësve', True),
    (r'Citrix', 'kompani amerikane e programeve për punën në distancë dhe menaxhimin e pajisjeve' + _l('https://www.citrix.com/'), True),
    (r'XenMobile Server', 'versioni i Citrix Endpoint Management që kompania e mban në serverat e vet', True),
    (r'XZ Utils', 'program i vogël me kod të hapur për ngjeshjen e skedarëve, i pranishëm në shumë sisteme Linux', True),
    (r'SSH', 'Secure Shell: mënyrë e sigurt për t\'u lidhur dhe për të punuar në një kompjuter nga larg', True),
    (r'token-at|token', 'kod i përkohshëm që një program e përdor në vend të fjalëkalimit', True),
    (r'Chaos Communication Congress', 'konferenca vjetore e Chaos Computer Club, shoqatës gjermane të ekspertëve të sigurisë kibernetike' + _l('https://events.ccc.de/'), True),
    (r'Request Tracker', 'program për menaxhimin e kërkesave dhe të email-eve me klientët', True),
    (r'The Record', 'faqe lajmesh për sigurinë kibernetike, e Recorded Future' + _l('https://therecord.media/'), True),
    (r'PhishEye', 'kompani që gjurmon faqet e phishing-ut' + _l('https://phisheye.com/'), True),
    (r'Vercel', 'kompani amerikane që ofron hapësirë për faqe interneti' + _l('https://vercel.com/'), True),
    (r'GitHub Pages', 'shërbimi falas i GitHub për të vendosur faqe interneti', True),
    (r'Apple II', 'një nga kompjuterët e parë personalë të Apple, nga viti 1977', True),
    (r'disketat', 'disqe të vogla magnetike për ruajtjen e skedarëve, para USB-ve', True),
    (r'iCloud Keychain', 'vendi ku iPhone ruan fjalëkalimet tuaja, i sinkronizuar me llogarinë Apple', True),
    (r'Apple Notes', 'aplikacioni i shënimeve në iPhone', True),
    (r'Citibank', 'bankë e madhe amerikane' + _l('https://www.citi.com/'), True),
    (r'Jamf', 'kompani amerikane që menaxhon dhe mbron pajisjet Apple' + _l('https://www.jamf.com/'), True),
    (r'NCC Group', 'kompani britanike e sigurisë kibernetike' + _l('https://www.nccgroup.com/'), True),
    # --- persona ---
    (r'Kevin Mitnick', 'hacker amerikan, 1963–2023', True),
    (r'Vladimir Levin', 'programues rus i dënuar në SHBA për një vjedhje bankare në internet', True),
    (r'Rich Skrenta', 'programues amerikan', True),
    (r'Andres Freund', 'inxhinier softueri që punonte në Microsoft', True),
    (r'Sammy Azdoufal', 'studiues i sigurisë që gjen dobësi në pajisjet «smart» të shtëpisë', True),
    (r'Anna Kournikova', 'tenistja e njohur ruse', True),
    (r'Charlie Miller', 'studiues amerikan i sigurisë kibernetike', True),
    (r'Chris Valasek', 'studiues amerikan i sigurisë kibernetike', True),
    (r'Andy Greenberg', 'gazetar amerikan që shkruan për sigurinë kibernetike', True),
    (r'Barack Obam(?:a|ës|ën)', 'presidenti i SHBA-së në vitet 2009–2017', True),
    (r'Joe Biden', 'në atë kohë kandidat për president të SHBA-së, president në vitet 2021–2025', True),
    (r'Elon Musk', 'drejtuesi i kompanive Tesla dhe SpaceX', True),
    (r'Bill Gates', 'themeluesi i Microsoft-it', True),
    (r'Grace Hopper', 'shkencëtare kompjuterike e Marinës amerikane', True),
    (r'Nevil Maskelyne', 'magjistar dhe shpikës britanik', True),
    (r'Gary Thuerk', 'punonjës marketingu i kompanisë DEC', True),
    (r'Ronald Reagan', 'presidenti i SHBA-së në vitet 1981–1989', True),
    (r'Robert Tappan Morris', 'student amerikan i informatikës, sot profesor në MIT', True),
    (r'Sergey Ulasen', 'studiues bjellorus i antiviruseve', True),
    (r'Brian Krebs', 'gazetar amerikan i sigurisë kibernetike' + _l('https://krebsonsecurity.com/'), True),
    (r'Amjad Farooq Alvi', 'programues pakistanez që, bashkë me vëllanë Basit, krijoi virusin Brain', True),
    (r'Jim Reid', 'drejtues i studimeve makroekonomike në Deutsche Bank', True),
    (r'Samy Kamkar', 'programues amerikan, sot studiues i njohur i sigurisë', True),
    (r'Guglielmo Marconi', 'shpikësi italian i radios', True),
    (r'Peter Steiner', 'karikaturist amerikan', True),
    (r'Yevgeniy Nikulin', 'hacker rus', True),
    (r'Ray Tomlinson', 'inxhinieri amerikan që shpiku email-in', True),
    (r'Bob Thomas', 'inxhinier amerikan i kompanisë BBN', True),
]

_SUFIKS = r'(?:-[a-zëç]+)?'  # p.sh. VPN-ja, Meta-s, PIN-in
_REGEX = [(re.compile(r'(?<![\w\-«])(' + p + _SUFIKS + r')(?![\w])(?!\.\w)'), s, z) for p, s, z in FJALORI]
_KAPERCE = {'title', 'script', 'style', 'button', 'label', 'code', 'kbd',
            'figcaption', 'nav', 'footer', 'em', 'i', 'option', 'textarea', 'svg', 'time'}
_SHPJEGUAR = re.compile(r'^(?:\s*</(?:strong|b)>)?\s*\(<em>')

def _ne_tekst(tekst, pas, ne_strong=False, pa_link=False):
    """Shton shpjegimet në një copë teksti. `pas` është HTML-ja që vjen pas tekstit.
    Kthen (teksti, shpjegimi_per_pas_strong)."""
    pezull, ruajtur = '', []
    def vend(x):  # shpjegimi ruhet jashtë tekstit, që të mos marrë vetë shpjegime të tjera
        ruajtur.append(x); return f'\x00{len(ruajtur)-1}\x00'
    for rx, shp, zev in _REGEX:
        if pa_link: shp = re.sub(r' · <a .*?</a>', '', shp)  # brenda një lidhjeje nuk fusim lidhje tjetër
        rez, poz = [], 0
        for m in rx.finditer(tekst):
            fundi = m.end()
            if _SHPJEGUAR.match(tekst[fundi:] + pas):
                continue
            rez.append(tekst[poz:m.start()]); rez.append(vend(m.group(0))); poz = fundi  # termi ruhet, që termat më të shkurtër të mos e ndajnë
            if ne_strong and fundi == len(tekst):
                if not _SHPJEGUAR.match(pas): pezull = f' (<em>{shp}</em>)'
            else:
                rez.append(f' (<em>{vend(shp)}</em>)')
        rez.append(tekst[poz:]); tekst = ''.join(rez)
    tekst = re.sub(r'\x00(\d+)\x00', lambda m: ruajtur[int(m.group(1))], tekst)
    return tekst, pezull

_BOSH = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'use', 'path', 'wbr'}

_PERJASHTO = re.compile(r'id="kuizi"|class="[^"]*(?:meta|shtegu|burim|kredi|etiket|kod-etikete)[^"]*"')

def shpjego(faqja, fillimi='<main', fundi='</main>'):
    """Shton shpjegimet e fjalorit në tekstin brenda <main>, jashtë etiketave dhe elementeve të kapërcyera."""
    i = faqja.find(fillimi); j = faqja.rfind(fundi)
    if i < 0 or j < 0: return faqja
    pjesa = faqja[i:j]
    for p, _, zev in FJALORI:  # hiq shpjegimet e vjetra të termave që kanë formë të re të përbashkët
        if zev:
            pjesa = re.sub(r'(?<![\w\-«])(' + p + _SUFIKS + r')\s*\(<em>(?:(?!</em>).)*</em>\)', r'\1', pjesa, flags=re.S)
    copat = re.split(r'(<[^>]+>)', pjesa)
    stiva, dalja, pezull = [], [], ''
    for k, c in enumerate(copat):
        if c.startswith('<'):
            m = re.match(r'<\s*(/?)\s*([a-zA-Z0-9]+)', c)
            dalja.append(c)
            if not m: continue
            emri = m.group(2).lower()
            if m.group(1):
                if any(e == emri for e, _ in stiva):
                    while stiva and stiva.pop()[0] != emri: pass
                if emri in ('strong', 'b') and pezull:
                    dalja.append(pezull); pezull = ''
            elif not c.endswith('/>') and emri not in _BOSH:
                stiva.append((emri, bool(_PERJASHTO.search(c))))
        else:
            if not c.strip() or any(e in _KAPERCE or x for e, x in stiva):
                dalja.append(c); continue
            pas = ''.join(copat[k+1:k+4])
            ne_strong = bool(stiva) and stiva[-1][0] in ('strong', 'b')
            t, pz = _ne_tekst(c, pas, ne_strong, any(e == 'a' for e, _ in stiva))
            dalja.append(t); pezull = pz or pezull
    return faqja[:i] + ''.join(dalja) + faqja[j:]
