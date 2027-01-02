# Ndërton faqet e njohurive: kuriozitete/, viruset/, kod-i-hapur/, konfigurimi/, plus sitemap.xml
import sys, re, html
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from common import *
from fjalori import shpjego

def m(s):  # shtegu i menysë në telefon/kompjuter
    return f'<span class="shtegu-menuse">{s}</span>'

def faqe(dosja, titulli, pershkrimi, shtegu, etiketa, h1, hyrja, trupi, permbajtja=None, foto=None, kredi=None, fundi=''):
    url = f'{BAZA}{dosja}/'
    tab = ''
    if permbajtja:
        tab = '\n            <nav class="permbajtja" aria-label="Përmbajtja">\n' + '\n'.join(
            f'                <a href="#{a}">{html.escape(t)}</a>' for a, t in permbajtja) + '\n            </nav>'
    fig = ''
    if foto:
        fig = f'''
            <figure class="artikulli-foto">
                <img src="../assets/img/{foto}" alt="" width="1200" height="630">
                <figcaption>Foto: <a href="{kredi[1]}" target="_blank" rel="noopener">{html.escape(kredi[0])}</a> / Unsplash</figcaption>
            </figure>'''
    faqja = head(titulli, pershkrimi, '../', url, foto or 'og-cyberilly.jpg') + koka_faqes('../', False, dosja) + f'''
    <main id="kryesore">
        <article class="artikulli">
            <header class="artikulli-koka">
                <p class="shtegu"><a href="../">Kreu</a> / {shtegu}</p>
                <p class="lajmi-meta"><span class="etiketa">{etiketa}</span><span>përditësuar më 19 dhjetor 2026</span></p>
                <h1>{h1}</h1>
                <p class="hyrja">{hyrja}</p>
            </header>{fig}{tab}
            <div class="artikulli-teksti">
{trupi}
{fundi}
            </div>
        </article>
    </main>
''' + fundi_faqes('../')
    d = REPO / dosja; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(shpjego(faqja), encoding='utf-8')

# ---------------------------------------------------------------- KURIOZITETE
KUR = [
 ('1834', 'Sulmi para kompjuterëve: si u «hakua» telegrafi në 1834', 'Nga viti 1834 deri në 1836, dy biznesmenë nga Bordeaux, vëllezërit François dhe Louis-Joseph Blanc, përdorën fshehurazi telegrafin optik Chappe, rrjetin e kullave me krahë sinjalizues që përshkonte Francën, për të marrë çmimet e Bursës së Parisit para të gjithëve. Për këtë paguan disa nëpunës të telegrafit. U zbuluan në 1836 dhe kaluan kohë në burg duke pritur gjyqin, por u shpallën të pafajshëm, sepse asnjë ligj nuk e ndalonte atë që kishin bërë. Megjithatë, u desh të paguanin një gjobë për korruptimin e nëpunësve. Mësimi vlen edhe sot: rrjeti më i mirë dobësohet kur blihen njerëzit që e drejtojnë.', 'Wikipedia: Chappe telegraph', 'https://en.wikipedia.org/wiki/Chappe_telegraph', 'foto-1834.jpg', ('Van Der Meulen Christofle, CC0', 'https://commons.wikimedia.org/wiki/File:T%C3%A9l%C3%A9graphe_optique_de_Chappe.jpg', 'Wikimedia Commons')),
 ('1903', 'Sulmi i parë «pa tel» ndodhi para kompjuterëve', 'Në vitin 1903, Guglielmo Marconi po prezantonte telegrafin pa tel dhe pretendonte se ai ofronte komunikim «të sigurt dhe privat». Magjistari dhe shpikësi britanik Nevil Maskelyne, kundërshtar publik i Marconit, u fut në demonstrimin e tij dhe transmetoi mesazhin e vet, për ta bërë këtë pretendim të dukej qesharak. Shpesh përmendet si një nga rastet e para të hakimit, më shumë se gjysmë shekulli para internetit.', 'Wikipedia: Nevil Maskelyne', 'https://en.wikipedia.org/wiki/Nevil_Maskelyne_(magician)', 'foto-1903.jpg', ('Reza Amiri', 'https://unsplash.com/photos/k9rwcGU_NcY', 'Unsplash')),
 ('1947', 'Defekti i parë «i vërtetë» ishte një molë', 'Rreth vitit 1947, inxhinierët e kompjuterit Harvard Mark II gjetën një molë të ngecur në makinë. E ngjitën në ditarin e punës me shënimin «First actual case of bug being found», pra «rasti i parë i vërtetë që u gjet një bug». Shakaja qëndron te fjala «i vërtetë»: inxhinierët i quanin «bug» (<em>defekt në makinë ose në program</em>) defektet edhe më parë. Historinë e bëri të njohur admiralja e Marinës amerikane Grace Hopper, një nga pionieret e programimit.', 'Wikipedia: Software bug', 'https://en.wikipedia.org/wiki/Software_bug', 'foto-1947.jpg', ('U.S. Navy, domen publik', 'https://commons.wikimedia.org/wiki/File:First_Computer_Bug,_1947.jpg', 'Wikimedia Commons')),
 ('1961', 'Fjalëkalimi i parë në kompjuter', 'Sistemi CTSS, që u prezantua në MIT në vitin 1961, ishte sistemi i parë kompjuterik me hyrje me fjalëkalim. Kur shkruanit komandën e hyrjes, ai ju kërkonte fjalëkalimin dhe, sipas udhëzuesit të tij, «fikte mekanizmin e shtypjes, nëse ishte e mundur», që askush të mos e lexonte në letër. Ideja është e njëjta edhe sot: fjalëkalimi nuk duhet të shfaqet kurrë në ekran.', 'Wikipedia: Password', 'https://en.wikipedia.org/wiki/Password'),
 ('1971', 'Programi i parë që udhëtoi nëpër rrjet: «Më kap po munde»', 'Në vitin 1971, Bob Thomas nga kompania BBN shkroi Creeper, një program që lëvizte nga një kompjuter te tjetri në ARPANET, paraardhësin e internetit. Në ekran shfaqte mesazhin «I\'M THE CREEPER : CATCH ME IF YOU CAN». Nuk dëmtonte asgjë. Një vit më vonë, Ray Tomlinson krijoi Reaper, një program që udhëtonte në rrjet për ta fshirë Creeper-in. Mund ta quajmë paraardhësin e antiviruseve.', 'Wikipedia: Creeper and Reaper', 'https://en.wikipedia.org/wiki/Creeper_and_Reaper', 'foto-1971.jpg', ('Joe Mabel, CC BY-SA 3.0', 'https://commons.wikimedia.org/wiki/File:LCM_-_DEC_PDP-10_-_01.jpg', 'Wikimedia Commons')),
 ('1978', 'Spam-i i parë', 'Më 3 maj 1978, rreth 400 përdorues të ARPANET, paraardhësit të internetit, morën të njëjtin mesazh: një ftesë për prezantimin e kompjuterëve të rinj DECSYSTEM-20 të kompanisë Digital Equipment Corporation. E shkroi tregtari Gary Thuerk dhe e dërgoi inxhinieri Carl Gartley nga llogaria e tij. Thuhet se solli shitje prej 13 milionë dollarësh, por reagimet ishin pothuajse të gjitha negative, dhe Thuerk premtoi të mos e përsëriste.', 'Wikipedia: History of email spam', 'https://en.wikipedia.org/wiki/History_of_email_spam', 'foto-1978.jpg', ('Brett Jordan', 'https://unsplash.com/photos/LPZy4da9aRo', 'Unsplash')),
 ('1982', 'Elk Cloner: virusi i parë që u përhap «në botën reale» ishte një shaka shkolle', 'Në vitin 1982, Rich Skrenta, një nxënës 15-vjeçar në Pensilvani, shkroi si shaka Elk Cloner, një nga viruset e para kompjuterike që u përhap jashtë laboratorit. Fshihej në disketat me lojëra për kompjuterët Apple II dhe kopjohej te çdo disk tjetër që futej në një kompjuter të infektuar. Në çdo herë të 50-të që nisej loja, në vend të saj shfaqej një poezi për virusin. Nuk prishte gjë me qëllim, por u përhap shpejt mes miqve, sepse njerëzit i shkëmbenin lojërat pa e menduar. Mësimi: edhe sot, skedarët dhe lojërat që shkëmbejmë mes njëri-tjetrit janë rruga më e lehtë për viruset, prandaj shkarkoni vetëm nga burime zyrtare.', 'Wikipedia: Elk Cloner', 'https://en.wikipedia.org/wiki/Elk_Cloner'),
 ('1983', 'WarGames: filmi që e bëri presidentin të pyeste për sigurinë e kompjuterave', 'Më 3 qershor 1983 doli në kinematë amerikane «WarGames» (<em>Lojëra lufte</em>). Në film, David, një nxënës i shkollës së mesme dhe hacker, hyn pa e ditur në WOPR, kompjuterin e NORAD-it, duke gjetur fjalëkalimin: emrin e djalit të krijuesit, «Joshua». Ai nis lojën «Global Thermonuclear War» (<em>Luftë bërthamore globale</em>) dhe gati shkakton një luftë të vërtetë. Në fund, kompjuteri arrin në përfundimin se «e vetmja lëvizje fituese është të mos luash». Presidenti Ronald Reagan e pa filmin dhe urdhëroi një rishikim të sigurisë kombëtare. Brenda një jave, shefat e ushtrisë iu përgjigjën: «Po, një skenar i tillë ishte teknikisht i mundur.» Sipas Wikipedia-s, ky interes i Reagan-it çoi 18 muaj më vonë te NSDD-145, direktiva e parë presidenciale për sigurinë e kompjuterave. Mësimi vlen edhe sot: një fjalëkalim që gjendet lehtë, si emri i një fëmije, nuk mbron asgjë.', 'Wikipedia: WarGames', 'https://en.wikipedia.org/wiki/WarGames'),
 ('1986', 'Virusi i parë për kompjuterin personal kishte adresën e autorëve', 'Më 19 janar 1986, vëllezërit Basit dhe Amjad Farooq Alvi nga Lahore e Pakistanit lëshuan Brain, që konsiderohet virusi i parë kompjuterik për kompjuterët personalë IBM PC dhe të ngjashmit. Ai fshihej në boot sector (<em>pjesën e nisjes</em>) të floppy disk-ave (<em>disketave</em>). Brenda kishte mesazhin «Welcome to the Dungeon» («Mirë se vini në birucë»), adresën e tyre dhe tre numra telefoni. Vëllezërit thanë se e shkruan për të ndaluar kopjimin e paligjshëm të programit të tyre mjekësor. Por virusi u përhap shumë më larg nga sa prisnin, dhe linjat e tyre telefonike u mbushën me thirrje nga Britania, SHBA-ja dhe vende të tjera, nga njerëz që u kërkonin t\'ua pastronin kompjuterët.', 'Wikipedia: Brain (computer virus)', 'https://en.wikipedia.org/wiki/Brain_(computer_virus)', 'foto-1986.jpg', ('Andrius.v, CC BY 3.0', 'https://commons.wikimedia.org/wiki/File:White_5.25-inch_floppy_disk_(front).jpg', 'Wikimedia Commons')),
 ('1988', 'Krimbi që «ndali» internetin e hershëm', 'Më 2 nëntor 1988, studenti Robert Tappan Morris lëshoi një worm që kopjonte veten nga një kompjuter te tjetri. Për shkak të një gabimi, ai i infektonte të njëjtat makina shumë herë dhe i ngadalësonte derisa nuk punonin më. Zakonisht thuhet se u prekën rreth 6 000 kompjuterë, një pjesë e madhe e internetit të asaj kohe. Morris u bë i pari që u dënua në SHBA sipas ligjit të vitit 1986 për krimet kompjuterike.', 'Wikipedia: Morris worm', 'https://en.wikipedia.org/wiki/Morris_worm'),
 ('1989', 'Ransomware (<em>skedarët peng për pagesë</em>) ka lindur me disketë', 'Në vitin 1989, një disketë me titullin «AIDS Information Introductory Diskette» iu dërgua me postë anëtarëve të një liste adresash. Programi në të numëronte sa herë ndizej kompjuteri dhe, pas 90 ndezjeve, fshihte dosjet dhe ngatërronte emrat e skedarëve në diskun C:. Pastaj kërkonte që përdoruesi «të rinovonte licencën» duke dërguar 189 dollarë në një kuti postare në Panama. Ky është shembulli i parë i dokumentuar i ransomware (<em>skedarët peng për pagesë</em>). Më vonë u krijuan programe falas që i kthenin skedarët pa paguar asgjë.', 'Wikipedia: AIDS (Trojan horse)', 'https://en.wikipedia.org/wiki/AIDS_(Trojan_horse)'),
 ('1990', 'Si hyri dikush në kutinë postare të princit dhe pse nuk ishte krim', 'Në vitet 1984–1985, dy britanikë, Robert Schifreen dhe Stephen Gold, hynë me kompjuterët e shtëpisë në Prestel, një shërbim i hershëm online i kompanisë telefonike britanike BT, duke përdorur të dhënat e hyrjes së një punonjësi. Aty arritën deri te kutia e mesazheve personale e Princit Philip, bashkëshortit të mbretëreshës Elizabeth II. U dënuan me gjoba, por në apel u shpallën të pafajshëm dhe në vitin 1988 gjykata më e lartë e vendit e la në fuqi pafajësinë: ligji i kohës nuk e parashikonte si krim hyrjen pa leje në një kompjuter. Për ta mbyllur këtë boshllëk, Britania miratoi në 1990 Computer Misuse Act (<em>ligji për keqpërdorimin e kompjuterëve</em>), që hyri në fuqi më 29 gusht 1990 dhe e bëri krim hyrjen pa leje në sistemet e të tjerëve. Mësimi: një fjalëkalim i dobët ose i parë nga dikush tjetër mjafton për të hapur dyert; përdorni fjalëkalime të gjata dhe verifikimin me dy hapa.', 'Wikipedia: Computer Misuse Act 1990', 'https://en.wikipedia.org/wiki/Computer_Misuse_Act_1990'),
 ('1991', 'PGP: kodimi që qeveria amerikane e trajtoi si armë', 'Në vitin 1991, programuesi amerikan Phil Zimmermann, aktivist kundër armëve bërthamore, krijoi PGP (Pretty Good Privacy, <em>privatësi mjaft e mirë</em>), një program falas për të koduar email-et dhe skedarët që vetëm marrësi t\'i lexonte. Ai ua dha disa miqve, që e hodhën në internet, dhe programi u përhap shpejt në gjithë botën. Por në atë kohë ligjet amerikane e trajtonin kodimin e fortë si armë, dhe eksporti i tij pa leje ishte i ndaluar. Kështu, në shkurt 1993, Zimmermann u bë objekt i një hetimi penal për «eksport municionesh pa licencë». Në vitin 1995 ai botoi gjithë kodin e programit në një libër me kapak të fortë, nga shtëpia botuese e MIT, që u shit lirisht. Hetimi u mbyll në 1996 pa asnjë akuzë. Mësimi: kodimi që ju mbron bisedat sot, si te WhatsApp, është fryt i një beteje të gjatë; për bisedat e rëndësishme, zgjidhni aplikacione që i kodojnë ato.', 'Wikipedia: Pretty Good Privacy', 'https://en.wikipedia.org/wiki/Pretty_Good_Privacy'),
 ('1992', 'Virusi Michelangelo: paniku i 6 marsit', 'Në shkurt 1991, në Australi, u zbulua një virus që fshihej në pjesën e parë të diskut, atë nga e cila nis kompjuteri, dhe përhapej kur njerëzit shkëmbenin disketat. Çdo vit rrinte i fshehur deri më 6 mars dhe atë ditë mbishkruante fillimin e diskut të kompjuterit, ndaj për përdoruesin e zakonshëm të dhënat bëheshin të paarritshme. Studiuesit e quajtën Michelangelo, sepse 6 marsi është ditëlindja e artistit italian të Rilindjes, edhe pse në vetë virusin nuk kishte asnjë lidhje me të. Në janar 1992 u mësua se disa prodhues kompjuterësh dhe programesh kishin shitur pa dashje produkte të infektuara. Kompjuterët e infektuar që njiheshin ishin vetëm disa qindra, por disa «ekspertë» folën për mijëra ose edhe miliona dhe në mbarë botën u krijua panik. Dita e 6 marsit 1992 kaloi me shumë më pak dëme nga sa ishte paralajmëruar. Mësimi: mos u nxitoni nga paniku që përhapet, por mbani gjithmonë një kopje rezervë të skedarëve të rëndësishëm, që një virus të mos ju marrë asgjë që nuk e keni diku tjetër.', 'Wikipedia: Michelangelo (computer virus)', 'https://en.wikipedia.org/wiki/Michelangelo_(computer_virus)'),
 ('1993', '«Në internet, askush nuk e di që je qen»', 'Më 5 korrik 1993, revista amerikane The New Yorker botoi një karikaturë të Peter Steiner: një qen i ulur para kompjuterit i thotë një qeni tjetër në dysheme «On the Internet, nobody knows you\'re a dog» (<em>Në internet, askush nuk e di që je qen</em>). Steiner thoshte se nuk i kishte dhënë ndonjë kuptim të thellë. Por fjalia u bë simboli i anonimitetit në internet dhe karikatura më e ribotuar e revistës. Në vitin 2023, origjinali u shit në ankand për 175 000 dollarë, rekord për një karikaturë. Mësimi vlen edhe sot, më shumë se kurrë: në internet, ai që ju shkruan si «bankë», «mik» apo «punonjës» mund të jetë dikush krejt tjetër. Verifikoni gjithmonë nga një rrugë tjetër.', 'Wikipedia: On the Internet, nobody knows you\'re a dog', 'https://en.wikipedia.org/wiki/On_the_Internet,_nobody_knows_you%27re_a_dog'),
 ('1994', '10,7 milionë dollarë nga një bankë amerikane, me një kompjuter në Shën Petersburg', 'Në vitin 1994, Vladimir Levin hyri në llogaritë e disa klientëve të mëdhenj të Citibank përmes shërbimit të bankës për transferta parash me lidhje telefonike dhe nisi transferta prej 10,7 milionë dollarësh drejt llogarive të bashkëpunëtorëve në Finlandë, SHBA, Holandë, Gjermani dhe Izrael. Tre bashkëpunëtorë u kapën kur provuan të tërhiqnin paratë, dhe vetë Levin u arrestua në Londër në mars 1995. Banka tha se i rikuperoi të gjitha paratë, përveç 400 mijë dollarëve, dhe pas kësaj u dha klientëve një pajisje fizike për verifikimin e hyrjes. Mësimi: fjalëkalimi vetëm nuk mjafton; verifikimi me dy hapa e bën shumë më të vështirë që hacker-at (<em>mashtruesit online</em>) të hyjnë në llogaritë tuaja.', 'Wikipedia: Vladimir Levin (hacker)', 'https://en.wikipedia.org/wiki/Vladimir_Levin_(hacker)'),
 ('1995', 'Hacker-i që u fsheh dy vjet e gjysmë me telefona të klonuar', 'Më 15 shkurt 1995, FBI arrestoi Kevin Mitnick në apartamentin e tij në Raleigh, Karolina e Veriut, pas dy vjetësh e gjysmë në arrati. Sipas Departamentit të Drejtësisë së SHBA, gjatë kësaj kohe ai kishte hyrë pa leje në dhjetëra rrjete kompjuterike dhe kishte kopjuar programe të vlefshme nga disa nga kompanitë më të mëdha të telefonisë dhe kompjuterave, duke përdorur telefona celularë të klonuar për të fshehur vendndodhjen. U dënua dhe kaloi pesë vjet në burg. Më vonë u bë konsulent sigurie dhe mësonte kompanitë si të mbrohen nga social engineering (<em>manipulimi i njerëzve për t\'u marrë informacion</em>). Mësimi: shumë sulme nuk nisin nga një kompjuter, por nga një njeri që besohet shumë lehtë; verifikoni gjithmonë kush ju kërkon të dhëna.', 'Wikipedia: Kevin Mitnick', 'https://en.wikipedia.org/wiki/Kevin_Mitnick'),
 ('1996', 'Pse «phishing» shkruhet me «ph»', 'Fjala vjen nga «fishing», peshkim: hacker-i (<em>mashtruesi online</em>) hedh grepin dhe pret kush do ta kapë. Sipas fjalorit Merriam-Webster, përdorimi i parë i njohur është në vitin 1996, dhe «ph» ka shumë mundësi të jetë marrë nga «phreaking», hakimi i linjave telefonike në vitet \'70 dhe \'80.', 'Merriam-Webster: Phishing', 'https://www.merriam-webster.com/dictionary/phishing', 'foto-1996.jpg', ('Markus Winkler', 'https://unsplash.com/photos/MPXlKYuClLI')),
 ('1998', '«Mund ta rrëzojmë internetin për 30 minuta»', 'Më 19 maj 1998, të shtatë anëtarët e L0pht, një grup hacker-ash nga Bostoni, dëshmuan para Senatit amerikan në seancën «Siguria e dobët kompjuterike në qeveri: a është publiku në rrezik?». Ata u paraqitën me pseudonimet e tyre, si Mudge, Weld Pond dhe Space Rogue, dhe thanë se mund ta rrëzonin gjithë internetin brenda 30 minutash. L0pht njihet si një nga grupet e para që njoftonte me përgjegjësi dobësitë që gjente, që prodhuesit t\'i rregullonin para se t\'i përdornin hacker-at me qëllime të këqija. Vite më vonë, gazeta The Washington Post e quajti reagimin ndaj paralajmërimit të tyre «një tragjedi e mundësive të humbura». Mësimi: kur dikush ju paralajmëron për një dobësi, në kompjuter, në telefon ose në biznes, rregullojeni sa më shpejt, mos e lini për më vonë.', 'Wikipedia: L0pht', 'https://en.wikipedia.org/wiki/L0pht'),
 ('1999', 'Melissa: «Ja dokumenti që më kërkove»', 'Më 26 mars 1999 u përhap virusi Melissa, i fshehur në një dokument Word. Kur e hapnit attachment-in (<em>bashkëngjitjen</em>) list.doc, virusi përdorte Outlook për t\'ua dërguar veten 50 adresave të para në librin tuaj të adresave. Mesazhi vinte nga dikush që e njihnit: «Here is that document you asked for … don\'t show anyone else ;-)». Sipas FBI-së, u ngarkuan serverët e emailit në më shumë se 300 kompani dhe agjenci, dhe dëmi arriti 80 milionë dollarë. Autori u arrestua më pak se një javë më vonë.', 'Wikipedia: Melissa (computer virus)', 'https://en.wikipedia.org/wiki/Melissa_(computer_virus)'),
 ('2000', '«Të dua»: virusi që hapën miliona njerëz', 'Më 4 maj 2000, nga Manila e Filipineve, u përhap ILOVEYOU: një email me titullin «ILOVEYOU» dhe një attachment (<em>bashkëngjitje</em>) që dukej si letër dashurie. Kush e hapte, i dërgonte vetë virusin të gjithë kontakteve. Ai infektoi dhjetëra miliona kompjuterë me Windows; vlerësohet se u prek rreth 10% e kompjuterëve të lidhur me internetin në botë. Mësimi vlen edhe sot: kurioziteti është arma më e fortë e hacker-ave (<em>mashtruesve online</em>).', 'Wikipedia: ILOVEYOU', 'https://en.wikipedia.org/wiki/ILOVEYOU'),
 ('2001', 'Virusi që premtonte një foto të Anna Kournikova-s', 'Më 11 shkurt 2001, një i ri holandez 20-vjeçar krijoi brenda pak orësh, me një program të gatshëm, një krimb që dërgohej me email me titullin «Here you have» (<em>Ja ku e ke</em>) dhe me një attachment (<em>bashkëngjitje</em>) me emrin «AnnaKournikova.jpg.vbs». Outlook mund ta fshihte fundin «.vbs», ndaj skedari dukej si një foto e tenistes së njohur. Kush e hapte, nuk shihte asnjë foto: krimbi i dërgohej vetë të gjithë kontakteve të tij. Brenda dy ditësh u infektuan qindra mijëra kompjuterë dhe disa biznese mbyllën email-in për siguri. Mësimi: shikoni gjithmonë emrin e plotë të skedarit, sidomos kur ka dy prapashtesa.', 'Wikipedia: Anna Kournikova (computer virus)', 'https://en.wikipedia.org/wiki/Anna_Kournikova_(computer_virus)'),
 ('2002', 'Email-i që e bëri sigurinë përparësi të Microsoft-it', 'Më 15 janar 2002, Bill Gates u dërgoi punonjësve të Microsoft-it një email me titullin «Trustworthy Computing» (<em>kompjuterë të besueshëm</em>). Kompania ishte kritikuar nga klientët e saj më të mëdhenj, si agjencitë qeveritare dhe kompanitë financiare, për problemet e sigurisë në Windows, pas disa krimbave kompjuterikë që ishin përhapur gjerësisht. Iniciativa vendosi katër shtylla: sigurinë, privatësinë, besueshmërinë dhe ndershmërinë në biznes. Një efekt anësor i vogël: nga programet e Microsoft-it u zhdukën Easter eggs (<em>surprizat e fshehura nga programuesit, si lojëra të vogla brenda programeve</em>). Dhjetë vjet më vonë, iniciativa u pranua gjerësisht si një ndikim pozitiv për gjithë industrinë. Mësimi: edhe kompanitë më të mëdha e kuptojnë se siguria nuk shtohet në fund; ajo ndërtohet që në fillim, dhe përditësimet janë pjesë e saj.', 'Wikipedia: Trustworthy computing', 'https://en.wikipedia.org/wiki/Trustworthy_computing'),
 ('2003', 'Çfarë do të thotë CAPTCHA', 'Ato kutitë «Nuk jam robot» kanë një emër të gjatë: «Completely Automated Public Turing test to tell Computers and Humans Apart», pra një test automatik dhe publik për të dalluar kompjuterët nga njerëzit. Termin e krijuan në vitin 2003 studiuesit Luis von Ahn, Manuel Blum, Nicholas Hopper dhe John Langford, nga universiteti amerikan Carnegie Mellon.', 'Wikipedia: CAPTCHA', 'https://en.wikipedia.org/wiki/CAPTCHA'),
 ('2004', 'Mydoom: «Gabim në dërgim» që pushtoi email-in', 'Më 26 janar 2004 u shfaq Mydoom, një worm (<em>krimb kompjuterik</em>) që vinte me email si një mesazh gabimi, me tituj si «Mail Transaction Failed» (<em>Dërgimi dështoi</em>) ose «Error». Kush hapte attachment-in (<em>bashkëngjitjen</em>), ia dërgonte vetë krimbin të gjithë adresave që gjendeshin në kompjuter. Sipas kompanive të sigurisë, në kulmin e tij, më 28 janar, rreth një në pesë email-e në botë ishte Mydoom. Edhe sot mbetet krimbi i email-it që u përhap më shpejt se çdo tjetër. Brenda kodit kishte një mesazh: «Andy; I\'m just doing my job, nothing personal, sorry» (<em>Andy, unë vetëm po bëj punën time, asgjë personale, më fal</em>). Autori nuk u gjet kurrë. Mësimi vlen edhe sot: një email «gabimi» me attachment të papritur nuk hapet.', 'Wikipedia: Mydoom', 'https://en.wikipedia.org/wiki/Mydoom', 'foto-2004.jpg', ('Darling, domen publik', 'https://commons.wikimedia.org/wiki/File:Mydoom_text_file.png', 'Wikimedia Commons')),
 ('2005', 'Samy: një milion «miq» në 20 orë', 'Më 4 tetor 2005, i riu Samy Kamkar nisi në MySpace një worm të fshehur në profilin e tij. Kushdo që e shikonte profilin, pa klikuar asgjë, merrte në profilin e vet fjalinë «but most of all, samy is my hero» dhe i dërgonte Samy-t një kërkesë miqësie. Pastaj worm-i kalonte te vizitorët e profilit të ri. Brenda 20 orëve, mbi një milion përdorues e kishin «ekzekutuar» atë, duke e bërë një nga programet që u përhapën më shpejt ndonjëherë. Worm-i ishte pothuajse i padëmshëm, por Kamkar u dënua me tre vjet kusht dhe shërbim komunitar. Mësimi: në një faqe me dobësi, edhe vetëm shikimi i një profili mund të mjaftojë.', 'Wikipedia: Samy (computer worm)', 'https://en.wikipedia.org/wiki/Samy_(computer_worm)'),
 ('2006', 'AOL publikoi kërkimet e 650.000 njerëzve, «pa emra»', 'Më 4 gusht 2006, AOL publikoi për studiuesit një skedar me 20 milionë kërkime në internet të më shumë se 650.000 përdoruesve, gjatë tre muajve. Emrat ishin zëvendësuar me numra, por kërkimet vetë tregonin shumë: The New York Times arriti të gjente identitetin e përdoruesit nr. 4417749 duke i krahasuar kërkimet me listat e numrave të telefonit. AOL e fshiu skedarin më 7 gusht, por ishte tepër vonë: ishte kopjuar dhe shpërndarë kudo. Mësimi: ajo që kërkoni në internet tregon shumë për ju, edhe pa emrin tuaj.', 'Wikipedia: AOL search log release', 'https://en.wikipedia.org/wiki/AOL_search_log_release'),
 ('2007', 'Estonia: sulmi që mbylli faqet e një shteti të tërë', 'Duke filluar nga 27 prilli 2007, faqet e internetit të parlamentit, bankave, ministrive, gazetave dhe televizioneve të Estonisë u sulmuan njëra pas tjetrës. Sulmet erdhën gjatë mosmarrëveshjes me Rusinë për zhvendosjen e Ushtarit të Bronztë të Talinit, një monument i kohës sovjetike. Shumica ishin sulme DDoS: mijëra kompjuterë dërgonin njëkohësisht kërkesa derisa faqet nuk hapeshin më. Ishte një nga sulmet e para kibernetike kundër një vendi të tërë. Që atëherë, Estonia është bërë një nga vendet më të përgatitura për sigurinë kibernetike.', 'Wikipedia: 2007 cyberattacks on Estonia', 'https://en.wikipedia.org/wiki/2007_cyberattacks_on_Estonia'),
 ('2008', 'Conficker: krimbi që jetoi nga «më vonë»', 'Në nëntor 2008 u zbulua Conficker, një worm që hynte në kompjuterët me Windows përmes një dobësie të njohur. Microsoft e kishte nxjerrë përditësimin që e mbyllte këtë dobësi më 23 tetor 2008, pra para se krimbi të përhapej. Megjithatë, sipas vlerësimeve, rreth 30% e kompjuterëve ende nuk e kishin instaluar në janar 2009. Rezultati: nga 9 deri në 15 milionë kompjuterë të infektuar në mbi 190 vende, mes tyre edhe rrjeti i marinës franceze, ku disa avionë nuk u ngritën dot sepse planet e fluturimit nuk shkarkoheshin. Mësimi: butoni «Më vonë» te përditësimet është ftesa më e mirë për hacker-at.', 'Wikipedia: Conficker', 'https://en.wikipedia.org/wiki/Conficker'),
 ('2009', 'Operation Aurora: kur u sulmua edhe Google', 'Nga mesi deri në fund të 2009-ës, hacker-at sulmuan Google dhe dhjetëra kompani të tjera, mes tyre Adobe. Ata përdorën një dobësi të panjohur të Internet Explorer, shfletuesit më të përdorur të asaj kohe. Google e bëri publike më 12 janar 2010 dhe tha se hacker-at kërkonin të hynin në llogaritë Gmail të aktivistëve kinezë për të drejtat e njeriut. Pas sulmit, qeveritë e Gjermanisë, Australisë dhe Francës i këshilluan qytetarët të përdornin shfletues të tjerë derisa Microsoft të nxirrte rregullimin. Emrin «Aurora» e vendosi McAfee, sipas një emri skedari të gjetur në programet e hacker-ave.', 'Wikipedia: Operation Aurora', 'https://en.wikipedia.org/wiki/Operation_Aurora'),
 ('2010', 'Stuxnet: krimbi që hyri me një USB dhe fshehu dëmin', 'Më 17 qershor 2010, Sergey Ulasen nga kompania bjelloruse e antivirusëve VirusBlokAda zbuloi Stuxnet, një worm (<em>krimb kompjuterik</em>) ndryshe nga të gjithë të tjerët. Ai nuk vidhte fjalëkalime: synonte PLC-të (<em>kompjuterat e vegjël që drejtojnë makineritë</em>) e Siemens që kontrollonin centrifugat në impiantin bërthamor të Natanzit në Iran. Hynte me një USB të infektuar, kështu që kalonte edhe te kompjuterat që nuk ishin të lidhur me internetin, dhe përdorte katër dobësi zero-day (<em>dobësi ende të panjohura për prodhuesin</em>). Ndërsa u jepte makinerive urdhra të dëmshëm, operatorëve u tregonte vlera «normale». Sipas raportimeve, shkatërroi rreth 1 000 centrifuga, afro një të pestën e atyre të Iranit. Mësimi vlen edhe sot: një USB e panjohur nuk futet në kompjuter.', 'Wikipedia: Stuxnet', 'https://en.wikipedia.org/wiki/Stuxnet'),
 ('2011', 'PlayStation Network: 24 ditë pa lojëra', 'Nga 17 deri më 19 prill 2011, hacker-at hynë në PlayStation Network të Sony-t dhe morën të dhënat personale të rreth 77 milionë llogarive: emra, adresa, email-e, datëlindje dhe fjalëkalime. Më 20 prill Sony e fiku rrjetin, dhe miliona lojtarë mbetën pa lojëra online për 24 ditë. Shumë qeveri e kritikuan Sony-n, sepse i paralajmëroi përdoruesit vetëm pas gati një jave. Sulmi i kushtoi kompanisë rreth 171 milionë dollarë. Mësimi për ne: kur një shërbim njofton një rrjedhje, ndryshoni menjëherë fjalëkalimin, edhe aty ku keni përdorur të njëjtin.', 'Wikipedia: 2011 PlayStation Network outage', 'https://en.wikipedia.org/wiki/2011_PlayStation_Network_outage'),
 ('2012', 'LinkedIn: fjalëkalimet pa «kripë»', 'Më 5 qershor 2012, hacker-at vodhën nga LinkedIn fjalëkalimet e afro 6,5 milionë llogarive. Ekspertët e sigurisë thanë se fjalëkalimet u zbërthyen lehtë, sepse LinkedIn i ruante me hash (<em>formë të koduar</em>), por pa salt (<em>«kripë», një vlerë e rastësishme që shtohet para kodimit</em>). Kështu, hacker-at mund të përdornin lista të gatshme ku çdo fjalëkalim i zakonshëm ka formën e vet të koduar. Në maj 2016, LinkedIn zbuloi se nga i njëjti sulm ishin marrë edhe 100 milionë adresa email dhe fjalëkalime të tjera, dhe i anuloi fjalëkalimet e të gjithë atyre që nuk i kishin ndryshuar që nga 2012. Për sulmin u dënua Yevgeniy Nikulin, me 7 vjet e 4 muaj burg. Mësimi vlen edhe sot: një fjalëkalim i fortë dhe i ndryshëm për çdo faqe ju mbron edhe kur faqja vetë gabon.', 'Wikipedia: 2012 LinkedIn hack', 'https://en.wikipedia.org/wiki/2012_LinkedIn_hack'),
 ('2013', 'Target: sulmi që hyri me kredencialet e një furnitori', 'Mes 27 nëntorit dhe 15 dhjetorit 2013, në kulmin e blerjeve të festave, hacker-at vodhën të dhënat e kartave në dyqanet e zinxhirit amerikan Target. Kompania paralajmëroi se ishin prekur deri në 40 milionë karta krediti dhe debiti, dhe më pas shtoi se ishin vjedhur edhe emrat, adresat, numrat e telefonit ose email-et e deri në 70 milionë klientëve të tjerë. Sipas kompanisë, hacker-at kishin hyrë me credentials (<em>kredencialet e hyrjes</em>) të vjedhura nga një furnitor i dyqaneve. Programi në arka quhej BlackPOS. Sipas Bloomberg Businessweek, ekipi i sigurisë mori një sinjalizim nga sistemi FireEye dhe kishte kohë ta ndalte vjedhjen, por nuk veproi. Lajmin e dha i pari gazetari Brian Krebs, më 18 dhjetor 2013. Mësimi vlen edhe sot për çdo biznes: llogaritë që u jepni furnitorëve mbrohen si llogaritë tuaja, dhe çdo sinjalizim sigurie lexohet.', 'Wikipedia: History of Target Corporation, 2013 security breach', 'https://en.wikipedia.org/wiki/History_of_Target_Corporation#2013_security_breach'),
 ('2014', 'Heartbleed: zemra që «rridhte» fjalëkalime', 'Më 7 prill 2014 u bë publik Heartbleed, një gabim në OpenSSL, programin që mbron lidhjet e sigurta (me drynin në shfletues) në një pjesë të madhe të internetit. Gabimi ishte futur në kod në fund të vitit 2011 dhe kishte qëndruar pa u vënë re mbi dy vjet. Me të, kushdo mund t\'i kërkonte një serveri deri në 64 KB nga kujtesa e tij, ku mund të gjendeshin fjalëkalime, session cookies (<em>«biskota» sesioni</em>) dhe madje çelësat privatë të faqes. Në ditën e zbulimit, rreth 17% e serverave të sigurt të internetit, afro gjysmë milioni, mendohej se ishin të prekur. Gabimi mori edhe emër dhe logo të vetën: një zemër që pikon. Mësimi vlen edhe sot: përditësimet e sigurisë nuk shtyhen.', 'Wikipedia: Heartbleed', 'https://en.wikipedia.org/wiki/Heartbleed', 'foto-2014.jpg', ('Leena Kurjenniska / Codenomicon, CC0', 'https://commons.wikimedia.org/wiki/File:Heartbleed.svg', 'Wikimedia Commons')),
 ('2015', 'Jeep-i që u kontrollua nga larg në autostradë', 'Në korrik 2015, studiuesit Charlie Miller dhe Chris Valasek treguan se mund të kontrollonin nga larg, përmes internetit, një Jeep Cherokee të vitit 2014, deri te frenat, timoni dhe përshpejtimi. Provën e bënë në autostradë, me gazetarin Andy Greenberg të revistës Wired në timon, që kishte pranuar të merrte pjesë. Dobësia ishte te Uconnect, i pranishëm në mbi 1,4 milionë makina të Fiat Chrysler. Mësimi: edhe makinat sot janë kompjuterë me rrota dhe kanë nevojë për përditësime sigurie.', 'Wikipedia: Automotive hacking', 'https://en.wikipedia.org/wiki/Automotive_hacking'),
 ('2016', 'Kamerat dhe router-at që rrëzuan faqe të mëdha', 'Programi Mirai kërkonte në internet pajisje «smart», si kamera dhe router-a, dhe provonte mbi 60 emra përdoruesi e fjalëkalime fabrike. Ato që nuk ishin ndryshuar, i merrte nën kontroll. Më 21 tetor 2016, një ushtri e tillë pajisjesh sulmoi kompaninë Dyn, që u shërben shumë faqeve të njohura, dhe për orë të tëra shumë njerëz nuk hapnin dot faqe të mëdha. Prandaj ju themi gjithmonë: ndryshoni fjalëkalimin e fabrikës.', 'Wikipedia: Mirai (malware)', 'https://en.wikipedia.org/wiki/Mirai_(malware)', 'foto-2016.jpg', ('Alan J. Hendry', 'https://unsplash.com/photos/KNt4zd8HPb0')),
 ('2017', 'WannaCry dhe «çelësi i fikjes»', 'Më 12 maj 2017, WannaCry, një program ransomware (<em>program i skedarëve peng për pagesë</em>), u përhap në gjithë botën dhe kodoi skedarët e kompjuterëve. Vetëm në Angli u prekën të paktën 81 nga 236 institucione spitalore të shërbimit shëndetësor, dhe sipas zyrës britanike të auditimit u anuluan mbi 6 900 takime me mjekun. Sulmi u ndal kur një studiues aktivizoi pa dashje një «çelës fikjeje» që ishte fshehur në kodin e vetë virusit.', 'NAO, Zyra Kombëtare e Auditimit (Mbretëria e Bashkuar)', 'https://www.nao.org.uk/reports/investigation-wannacry-cyber-attack-and-the-nhs/'),
 ('2018', 'Marriott: 383 milionë mysafirë në një rrjedhje hotelesh', 'Më 30 nëntor 2018, zinxhiri i hoteleve Marriott njoftoi se ishte sulmuar sistemi i rezervimeve të hoteleve Starwood. Fillimisht foli për 500 milionë klientë, por në janar 2019 e uli numrin në «më pak se 383 milionë». Sipas Wikipedia-s, sulmi u lidh me një operacion spiunazhi kinez. Në Britani, ICO e gjobiti kompaninë me 18 milionë paund. Mësimi: kur një kompani blen një tjetër, trashëgon edhe problemet e sigurisë së saj.', 'Wikipedia: Marriott International', 'https://en.wikipedia.org/wiki/Marriott_International'),
 ('2019', '23 milionë llogari me fjalëkalimin «123456»', 'Kur Qendra Kombëtare e Sigurisë Kibernetike e Britanisë analizoi llogaritë e rrjedhura në internet, gjeti se 23,2 milionë llogari në botë përdornin fjalëkalimin «123456». Një fjalëkalim i tillë gjendet nga hacker-at për më pak se një sekondë. Tri fjalë të rastësishme bashkë, për shembull «mollë-ura-kitarë», janë shumë më të forta dhe më të lehta për t\'u mbajtur mend.', 'NCSC (Mbretëria e Bashkuar)', 'https://www.ncsc.gov.uk/news/most-hacked-passwords-revealed-as-uk-cyber-survey-exposes-gaps-in-online-security'),
 ('2020', 'Twitter: kur hacker-at «folën» nga llogaritë e Obamës dhe të Apple', 'Më 15 korrik 2020, për rreth dy orë, 130 llogari të njohura në Twitter, mes tyre ato të Barack Obamës, Joe Biden-it, Elon Musk-ut, Bill Gates-it dhe të Apple, publikuan të njëjtin mesazh: «Dërgoni bitcoin në këtë adresë dhe ua kthejmë dyfish». Adresat morën rreth 110 000 dollarë. Hacker-at nuk kishin thyer fjalëkalimet e këtyre llogarive: ata mashtruan disa punonjës të Twitter-it dhe me kredencialet e tyre hynë te mjetet e brendshme të kompanisë. Mësimi vlen edhe sot: askush nuk ju dyfishon paratë, edhe kur mesazhi vjen nga një llogari e famshme.', 'Wikipedia: 2020 Twitter account hijacking', 'https://en.wikipedia.org/wiki/2020_Twitter_account_hijacking'),
 ('2021', 'Colonial Pipeline: një fjalëkalim i vjetër që la pa karburant bregun lindor të SHBA-së', 'Më 7 maj 2021, ransomware (<em>skedarët peng për pagesë</em>) goditi Colonial Pipeline, tubacionin që sjell rreth 45% të karburantit të bregut lindor të SHBA-së. Kompania ndali tubacionin, njerëzit nxituan të blinin dhe shumë pika karburanti mbetën bosh për ditë. Kompania pagoi 75 bitcoin, rreth 4,4 milionë dollarë, ndërsa më vonë autoritetet amerikane rimorën 63,7 prej tyre. Hacker-at kishin hyrë me fjalëkalimin e një llogarie të vjetër VPN që nuk përdorej më dhe që nuk kishte verifikim me dy hapa. Mësimi: mbyllni llogaritë që nuk përdorni dhe ndizni verifikimin me dy hapa kudo.', 'Wikipedia: Colonial Pipeline ransomware attack', 'https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack'),
 ('2022', 'Uber: kur «po»-ja e një punonjësi të lodhur hapi derën', 'Më 15 shtator 2022, Uber njoftoi se ishte sulmuar nga grupi Lapsus$, i njohur edhe për sulme ndaj Microsoft-it, Nvidia-s dhe Samsung-ut. Grupi përdori një mashtrim që quhet MFA fatigue: pasi marrin fjalëkalimin, hacker-at dërgojnë pa pushim kërkesa për miratim në telefonin e punonjësit, ndonjëherë duke telefonuar edhe si «ndihma teknike», derisa punonjësi, i lodhur, shtyp «Prano». Mësimi: nëse ju vijnë kërkesa hyrjeje që nuk i keni bërë vetë, mos i pranoni kurrë dhe ndryshoni fjalëkalimin menjëherë.', 'Wikipedia: Lapsus$', 'https://en.wikipedia.org/wiki/Lapsus$'),
 ('2023', 'MOVEit: një program për dërgimin e skedarëve që zbrazi 2.700 organizata', 'Në fund të majit 2023, grupi i ransomware Clop filloi të shfrytëzonte një dobësi të panjohur në MOVEit, që e përdorin edhe institucione shtetërore. Përmes saj, hacker-at vodhën skedarët nga serverat e ekspozuar në internet. Prodhuesi, Progress Software, nxori rregullimin më 31 maj, por ishte vonë: u prekën mbi 2.700 organizata dhe të dhënat personale të rreth 93,3 milionë njerëzve. Mësimi: edhe programi që përdorni për të ndarë skedarë «në mënyrë të sigurt» duhet përditësuar menjëherë.', 'Wikipedia: 2023 MOVEit data breach', 'https://en.wikipedia.org/wiki/2023_MOVEit_data_breach'),
 ('2024', 'XZ Utils: «dera e pasme» që u zbulua nga një vonesë e vogël', 'Më 29 mars 2024, inxhinieri Andres Freund vuri re se hyrjet me SSH në një kompjuter me Linux përdornin më shumë procesor se zakonisht. Duke kërkuar shkakun, zbuloi një backdoor (<em>derë e pasme</em>) të fshehur në XZ Utils. Ishte vendosur me qëllim nga dikush me emrin «Jia Tan», i cili për më shumë se dy vjet kishte fituar besimin e mirëmbajtësit kryesor të projektit, derisa mori të drejtën të shtonte vetë kod. Sistemet Linux i tërhoqën menjëherë versionet e prekura, 5.6.0 dhe 5.6.1. Mësimi: edhe programet që përdorin të gjithë varen nga njerëz të paktë, dhe një shenjë e vogël që «diçka nuk shkon» ia vlen të kontrollohet.', 'Wikipedia: XZ Utils backdoor', 'https://en.wikipedia.org/wiki/XZ_Utils_backdoor'),
]
# Foto: assets/img/kuriozitete/kur-<viti>.jpg (ilustrim nga tools/kur_foto.js), ose shtoni si fushë të 6-të
# emrin e skedarit dhe si të 7-të kredinë ('Fotografi', 'lidhja e fotos'[, 'Wikimedia Commons']) për një foto nga interneti.
def foto_fig(dosja, f, k):
    # Foto 1200×630 me kredinë poshtë: k = ('Autori', 'lidhja'[, 'Burimi, p.sh. Wikimedia Commons']) ose None për ilustrimet tona
    if not f or not (REPO / 'assets/img' / dosja / f).exists():
        return ''
    kr = f'{"Burimi" if ":" in k[0] else "Foto"}: <a href="{k[1]}" target="_blank" rel="noopener">{html.escape(k[0])}</a> / {k[2] if len(k) > 2 else "Unsplash"}' if k else 'Ilustrim: Cyberilly'
    return f'''<figure class="kuriozitet-foto"><span><img src="../assets/img/{dosja}/{f}" alt="" width="1200" height="630" loading="lazy"></span><figcaption>{kr}</figcaption></figure>
        '''

def kur_foto(e):
    return foto_fig('kuriozitete', e[5] if len(e) > 5 else f'kur-{e[0]}.jpg', e[6] if len(e) > 6 else None)
trupi = '\n'.join(f'''<section class="kuriozitet">
    <p class="kuriozitet-viti">{e[0]}</p>
    <div>
        {kur_foto(e)}<h2>{e[1]}</h2>
        <p>{e[2]}</p>
        <p class="burimi-faktit">Burimi: <a href="{e[4]}" target="_blank" rel="noopener">{e[3]}</a></p>
    </div>
</section>''' for e in KUR)
faqe('kuriozitete', 'Kuriozitete nga bota e sigurisë kibernetike', 'Mola që u bë «bug», virusi «Të dua» dhe 23 milionë llogari me fjalëkalimin 123456: histori të vërteta nga bota e sigurisë kibernetike, me burimet.',
     'Kuriozitete', 'KURIOZITETE', 'Kuriozitete Nga Bota E <span class="gradient-teksti">Sigurisë</span>',
     'Histori të vërteta, disa qesharake e disa të frikshme, nga 75 vitet e para të kompjuterëve dhe të internetit. Pas secilës ka një mësim që vlen edhe sot. Për çdo fakt tregojmë burimin.',
     trupi, foto='faqet/kuriozitete.jpg', kredi=('Niklas König', 'https://unsplash.com/photos/vintage-computer-with-a-crt-monitor-and-floppy-drives-1cTFuvI14J4'),
     fundi='<p class="burimi-faktit" style="font-family:var(--shkronja);font-size:.85rem;color:var(--teksti-zbehte);margin-top:3rem">Burimet janë në anglisht; përkthimi dhe përshtatja janë të Cyberilly.</p>')

# ---------------------------------------------------------------- VIRUSET
IK = {
 'virus': '<circle cx="16" cy="16" r="6.5"/><path d="M16 9.5V4M16 28v-5.5M9.5 16H4M28 16h-5.5M11.4 11.4 7.5 7.5M24.5 24.5l-3.9-3.9M11.4 20.6l-3.9 3.9M24.5 7.5l-3.9 3.9"/><circle cx="14" cy="14.5" r="1"/><circle cx="18" cy="17.5" r="1.3"/>',
 'krimb': '<circle cx="6" cy="23" r="3"/><circle cx="12.5" cy="18" r="3"/><circle cx="19" cy="14.5" r="3"/><circle cx="25.5" cy="9" r="3.4"/><path d="M27 5.5l1.5-2M24 5.5 23 3"/>',
 'trojan': '<rect x="6" y="14" width="20" height="13" rx="1.5"/><path d="M4.5 9.5h23v4.5h-23zM16 9.5V27M16 9.5c-2-4-7-5-7-1.5 0 2 4 1.5 7 1.5zM16 9.5c2-4 7-5 7-1.5 0 2-4 1.5-7 1.5z"/>',
 'ransom': '<rect x="7" y="14" width="18" height="13" rx="2"/><path d="M11 14v-3.5a5 5 0 0 1 10 0V14"/><circle cx="16" cy="19.5" r="1.8"/><path d="M16 21.3V24"/>',
 'spy': '<path d="M3 16s4.8-8 13-8 13 8 13 8-4.8 8-13 8S3 16 3 16z"/><circle cx="16" cy="16" r="4"/><circle cx="16" cy="16" r="1.2"/>',
 'stealer': '<circle cx="10" cy="16" r="5"/><circle cx="10" cy="16" r="1.5"/><path d="M15 16h13M24 16v4M28 16v3"/>',
 'stalker': '<path d="M16 28.5s-8.5-8.2-8.5-14.5a8.5 8.5 0 0 1 17 0c0 6.3-8.5 14.5-8.5 14.5z"/><circle cx="16" cy="14" r="3"/>',
 'adware': '<path d="M5 13v6h4.5L20 25V7L9.5 13z"/><path d="M24 12.5a5 5 0 0 1 0 7M27 9.5a9 9 0 0 1 0 13"/>',
 'bot': '<circle cx="16" cy="6.5" r="3"/><circle cx="6.5" cy="24.5" r="3"/><circle cx="25.5" cy="24.5" r="3"/><circle cx="16" cy="18" r="3.2"/><path d="M16 9.5v5.3M9 22.8l4.4-3M23 22.8l-4.4-3M9.5 24.5h13"/>',
 'root': '<path d="M16 4.5 4 10.5l12 6 12-6zM4 16l12 6 12-6M4 21.5l12 6 12-6"/>',
}
def ikona(k, rrezik=True):
    return f'<span class="ikona-njohurie{" rrezik" if rrezik else ""}" aria-hidden="true"><svg viewBox="0 0 32 32">{IK[k]}</svg></span>'

VIR = [
 ('virusi', 'virus', 'Virus', 'virusi kompjuterik', 'Ngjitet pas një skedari ose programi të vërtetë dhe hyn në punë kur ju e hapni atë. Pastaj kopjon veten në skedarë të tjerë, ashtu si një virus biologjik.',
  'Programe të shkarkuara nga faqe jozyrtare, USB të huazuara, attachment (<em>bashkëngjitje</em>) në email.',
  'Programe që mbyllen vetë, skedarë që nuk hapen më, kompjuter që ngadalësohet pa arsye.',
  'Bëni një skanim të plotë me antivirusin (në Windows mjafton Microsoft Defender, që e keni falas). Fshini programin nga erdhi.'),
 ('krimbi', 'krimb', 'Worm', 'krimbi kompjuterik', 'Ndryshe nga virusi, krimbi nuk ka nevojë që ju të hapni diçka. Kalon vetë nga një pajisje te tjetra nëpër rrjet, duke shfrytëzuar dobësi në sisteme që nuk janë përditësuar.',
  'Rrjeti i shtëpisë ose i zyrës, sisteme pa përditësime, pajisje «smart» me fjalëkalim fabrike.',
  'Rrjeti dhe pajisjet ngadalësohen papritur; disa kompjuterë në të njëjtin rrjet kanë të njëjtin problem njëherësh.',
  'Shkëputeni pajisjen nga interneti, instaloni të gjitha përditësimet dhe skanoni. Në zyrë, kontrolloni çdo kompjuter të rrjetit.'),
 ('trojani', 'trojan', 'Trojan', 'Kali i Trojës', 'Si në legjendë: duket si dhuratë, por brenda ka armikun. Paraqitet si program i dobishëm (lojë falas, «përditësim», version cracked (<em>version pirat</em>) i një aplikacioni me pagesë) dhe pasi e instaloni, hap derën për hacker-at.',
  'Programe dhe aplikacione «falas» nga faqe jozyrtare, reklama që thonë «telefoni juaj ka virus», APK të dërguara në WhatsApp.',
  'Pas instalimit të një programi të ri shfaqen dritare të çuditshme, lejet e aplikacioneve ndryshojnë, bateria mbaron shpejt.',
  'Çinstaloni programin. Nëse nuk çinstalohet, kërkoni ndihmë. Ndryshoni fjalëkalimet nga një pajisje tjetër e pastër.'),
 ('ransomware', 'ransom', 'Ransomware', 'skedarët peng për pagesë', 'Kodon (enkripton) fotot, dokumentet dhe skedarët tuaj, pastaj kërkon para, zakonisht në kriptovaluta, për t\'jua kthyer. Pagesa nuk garanton asgjë: shumë viktima paguajnë dhe nuk i marrin skedarët.',
  'Email me attachment (<em>bashkëngjitje</em>) ose lidhje, programe cracked (<em>programe pirate</em>), server-a dhe kompjuterë pa përditësime.',
  'Skedarët nuk hapen dhe kanë një mbaresë të re të çuditshme; në ekran ose në çdo dosje del një mesazh me kërkesë për para.',
  'Shkëputeni menjëherë kompjuterin nga rrjeti, mos paguani dhe kërkoni ndihmë. Mbrojtja e vërtetë është kopja rezervë e skedarëve, e mbajtur jashtë kompjuterit.'),
 ('spyware', 'spy', 'Spyware dhe keylogger', 'programe spiunimi dhe regjistrues të tasteve', 'Spiunojnë në heshtje: çfarë shkruani, cilat faqe hapni, çfarë thoni. Keylogger-i regjistron çdo tast që shtypni, pra edhe fjalëkalimet dhe të dhënat e kartës.',
  'Aplikacione jashtë dyqaneve zyrtare, lidhje në mesazhe, programe «falas» me shumë leje.',
  'Bateria dhe interneti harxhohen më shumë se zakonisht; një aplikacion ka leje që nuk i duhen (mikrofon, SMS, ekran).',
  'Kontrolloni lejet e aplikacioneve dhe fshini ato që nuk i njihni. Skanoni pajisjen. Ndryshoni fjalëkalimet nga një pajisje tjetër.'),
 ('infostealer', 'stealer', 'Infostealer', 'vjedhës i të dhënave', 'Sot janë ndër më të përhapurit. Në pak sekonda mbledhin fjalëkalimet e ruajtura në shfletues, sesionet e hapura të llogarive, kuletat e kriptovalutave, dhe ia dërgojnë hacker-at. Shpesh fshihen vetë pas punës.',
  'Programe pirate, «cheat»-e për lojëra, reklama të rreme në kërkim që të çojnë te faqe false shkarkimi.',
  'Papritur dilni nga llogaritë, ose ju vijnë njoftime hyrjeje nga vende ku nuk keni qenë.',
  'Pastroni kompjuterin, pastaj nga një pajisje e pastër ndryshoni të gjitha fjalëkalimet dhe dilni nga të gjitha sesionet (email, rrjete sociale, bankë).'),
 ('stalkerware', 'stalker', 'Stalkerware', 'aplikacion përndjekjeje', 'Aplikacion përgjimi që zakonisht ia instalon fshehurazi dikush që e ka pasur telefonin në dorë, shpesh një partner ose ish-partner. I tregon atij vendndodhjen, mesazhet, fotot dhe thirrjet tuaja.',
  'Dikush ka pasur qasje fizike në telefonin tuaj, ose e di kodin e tij.',
  'Personi di gjëra që nuk ia keni thënë; cilësimet e telefonit kanë ndryshuar; bateria mbaron shpejt; ka një aplikacion me emër të çuditshëm ose pa ikonë.',
  '<strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> nëse e fshini menjëherë, personi mund ta kuptojë. Nëse ndiheni në rrezik, flisni fillimisht me dikë që e besoni ose me policinë, nga një telefon tjetër. Në iPhone, Safety Check ju ndihmon të shihni kush ka qasje.'),
 ('adware', 'adware', 'Adware', 'program reklamash i padëshiruar', 'Mbush pajisjen me reklama: dritare që hapen vetë, faqja kryesore e shfletuesit që ndryshon, kërkimet që ju çojnë diku tjetër. Shpesh nuk është i rrezikshëm vetë, por ju çon te faqe mashtruese.',
  'Programe falas që instalojnë «edhe diçka tjetër», shtojca shfletuesi, aplikacione me reklama.',
  'Reklama edhe kur aplikacioni është i mbyllur; njoftime nga faqe që nuk i keni hapur kurrë.',
  'Fshini shtojcat e panjohura të shfletuesit dhe hiqni lejen e njoftimeve për faqet e panjohura. Çinstaloni aplikacionin e fundit që keni shtuar para se të fillonte problemi.'),
 ('botnet', 'bot', 'Botnet', 'rrjet pajisjesh të pushtuara', 'Pajisja juaj bëhet «ushtar» në një ushtri me mijëra pajisje të tjera të infektuara, që hacker-i i drejton nga larg për të rrëzuar faqe, për të dërguar spam ose për të fshehur gjurmët e tij.',
  'Router-a, kamera dhe pajisje «smart» me fjalëkalim fabrike ose pa përditësime.',
  'Shpesh nuk vërehet fare. Ndonjëherë interneti ngadalësohet ose operatori ju njofton për trafik të dyshimtë.',
  'Rindizni pajisjen, ndryshoni fjalëkalimin e fabrikës dhe përditësoni firmware-in. Pajisjet shumë të vjetra që nuk marrin më përditësime, zëvendësojini.'),
 ('rootkit', 'root', 'Rootkit', 'program i fshehur thellë në sistem', 'Fshihet thellë në sistem, aty ku antivirusët e zakonshëm nuk shohin, dhe shpesh fsheh edhe programe të tjera të këqija. Është më i rrallë, por nga më të vështirët për t\'u hequr.',
  'Zakonisht vjen bashkë me një trojan ose përmes një dobësie të sistemit.',
  'Antivirusi fiket vetë ose nuk përditësohet; sistemi sillet çuditshëm edhe pas pastrimit.',
  'Në Windows, përdorni skanimin «offline» të Microsoft Defender. Nëse problemi mbetet, zgjidhja më e sigurt është rikthimi i sistemit në gjendjen e fabrikës, pasi të keni ruajtur skedarët.'),
]
trupi = '<p>Në gjuhën e përditshme, çdo program i keq quhet «virus». Specialistët i thonë <strong>malware</strong> (program keqdashës), dhe viruset janë vetëm një nga llojet e tij. Ja dhjetë më të zakonshmit: si funksionojnë, si përhapen, si i dalloni dhe si i hiqni.</p>\n'
# Fotot e viruseve: id → (skedari te assets/img/viruset/, kredia ose None për ilustrim)
VIR_FOTO = {
 'virusi': ('virusi.jpg', ('Ed Hardie', 'https://unsplash.com/photos/1C5F88Af9ZU')),
 'krimbi': ('krimbi.jpg', ('Kirill Sh', 'https://unsplash.com/photos/eVWWr6nmDf8')),
 'trojani': ('trojani.jpg', ('Mtheletter, CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:Trojan_Horse_in_the_town_square.jpg', 'Wikimedia Commons')),
 'ransomware': ('ransomware.jpg', None),
 'spyware': ('spyware.jpg', ('Vitaly Gariev', 'https://unsplash.com/photos/lMScFOdgRNg')),
 'infostealer': ('infostealer.jpg', ('Vitaly Gariev', 'https://unsplash.com/photos/ygVEIaDM6DE')),
 'stalkerware': ('stalkerware.jpg', ('Bernd Dittrich', 'https://unsplash.com/photos/WOeiFjKnl-I')),
 'adware': ('adware.jpg', None),
 'botnet': ('botnet.jpg', None),
 'rootkit': ('rootkit.jpg', ('Félix Girault', 'https://unsplash.com/photos/QyhfOCA_ldM')),
}
trupi += '\n'.join(f'''<section class="njohuri" id="{a}">
    <div class="njohuri-koka">{ikona(k)}<div><h2>{t}</h2><small><em>{sub}</em></small></div></div>
    {foto_fig('viruset', *VIR_FOTO.get(a, (None, None)))}<p>{p}</p>
    <dl class="fakte">
        <dt>Si përhapet</dt><dd>{per}</dd>
        <dt>Si e dalloni</dt><dd>{dal}</dd>
        <dt>Si e hiqni</dt><dd>{hiq}</dd>
    </dl>
</section>''' for a, k, t, sub, p, per, dal, hiq in VIR)
trupi += f'''
<section class="njohuri" id="pastrimi">
    <div class="njohuri-koka">{ikona('virus', False)}<div><h2>Si e skanoni pajisjen</h2><small>hap pas hapi</small></div></div>
    <p><strong>Windows:</strong> hapni {m('Windows Security › Virus &amp; threat protection › Scan options')}, zgjidhni <em>Full scan</em> (skanim i plotë). Nëse dyshoni për diçka të fshehur thellë, zgjidhni <em>Microsoft Defender Antivirus (offline scan)</em>: kompjuteri rindizet dhe skanohet para se të nisë Windows-i.</p>
    <p><strong>Android:</strong> hapni Google Play, shtypni ikonën e profilit, pastaj {m('Play Protect › Skano')}. Aplikacionin që nuk fshihet dot, provoni ta çinstaloni në «Safe mode» (mënyra e sigurt), që zakonisht hapet duke mbajtur shtypur «Fik» në ekran.</p>
    <p><strong>iPhone:</strong> përditësoni iOS-in te {m('Settings › General › Software Update')}. Te {m('Settings › General › VPN &amp; Device Management')} nuk duhet të ketë profile që nuk i njihni, përveç nëse telefoni është i punës.</p>
    <p><strong>Pas pastrimit:</strong> ndryshoni fjalëkalimet e rëndësishme nga një pajisje tjetër e pastër, duke filluar nga email-i dhe banka. Nëse asgjë nuk ndihmon, rikthimi në gjendjen e fabrikës është zgjidhja më e sigurt, por ruani më parë fotot dhe dokumentet.</p>
</section>'''
faqe('viruset', 'Njihni viruset: llojet, si përhapen dhe si i hiqni', 'Virusi, krimbi, kali i Trojës, ransomware, spyware, stalkerware dhe të tjerë: si funksionojnë, si përhapen, si i dalloni dhe si i hiqni. Shpjeguar thjesht në shqip.',
     'Viruset', 'VIRUSET', 'Njihni <span class="gradient-teksti">Viruset</span>',
     'Çfarë është në të vërtetë një virus, si ndryshon nga një krimb apo nga një kalë i Trojës, dhe çfarë të bëni kur dyshoni se pajisja juaj është infektuar.',
     trupi, permbajtja=[(a, t) for a, k, t, *_ in VIR] + [('pastrimi', 'Si e skanoni pajisjen')],
     fundi='<section class="kutia-veprimit"><h2>Pesë rregulla që ndalojnë shumicën e tyre</h2><ol><li>Përditësoni sistemin dhe aplikacionet sapo ju del njoftimi.</li><li>Shkarkoni programe vetëm nga faqet zyrtare ose nga dyqanet zyrtare të aplikacioneve.</li><li>Mos hapni attachment (<em>bashkëngjitje</em>) dhe lidhje që nuk i prisnit, edhe kur vijnë nga dikush që e njihni.</li><li>Mbani kopje rezervë të fotove dhe dokumenteve jashtë pajisjes.</li><li>Ndryshoni fjalëkalimin e fabrikës te router-i dhe te çdo pajisje «smart».</li></ol></section>')

# ---------------------------------------------------------------- KOD I HAPUR
MJ = [
 ('bitwarden', 'Bitwarden', 'menaxher fjalëkalimesh', 'Ruan të gjitha fjalëkalimet tuaja të enkriptuara dhe i sinkronizon në telefon, kompjuter dhe shfletues. Krijon fjalëkalime të forta për çdo llogari, që ju të mbani mend vetëm një.', 'Bitwarden, Inc. (SHBA)', 'Android, iPhone, Windows, macOS, Linux, shfletues', 'https://bitwarden.com/download/', 'bitwarden.com', 'Versioni falas mjafton për shumicën e njerëzve.'),
 ('keepassxc', 'KeePassXC', 'menaxher fjalëkalimesh pa cloud', 'Për ata që nuk duan t\'i mbajnë fjalëkalimet në internet: i ruan në një skedar të enkriptuar në kompjuterin tuaj. Ju vendosni ku e mbani dhe si e kopjoni.', 'KeePassXC Team, komunitet vullnetarësh', 'Windows, macOS, Linux', 'https://keepassxc.org/download/', 'keepassxc.org', '!ruani një kopje rezervë të skedarit: nëse e humbni, humbni fjalëkalimet.'),
 ('signal', 'Signal', 'mesazhe dhe thirrje', 'Mesazhe, thirrje dhe video-thirrje me enkriptim nga skaji në skaj për gjithçka, edhe për të dhënat që shumica e aplikacioneve i mbledhin. Mbledh shumë pak informacion për përdoruesit.', 'Signal Technology Foundation, organizatë jofitimprurëse', 'Android, iPhone, Windows, macOS, Linux', 'https://signal.org/download/', 'signal.org', 'Mund ta mbroni me PIN dhe me «Registration Lock», ngjashëm me verifikimin me dy hapa të WhatsApp.'),
 ('firefox', 'Firefox', 'shfletues', 'Shfletues interneti që bllokon vetë shumë gjurmues reklamash dhe ju paralajmëron për faqe të rrezikshme.', 'Mozilla', 'Android, iPhone, Windows, macOS, Linux', 'https://www.firefox.com/', 'firefox.com', 'Shtoni edhe uBlock Origin, më poshtë.'),
 ('ublock', 'uBlock Origin', 'bllokues reklamash', 'Shtojcë shfletuesi që bllokon reklamat, gjurmuesit dhe shumë faqe mashtruese e të rrezikshme. Shumë reklama të rreme në kërkim janë mënyra se si hyjnë viruset; kjo shtojcë i ndal.', 'Raymond Hill (gorhill) dhe kontribuues vullnetarë', 'Firefox, Edge, Opera', 'https://addons.mozilla.org/addon/ublock-origin/', 'addons.mozilla.org (Firefox)', 'Në Chrome nuk ofrohet më që nga gushti 2026. Për Edge, shkarkojeni nga dyqani zyrtar i shtojcave të Microsoft.'),
 ('veracrypt', 'VeraCrypt', 'enkriptim diskesh dhe USB', 'Enkripton një USB, një disk të jashtëm ose një «kasafortë» skedarësh, që askush pa fjalëkalimin të mos i lexojë, edhe nëse i humbni.', 'IDRIX (Francë)', 'Windows, macOS, Linux', 'https://veracrypt.io/', 'veracrypt.io', 'Për diskun e brendshëm, Windows dhe macOS kanë edhe enkriptimin e tyre (BitLocker/Device encryption dhe FileVault).'),
 ('aegis', 'Aegis Authenticator', 'kode verifikimi (2FA) për Android', 'Aplikacion për kodet 6-shifrore të verifikimit me dy hapa, në vend të SMS-ve. Kodet ruhen të enkriptuara dhe mund të bëni kopje rezervë.', 'Beem Development', 'Android', 'https://getaegis.app/', 'getaegis.app (lidhje për Google Play dhe F-Droid)', '!bëni një kopje rezervë të eksportuar: nëse humbni telefonin pa të, humbni kodet.'),
 ('ente-auth', 'Ente Auth', 'kode verifikimi (2FA) për iPhone dhe Android', 'Si Aegis, por punon edhe në iPhone dhe në kompjuter, me kopje rezervë të enkriptuar nga skaji në skaj në cloud.', 'Ente', 'iPhone, Android, Windows, macOS, Linux, web', 'https://ente.com/auth/', 'ente.com/auth', 'E dobishme nëse ndërroni shpesh telefon.'),
 ('tor', 'Tor Browser', 'shfletim anonim', 'Shfletues që e kalon lidhjen tuaj nëpër disa server-a në botë, që faqja të mos e dijë kush jeni dhe ku ndodheni. Përdoret nga gazetarë, aktivistë dhe kushdo që do privatësi të plotë.', 'The Tor Project, organizatë jofitimprurëse (SHBA)', 'Android, Windows, macOS, Linux', 'https://www.torproject.org/download/', 'torproject.org', 'Është më i ngadaltë se shfletuesit e zakonshëm; nuk ju duhet për përdorim të përditshëm.'),
 ('thunderbird', 'Thunderbird', 'email', 'Program email-i për kompjuter dhe telefon, që mbledh disa llogari email-i në një vend dhe bllokon imazhet gjurmuese në email-e.', 'Thunderbird, pjesë e familjes Mozilla', 'Windows, macOS, Linux, Android, iPhone', 'https://www.thunderbird.net/', 'thunderbird.net', ''),
]
trupi = '''<h2>Çfarë do të thotë «kod i hapur»</h2>
<p>Çdo aplikacion është i ndërtuar me kod. Te programet <strong>open source</strong> (<em>me kod të hapur</em>), ky kod është publik: çdo specialist në botë mund ta lexojë dhe të kontrollojë që programi bën vetëm atë që thotë. Shumë prej tyre janë falas dhe mbahen nga organizata jofitimprurëse ose nga komunitete vullnetarësh.</p>
<p>Kod i hapur nuk do të thotë automatikisht «pa gabime». Do të thotë që gabimet dhe sjelljet e dyshimta gjenden më lehtë, sepse shumë sy e shohin. Mjetet më poshtë janë të njohura, përdoren nga miliona njerëz dhe zhvillohen prej vitesh.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> ka faqe false. Hacker-at blejnë reklama në kërkim me emrat e këtyre programeve dhe ju çojnë te kopje me virus. Shkruani vetë adresën zyrtare që japim këtu, ose shkarkoni nga dyqani zyrtar i telefonit.</p>
'''
trupi += '''<section class="karta-mjeti mjeti-fillo" id="fillo">
    <h3>Nuk dini nga t'ia nisni? Filloni me këto tre</h3>
    <p class="mjeti-lloji">3 programe falas · rreth 15 minuta</p>
    <ol class="hapat-fillo">
        <li><a href="#bitwarden"><strong>Bitwarden</strong></a> për fjalëkalimet: instaloni aplikacionin, krijoni një fjalëkalim kryesor të fortë, dhe të gjitha të tjerat i krijon dhe i mban mend ai.</li>
        <li><a href="#ublock"><strong>uBlock Origin</strong></a> në shfletues: bllokon reklamat dhe shumë faqe të rrezikshme. Shkarkojeni vetëm nga dyqani zyrtar i shtojcave; punon më mirë në Firefox.</li>
        <li><a href="#aegis"><strong>Aegis</strong></a> në Android ose <a href="#ente-auth"><strong>Ente Auth</strong></a> në iPhone, për kodet e verifikimit me dy hapa, në vend të SMS-ve që mund të vidhen.</li>
    </ol>
    <p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> kur aktivizoni verifikimin me dy hapa, ruani kodet rezervë që ju jep secila llogari, dhe mos e harroni fjalëkalimin kryesor të Bitwarden. Pa to, mund të mbeteni jashtë llogarive tuaja.</p>
</section>
'''
# Te «Këshillë», një tekst që fillon me «!» shfaqet si paralajmërim «⚠️ BËNI KUJDES:».
# Fotot e mjeteve: id → (skedari te assets/img/mjetet/, kredia ose None për ilustrim)
MJ_FOTO = {
 'bitwarden': ('bitwarden.jpg', ('pamje ekrani: VulcanSphere, GPLv3', 'https://commons.wikimedia.org/wiki/File:Bitwarden_Desktop_2025.7.0_screenshot.webp', 'Wikimedia Commons')),
 'keepassxc': ('keepassxc.jpg', ('pamje ekrani: VulcanSphere, GPL', 'https://commons.wikimedia.org/wiki/File:KeePassXC_2.7.10_entries_screenshot.webp', 'Wikimedia Commons')),
 'signal': ('signal.jpg', ('logo: Signal, domen publik', 'https://commons.wikimedia.org/wiki/File:Signal-Logo.svg', 'Wikimedia Commons')),
 'firefox': ('firefox.jpg', ('pamje ekrani: VulcanSphere, MPL 2.0 / CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:Firefox_133.0.3_on_Linux_screenshot.webp', 'Wikimedia Commons')),
 'ublock': ('ublock.jpg', ('logo: Raymond Hill, domen publik', 'https://commons.wikimedia.org/wiki/File:UBlock_Origin.svg', 'Wikimedia Commons')),
 'veracrypt': ('veracrypt.jpg', None),
 'aegis': ('aegis.jpg', ('pamje ekrani: VulcanSphere, GPLv3', 'https://commons.wikimedia.org/wiki/File:Aegis_Authenticator_3.2_screenshot.png', 'Wikimedia Commons')),
 'ente-auth': ('ente-auth.jpg', None),
 'tor': ('tor.jpg', ('ikona: Usertoop, CC0', 'https://commons.wikimedia.org/wiki/File:Tor-browser-icon.svg', 'Wikimedia Commons')),
 'thunderbird': ('thunderbird.jpg', ('pamje ekrani: Victor Matheus Amaral, CC0', 'https://commons.wikimedia.org/wiki/File:Mozilla_Thunderbird_140_ESR_on_Debian_13_(Trixie)_and_KDE_Plasma_6.png', 'Wikimedia Commons')),
 'localsend': ('localsend.jpg', None),
 'syncthing': ('syncthing.jpg', None),
 'pihole': ('pihole.jpg', None),
 'adguard-home': ('adguard-home.jpg', None),
 'netbird': ('netbird.jpg', None),
 'cryptomator': ('cryptomator.jpg', None),
 'simplewall': ('simplewall.jpg', None),
 'rethink': ('rethink.jpg', None),
}
# GitHub: id → (depoja, yjet më 16 dhjetor 2026)
GH = {
 'bitwarden': ('bitwarden/clients', '14.4k'), 'keepassxc': ('keepassxreboot/keepassxc', '30.6k'),
 'signal': ('signalapp/Signal-Android', '29.8k'), 'ublock': ('gorhill/uBlock', '70.3k'),
 'veracrypt': ('veracrypt/VeraCrypt', '12.4k'), 'ente-auth': ('ente-io/ente', '31.1k'),
 'localsend': ('localsend/localsend', '104.1k'), 'syncthing': ('syncthing/syncthing', '91.7k'),
 'pihole': ('pi-hole/pi-hole', '62.8k'), 'adguard-home': ('AdguardTeam/AdGuardHome', '39.3k'),
 'netbird': ('netbirdio/netbird', '31.8k'), 'cryptomator': ('cryptomator/cryptomator', '16.7k'),
 'simplewall': ('henrypp/simplewall', '9.5k'), 'rethink': ('celzero/rethink-app', '6.1k'),
}
# Mjetet më të njohura në GitHub, të renditura sipas yjeve
MJ_GH = [
 ('localsend', 'LocalSend', 'dërgim skedarësh pa internet', 'Dërgon foto dhe skedarë mes telefonit dhe kompjuterit në të njëjtin rrjet Wi-Fi, të enkriptuar, pa i ngarkuar në internet dhe pa krijuar llogari. Punon edhe mes Android-it dhe iPhone-it.', 'Tien Nam Do, zhvillues i pavarur, dhe kontribuues vullnetarë', 'Android, iPhone, Windows, macOS, Linux', 'https://localsend.org/download', 'localsend.org', 'Kur e merrni një skedar, pranojeni vetëm nëse e prisni dhe e njihni dërguesin.'),
 ('syncthing', 'Syncthing', 'sinkronizim dosjesh pa cloud', 'Mban të njëjtat dosje në disa kompjuterë, direkt nga njëri te tjetri, pa kaluar nga cloud-i i ndonjë kompanie. I dobishëm, për shembull, për dokumentet e zyrës në dy kompjuterë.', 'Syncthing Foundation', 'Windows, macOS, Linux', 'https://syncthing.net/downloads/', 'syncthing.net', '!sinkronizimi nuk është kopje rezervë. Nëse një skedar fshihet ose kodohet nga ransomware (<em>skedarët peng për pagesë</em>), ndryshimi kalon edhe te kompjuteri tjetër. Aktivizoni «File Versioning» dhe mbani edhe një kopje jashtë rrjetit.'),
 ('pihole', 'Pi-hole', 'bllokues reklamash për gjithë rrjetin', 'Bllokon reklamat, gjurmuesit dhe shumë faqe të rrezikshme për të gjitha pajisjet e shtëpisë ose të zyrës njëherësh, edhe për televizorët dhe pajisjet «smart» ku nuk instalohet dot asgjë.', 'The Pi-hole Team, zhvillues vullnetarë', 'Linux (shpesh në një Raspberry Pi) ose Docker', 'https://pi-hole.net/', 'pi-hole.net', 'Për ata me pak përvojë teknike: kërkon një kompjuter të vogël që qëndron gjithmonë i ndezur.'),
 ('adguard-home', 'AdGuard Home', 'bllokues reklamash për gjithë rrjetin', 'Si Pi-hole, bllokon reklamat dhe gjurmuesit për të gjithë rrjetin, por me një panel më të thjeshtë dhe me kontroll prindëror të integruar.', 'Adguard Software Ltd', 'Windows, macOS, Linux (edhe Raspberry Pi)', 'https://adguard.com/en/adguard-home/overview.html', 'adguard.com', 'AdGuard ka edhe aplikacione me pagesë; AdGuard Home është programi falas me kod të hapur.'),
 ('netbird', 'NetBird', 'lidhje e sigurt (VPN) për bizneset', 'U lejon punonjësve të hyjnë nga shtëpia ose në rrugë te kompjuterët dhe programet e zyrës, me lidhje të enkriptuar, pa i nxjerrë ato hapur në internet.', 'NetBird', 'Windows, macOS, Linux, Android, iPhone', 'https://netbird.io/', 'netbird.io', 'Plani falas mbulon deri në 5 përdorues; mund ta instaloni edhe në server-in tuaj.'),
 ('cryptomator', 'Cryptomator', 'enkriptim për cloud-in', 'Enkripton skedarët para se t\'i ruani në Google Drive, Dropbox ose OneDrive. Kompania e cloud-it sheh vetëm skedarë të koduar, jo dokumentet tuaja.', 'Skymatic', 'Windows, macOS, Linux, Android, iPhone', 'https://cryptomator.org/downloads/', 'cryptomator.org', 'Në kompjuter është plotësisht falas; në telefon, versioni falas vetëm i lexon skedarët, ndërsa shkrimi kërkon pagesë.'),
 ('simplewall', 'simplewall', 'firewall (<em>mur zjarri</em>) për Windows', 'Ju tregon cili program kërkon të dalë në internet dhe ju lejon ta lejoni ose ta bllokoni, me një klikim.', 'Henry++ (henrypp), zhvillues i pavarur', 'Windows', 'https://github.com/henrypp/simplewall/releases', 'GitHub (faqja zyrtare e versioneve)', '!është për përdorues me përvojë. Nëse bllokoni gabimisht një program të sistemit, mund të ndalen përditësimet e Windows-it. Shkarkoni versionin e shënuar «Latest», jo «Pre-release».'),
 ('rethink', 'Rethink DNS', 'mur zjarri për Android', 'Ju tregon me cilat server-a lidhet çdo aplikacion, bllokon gjurmuesit dhe ju lejon t\'ia ndaloni internetin një aplikacioni që nuk ka pse ta përdorë.', 'Celzero (RethinkDNS)', 'Android', 'https://rethinkdns.com/app', 'rethinkdns.com (lidhje për Google Play dhe F-Droid)', 'Në telefon shfaqet si «VPN», sepse kështu i filtron lidhjet. Kjo është normale.'),
]
def karta_mjeti(a, n, lloji, p, kush, ku, u, ut, k):
    gh = (f'<br><strong>GitHub:</strong> ⭐ {GH[a][1]} yje · <a href="https://github.com/{GH[a][0]}" target="_blank" rel="noopener">github.com/{GH[a][0]}</a>') if a in GH else ''
    return f'''<section class="karta-mjeti" id="{a}">
    <h3>{n}</h3>
    <p class="mjeti-lloji">{lloji}</p>
    {foto_fig('mjetet', *MJ_FOTO.get(a, (None, None)))}<p>{p}</p>
    <p class="mjeti-te-dhena"><strong>Kush e krijon:</strong> {kush}<br><strong>Ku punon:</strong> {ku}{gh}{(('<br><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> ' + k[1:]) if k.startswith('!') else ('<br><strong>Këshillë:</strong> ' + k)) if k else ''}</p>
    <a class="butoni-shkarkimit" href="{u}" target="_blank" rel="noopener">Shkarkojeni nga {ut} ↗</a>
</section>'''
trupi += '\n'.join(karta_mjeti(*m) for m in MJ)
trupi += '''
<h2 id="github">Më të njohurat në GitHub</h2>
<p>GitHub është vendi ku zhvilluesit e gjithë botës publikojnë kodin e tyre. Yjet (⭐) janë si «pëlqime» nga programuesit: sa më shumë yje, aq më i njohur është projekti dhe aq më shumë sy e kontrollojnë kodin. Këtu janë mjetet e sigurisë dhe të privatësisë me më shumë yje, që u shërbejnë familjeve dhe bizneseve të vogla, të renditura sipas yjeve.</p>
<p><strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong> në GitHub kushdo mund të publikojë, edhe kopje me emra të ngjashëm që fshehin virus. Shkarkoni vetëm nga faqja zyrtare e projektit që japim këtu, ose nga faqja «Releases» e depos zyrtare.</p>
'''
trupi += '\n'.join(karta_mjeti(*m) for m in MJ_GH)
faqe('kod-i-hapur', 'Mjete Sigurie Falas Dhe Të Besueshme, me kod të hapur', 'Menaxherë fjalëkalimesh, aplikacione mesazhesh, bllokues reklamash dhe mjete enkriptimi me kod të hapur: çfarë bën secili, kush e krijon dhe nga e shkarkoni në mënyrë të sigurt.',
     'Mjete Sigurie Falas', 'MJETE SIGURIE FALAS', 'Mjete Sigurie Falas Dhe Të <span class="gradient-teksti">Besueshme</span>',
     'Tetëmbëdhjetë mjete me kod të hapur që ju mbrojnë çdo ditë, nga bazat për çdo familje te më të njohurat në GitHub: çfarë bën secili, kush e krijon dhe nga e shkarkoni në mënyrë të sigurt.',
     trupi, permbajtja=[(a, n) for a, n, *_ in MJ + MJ_GH],
     fundi='<p class="burimi-faktit" style="font-family:var(--shkronja);font-size:.85rem;color:var(--teksti-zbehte);margin-top:2.4rem">Lidhjet çojnë te faqet zyrtare të secilit projekt dhe u kontrolluan më 16 dhjetor 2026; edhe numri i yjeve në GitHub është i asaj dite. Cyberilly nuk merr para nga asnjë prej tyre.</p>')

# ---------------------------------------------------------------- KONFIGURIMI
def udhezim(a, k, t, sub, hyr, hapat, shenim=''):
    li = '\n'.join(f'        <li>{h}</li>' for h in hapat)
    sh = f'\n    <p>{shenim}</p>' if shenim else ''
    return f'''<section class="njohuri" id="{a}">
    <div class="njohuri-koka">{ikona(k, False)}<div><h2>{t}</h2><small>{sub}</small></div></div>
    <p>{hyr}</p>
    <ol class="hapat-udhezimi">
{li}
    </ol>{sh}
</section>'''
IK.update({
 'android': '<rect x="9" y="3.5" width="14" height="25" rx="3"/><path d="M14 25h4"/><path d="M12.5 9.5h7"/>',
 'pc': '<rect x="3.5" y="5.5" width="25" height="16" rx="2"/><path d="M12 27h8M16 21.5V27"/>',
 'router': '<rect x="4" y="18" width="24" height="8" rx="2"/><path d="M9 22h.01M13 22h.01M22 18l3-9M10 18 7 9"/><path d="M12.5 11.5a5 5 0 0 1 7 0M10 8.5a9 9 0 0 1 12 0"/>',
 'chat': '<path d="M5 25.5l1.8-5.2A11 11 0 1 1 11 24.3z"/><path d="M12 14h8M12 18h5"/>',
 'llogari': '<circle cx="16" cy="11" r="5"/><path d="M6 27c1-5.5 5-8 10-8s9 2.5 10 8"/>',
})
DEV = [
 udhezim('android', 'android', 'Telefoni Android', 'rreth 10 minuta', 'Emrat e menyve ndryshojnë pak sipas markës (Samsung, Xiaomi, Pixel…), por hapat janë të njëjtë.', [
  f'<strong>Përditësimet.</strong> {m("Cilësimet › Sistemi › Përditësimi i sistemit")} (te Samsung: {m("Cilësimet › Përditësimi i softuerit")}). Instaloni çdo përditësim sigurie sapo t\'ju dalë.',
  '<strong>Bllokimi i ekranit.</strong> Përdorni PIN me të paktën 6 shifra, bashkë me gjurmën e gishtit ose fytyrën. Vizatimet e thjeshta (si «L» ose «Z») merren me mend lehtë.',
  f'<strong>Google Play Protect.</strong> Në Google Play shtypni ikonën e profilit, pastaj {m("Play Protect")}, dhe sigurohuni që skanimi i aplikacioneve është aktiv.',
  f'<strong>Mos lejoni aplikacione nga jashtë.</strong> Te {m("Cilësimet › Aplikacionet › Qasje e veçantë › Instalo aplikacione të panjohura")}, asnjë aplikacion nuk duhet të ketë leje, sidomos shfletuesi dhe WhatsApp-i. Shumica e viruseve në Android vijnë si skedarë APK.',
  f'<strong>Lejet.</strong> Te {m("Cilësimet › Siguria dhe privatësia › Menaxheri i lejeve")} shikoni kush ka qasje te vendndodhja, mikrofoni, kamera dhe SMS-të. Hiqni lejet që nuk kanë kuptim.',
  f'<strong>Gjetja e telefonit.</strong> Aktivizoni Find Hub (më parë «Find My Device») te {m("Cilësimet › Google")}, që ta gjeni, ta bllokoni ose ta fshini nga larg nëse e humbni.',
  f'<strong>Mbrojtja nga vjedhja.</strong> Te {m("Cilësimet › Google › Të gjitha shërbimet › Mbrojtja nga vjedhja")} aktivizoni bllokimin automatik kur telefoni rrëmbehet nga dora.',
 ]),
 udhezim('iphone', 'android', 'iPhone', 'rreth 10 minuta', 'iPhone-i nuk ka menu në shqip, ndaj shtigjet i japim në anglisht, siç i shihni në telefon.', [
  f'<strong>Përditësimet automatike.</strong> {m("Settings › General › Software Update › Automatic Updates")}: aktivizoni të gjitha opsionet.',
  f'<strong>Kodi.</strong> Te {m("Settings › Face ID &amp; Passcode")} përdorni kod me 6 shifra ose më të gjatë.',
  f'<strong>Mbrojtja e telefonit të vjedhur.</strong> Te {m("Settings › Face ID &amp; Passcode › Stolen Device Protection")} aktivizojeni. Kështu, edhe kush e di kodin tuaj nuk ndryshon dot fjalëkalimin e Apple Account pa fytyrën ose gjurmën tuaj.',
  f'<strong>Find My.</strong> {m("Settings › [emri juaj] › Find My › Find My iPhone")}: aktiv.',
  f'<strong>Verifikimi me dy hapa.</strong> Te {m("Settings › [emri juaj] › Sign-In &amp; Security")} kontrolloni që Two-Factor Authentication është aktiv dhe numri i besuar është i saktë.',
  f'<strong>Safety Check.</strong> {m("Settings › Privacy &amp; Security › Safety Check")} ju tregon me kë ndani vendndodhjen dhe kush ka qasje, dhe ju lejon t\'i ndërprisni të gjitha njëherësh.',
 ]),
 udhezim('windows', 'pc', 'Kompjuteri me Windows', 'rreth 15 minuta', 'Windows 10 dhe 11 kanë gjithçka që ju duhet; nuk keni nevojë të blini antivirus.', [
  f'<strong>Përditësimet.</strong> {m("Settings › Windows Update")}: instaloni gjithçka dhe mos i shtyni përditësimet për javë të tëra.',
  f'<strong>Antivirusi.</strong> Hapni {m("Windows Security › Virus &amp; threat protection")} dhe kontrolloni që Real-time protection (<em>mbrojtja në kohë reale</em>) është aktive.',
  '<strong>Hyrja.</strong> Përdorni Windows Hello (PIN, fytyrë ose gjurmë) dhe mos e lini kompjuterin pa fjalëkalim.',
  f'<strong>Enkriptimi.</strong> Te {m("Settings › Privacy &amp; security › Device encryption")} (ose BitLocker në Windows Pro) aktivizojeni dhe ruani çelësin e rikuperimit në një vend të sigurt.',
  '<strong>Llogaria e përditshme.</strong> Për punën e zakonshme përdorni një llogari Standard (<em>llogari të thjeshtë</em>), jo llogarinë e administratorit. Kështu programet e këqija nuk ndryshojnë dot sistemin pa pyetur.',
  '<strong>Kopja rezervë.</strong> Ruani dokumentet dhe fotot në OneDrive ose në një disk të jashtëm që e lidhni vetëm kur bëni kopjen.',
  '<strong>Programet.</strong> Shkarkoni vetëm nga faqet zyrtare ose nga Microsoft Store. Programet cracked (<em>programet pirate</em>) janë rruga kryesore e vjedhësve të të dhënave.',
 ]),
 udhezim('router', 'router', 'Router-i i shtëpisë', 'rreth 15 minuta', 'Router-i është dera e gjithë shtëpisë në internet. Nëse jua ka dhënë operatori, mund t\'u kërkoni atyre t\'ju ndihmojnë me këto hapa.', [
  '<strong>Hyni në panelin e router-it.</strong> Adresa dhe të dhënat e hyrjes zakonisht janë në etiketën poshtë router-it, shpesh <code>192.168.1.1</code> ose <code>192.168.0.1</code>.',
  '<strong>Ndryshoni fjalëkalimin e administratorit</strong> (jo atë të Wi-Fi-së). Fjalëkalimet e fabrikës janë ato që shfrytëzoi botnet-i Mirai për të marrë nën kontroll qindra mijëra pajisje.',
  '<strong>Siguria e Wi-Fi-së.</strong> Zgjidhni WPA3, ose WPA2 (AES) nëse pajisjet tuaja nuk e mbështesin WPA3. Kurrë WEP ose rrjet të hapur. Fjalëkalimi i Wi-Fi-së: të paktën 12 karaktere.',
  '<strong>Fikni WPS-në.</strong> Butoni dhe kodi WPS e bëjnë më të lehtë hyrjen në rrjet, edhe për të huajt.',
  '<strong>Përditësoni firmware-in</strong>, ose aktivizoni përditësimin automatik nëse router-i e ka.',
  '<strong>Rrjet për mysafirët.</strong> Krijoni një rrjet Guest për vizitorët dhe për pajisjet «smart» (TV, kamera, llamba), që të mos jenë në të njëjtin rrjet me kompjuterët tuaj.',
  '<strong>Fikni Remote management</strong> (<em>menaxhimin nga larg</em>) nëse nuk ju duhet.',
 ], 'Router-ët shumë të vjetër që nuk marrin më përditësime duhet zëvendësuar. Pyesni operatorin: shpesh e ndërrojnë falas.'),
 udhezim('whatsapp', 'chat', 'WhatsApp', 'rreth 5 minuta', 'Llogaria e WhatsApp është nga më të vjedhurat në Shqipëri dhe Kosovë. Këto hapa e mbyllin derën.', [
  f'<strong>Verifikimi me dy hapa.</strong> {m("Cilësimet › Llogaria › Verifikimi me dy hapa")} (Settings › Account › Two-step verification): vendosni një PIN 6-shifror dhe një email rikuperimi.',
  f'<strong>Passkey.</strong> Te {m("Cilësimet › Llogaria › Passkeys")} krijoni një passkey, që hyrja të kërkojë fytyrën, gjurmën ose kodin e telefonit tuaj.',
  f'<strong>Pajisjet e lidhura.</strong> Te {m("Cilësimet › Linked devices")} (<em>Pajisjet e lidhura</em>) kontrolloni rregullisht dhe dilni nga çdo pajisje që nuk e njihni.',
  f'<strong>Grupet.</strong> {m("Cilësimet › Privatësia › Grupet")}: zgjidhni «Kontaktet e mia», që të panjohurit të mos ju shtojnë në grupe mashtruese.',
  f'<strong>Thirrjet.</strong> {m("Cilësimet › Privatësia › Thirrjet")}: aktivizoni heshtjen e thirrësve të panjohur.',
  f'<strong>Adresa IP.</strong> Te {m("Cilësimet › Privatësia › Të avancuara")} aktivizoni mbrojtjen e adresës IP në thirrje.',
  '<strong>Kodi 6-shifror</strong> që ju vjen me SMS nuk i jepet askujt, as «shokut», as «WhatsApp-it». Kush e kërkon, po përpiqet t\'jua marrë llogarinë.',
 ]),
 udhezim('google', 'llogari', 'Llogaria Google (Gmail)', 'rreth 10 minuta', 'Email-i është çelësi i të gjitha llogarive të tjera: kush e merr atë, rivendos fjalëkalimet e gjithçkaje.', [
  f'<strong>Kontrolli i sigurisë.</strong> Hapni {m("myaccount.google.com/security-checkup")} dhe ndiqni çdo rekomandim.',
  f'<strong>Verifikimi me 2 hapa.</strong> Te {m("myaccount.google.com › Siguria")} aktivizoni «Verifikimi me 2 hapa». Zgjidhni njoftimet në telefon ose një aplikacion autentifikimi, jo vetëm SMS.',
  f'<strong>Passkey.</strong> Në të njëjtën faqe, te seksioni «Passkeys», krijoni passkeys: hyrja bëhet me fytyrë ose gjurmë dhe nuk vidhet dot me një faqe false.',
  '<strong>Rikuperimi.</strong> Kontrolloni që numri i telefonit dhe email-i i rikuperimit janë të sakta dhe tuajat.',
  '<strong>Pajisjet tuaja.</strong> Te «Pajisjet tuaja» dilni nga çdo pajisje që nuk e njihni.',
  '<strong>Aplikacionet e lidhura.</strong> Hiqni qasjen e aplikacioneve dhe faqeve që nuk i përdorni më.',
 ]),
 udhezim('facebook', 'llogari', 'Facebook dhe Instagram', 'rreth 5 minuta', 'Të dyja menaxhohen nga e njëjta qendër llogarish e Meta-s.', [
  f'<strong>Verifikimi me dy hapa.</strong> {m("Accounts Center › Password and security › Two-factor authentication")}: zgjidhni aplikacion autentifikimi ose passkey.',
  f'<strong>Ku jeni të lidhur.</strong> Te {m("Password and security › Where you\'re logged in")} dilni nga pajisjet që nuk i njihni.',
  f'<strong>Njoftimet e hyrjes.</strong> Te {m("Password and security › Login alerts")} aktivizoni njoftimet kur dikush hyn nga një pajisje e re.',
  f'<strong>Security Checkup.</strong> Te {m("Password and security › Security Checkup")} kontrolloni gjithçka me një kalim.',
  '<strong>Mesazhet «nga Meta».</strong> Meta nuk ju shkruan në Messenger ose me email për t\'ju thënë se faqja do t\'ju mbyllet brenda 24 orësh. Këto janë mashtrime për të vjedhur llogarinë.',
 ]),
 udhezim('femijet', 'llogari', 'Fëmijët online', 'rreth 20 minuta, bashkë me fëmijën', 'Kontrollet prindërore ndihmojnë, por mbrojtja më e fortë është një fëmijë që ju tregon kur diçka nuk shkon. Bëjini këto hapa bashkë me të, jo fshehurazi.', [
  '<strong>Android:</strong> instaloni aplikacionin zyrtar <strong>Google Family Link</strong> në telefonin tuaj dhe lidhni llogarinë e fëmijës. Me të vendosni kohën e ekranit, miratoni aplikacionet e reja dhe shihni ku ndodhet telefoni.',
  f'<strong>iPhone:</strong> te {m("Settings › Screen Time")} zgjidhni që telefoni është i fëmijës, ose konfigurojeni nga iPhone-i juaj përmes Family Sharing. Aktivizoni «Ask to Buy», që çdo blerje ose aplikacion i ri të kërkojë miratimin tuaj.',
  '<strong>Kompjuteri me Windows:</strong> krijoni për fëmijën një llogari të veçantë dhe lidheni me <strong>Microsoft Family Safety</strong>.',
  '<strong>YouTube:</strong> për fëmijët e vegjël përdorni YouTube Kids; për më të rriturit, aktivizoni llogarinë e mbikëqyrur.',
  '<strong>Lojërat dhe bisedat:</strong> në lojërat online, mbyllni bisedat me të panjohurit dhe kontrolloni kush mund t\'i shkruajë.',
  '<strong>Rregullat e shtëpisë:</strong> askush nuk kërkon foto, adresa apo fjalëkalime; asnjë takim me dikë të njohur vetëm online; dhe mbi të gjitha: «nëse diçka të tremb ose të bën të ndihesh keq, ma trego, dhe nuk do të zemërohem».',
 ], 'Nëse një i rritur i panjohur i kërkon fëmijës foto ose e kërcënon, mos e fshini bisedën: ruani pamjet e ekranit dhe lajmëroni policinë.'),
]
trupi = '<p>Shumica e sulmeve nuk kalojnë falë hakerëve gjenialë. Kalojnë sepse një cilësim i thjeshtë ka mbetur ashtu siç doli nga fabrika. Zgjidhni pajisjen tuaj dhe ndiqni hapat me radhë. Nuk ju duhet asnjë program shtesë.</p>\n' + '\n'.join(DEV)
faqe('konfigurimi', 'Pajisjet, të rregulluara siç duhet: udhëzime hap pas hapi', 'Udhëzime hap pas hapi për sigurinë e telefonit Android, iPhone-it, kompjuterit me Windows, router-it, WhatsApp-it, llogarisë Google, Facebook-ut dhe për fëmijët online.',
     'Konfigurimi', 'KONFIGURIMI', 'Pajisjet, Të Rregulluara <span class="gradient-teksti">Siç Duhet</span>',
     'Udhëzime hap pas hapi për telefonin, kompjuterin, router-in dhe aplikacionet që përdorni çdo ditë. Rreth një orë për të gjitha, dhe i keni bërë për vite.',
     trupi, permbajtja=[('android', 'Android'), ('iphone', 'iPhone'), ('windows', 'Windows'), ('router', 'Router-i'), ('whatsapp', 'WhatsApp'), ('google', 'Google'), ('facebook', 'Facebook dhe Instagram'), ('femijet', 'Fëmijët online')],
     fundi='<p class="burimi-faktit" style="font-family:var(--shkronja);font-size:.85rem;color:var(--teksti-zbehte);margin-top:2.4rem">Menytë ndryshojnë nga një version në tjetrin. Nëse nuk e gjeni një cilësim, kërkojeni me emër te kërkimi i Cilësimeve, ose <a href="../#ndihme">na shkruani</a>.</p>')


# ---------------------------------------------------------------- BIZNESET
IK.update({
 'arkiv': '<rect x="4" y="5" width="24" height="7" rx="1.5"/><path d="M6 12v14h20V12M13 17h6"/>',
 'fature': '<path d="M8 3.5h16v25l-3-2-2.7 2-2.6-2-2.7 2-2.6-2-2.4 2z"/><path d="M12 10h8M12 14.5h8M12 19h5"/>',
 'web': '<circle cx="16" cy="16" r="12"/><path d="M4 16h24M16 4c3.5 3.5 3.5 20.5 0 24M16 4c-3.5 3.5-3.5 20.5 0 24"/>',
 'alarm': '<path d="M16 4 3 27h26z"/><path d="M16 12v7M16 23h.01"/>',
 'ekip': '<circle cx="11" cy="11" r="4"/><circle cx="22" cy="12" r="3.2"/><path d="M3.5 26c.8-5 3.8-7.5 7.5-7.5s6.7 2.5 7.5 7.5M18.5 19.5c3.6-.6 7.2 1.3 8.5 6"/>',
})
BIZ = [
 udhezim('kopjet', 'arkiv', 'Kopjet rezervë', 'mbrojtja nr. 1 kundër ransomware', 'Nëse një ditë nuk hapet asnjë skedar, pyetja e vetme që ka rëndësi është: a kemi kopje? Ndiqni rregullin <strong>3-2-1</strong>.', [
  '<strong>3 kopje</strong> të të dhënave të rëndësishme: origjinali dhe dy kopje.',
  '<strong>2 vende të ndryshme</strong>: për shembull një disk i jashtëm dhe një shërbim cloud.',
  '<strong>1 kopje jashtë zyrës dhe jashtë rrjetit</strong>: një disk që e lidhni vetëm kur bëni kopjen dhe pastaj e hiqni. Ransomware (<em>skedarët peng për pagesë</em>) kodon edhe kopjet që janë gjithmonë të lidhura.',
  '<strong>Automatizojeni.</strong> Kopjet që varen nga kujtesa e dikujt, harrohen. Vendosni kopje automatike çdo ditë ose çdo javë.',
  '<strong>Provojeni rikthimin.</strong> Një herë në tre muaj, rikthejeni një skedar nga kopja. Një kopje që nuk është provuar kurrë nuk është kopje.',
  '<strong>Mos harroni:</strong> programin e kontabilitetit, email-et, kontaktet e klientëve dhe faqen web.',
 ]),
 udhezim('qasja', 'llogari', 'Qasja dhe llogaritë', 'kush hyn ku', 'Shumica e sulmeve ndaj bizneseve të vogla fillojnë me një fjalëkalim të vjedhur. Mbyllni dyert që nuk ju duhen.', [
  '<strong>Çdo punonjës me llogarinë e vet.</strong> Asnjë llogari të përbashkët si «zyra@» me një fjalëkalim që e dinë të gjithë.',
  '<strong>Verifikimi me dy hapa kudo</strong>, në radhë të parë te email-i, banka online dhe programi i kontabilitetit.',
  '<strong>Administratorë sa më pak.</strong> Të drejtat e plota u jepen vetëm atyre që i duhen vërtet.',
  '<strong>Menaxher fjalëkalimesh për ekipin</strong>, si <a href="../kod-i-hapur/#bitwarden">Bitwarden</a>, në vend që fjalëkalimet të ndahen në WhatsApp ose në letra.',
  '<strong>Kur ikën dikush</strong>, mbyllni llogaritë e tij të njëjtën ditë dhe ndryshoni fjalëkalimet që i dinte.',
  '<strong>Një herë në tre muaj</strong>, shikoni listën e llogarive dhe hiqni ato që nuk përdoren.',
 ]),
 udhezim('faturat', 'fature', 'Faturat e rreme dhe ndryshimi i IBAN-it', 'mashtrimi që kushton më shumë', 'Një email nga «furnitori» thotë: «Kemi ndryshuar bankë, paguani faturën në këtë IBAN të ri». Email-i duket i saktë, sepse shpesh vjen nga llogaria e vërtetë e furnitorit, e hakuar. Paratë shkojnë te hacker-at dhe rrallë kthehen.', [
  '<strong>Çdo ndryshim IBAN-i verifikohet me telefon</strong>, në numrin që e keni nga më parë, kurrë në numrin që jepet në vetë email-in.',
  '<strong>Dy persona</strong> miratojnë pagesat mbi një shumë të caktuar.',
  '<strong>Urgjenca është shenjë alarmi.</strong> «Drejtori» që nga mbledhja kërkon një transfertë urgjente ose karta dhuratë: pyeteni me telefon.',
  '<strong>Shikoni adresën e dërguesit</strong> shkronjë për shkronjë: <code>furnitori-al.com</code> nuk është <code>furnitori.al</code>.',
  '<strong>Nëse paguat në llogarinë e gabuar</strong>, telefononi menjëherë bankën: në orët e para paratë ndonjëherë mund të ndalen.',
 ]),
 udhezim('pajisjet', 'pc', 'Pajisjet e zyrës', 'kompjuterë, telefona, printerë', 'Çdo pajisje e lidhur me internetin është një derë. Mbajini të gjitha të mbyllura njësoj.', [
  '<strong>Listë e pajisjeve:</strong> dijeni sa kompjuterë, telefona pune, printerë, kamera dhe router-a keni, dhe kush i përdor.',
  '<strong>Përditësime automatike</strong> në të gjitha; pajisjet që nuk marrin më përditësime, zëvendësojini.',
  '<strong>Enkriptim dhe kyçje e ekranit</strong> në çdo laptop dhe telefon pune. Laptopi i humbur pa enkriptim do të thotë të dhënat e klientëve në duart e kujtdo.',
  '<strong>Antivirusi:</strong> Microsoft Defender mjafton për shumicën e zyrave të vogla, nëse është aktiv dhe i përditësuar.',
  '<strong>Wi-Fi i veçantë për klientët</strong>, i ndarë nga rrjeti ku punojnë kompjuterët e zyrës.',
  '<strong>Printerët dhe kamerat:</strong> ndryshoni fjalëkalimet e fabrikës.',
 ], 'Hapat e detajuar për çdo pajisje i gjeni te <a href="../konfigurimi/">Konfigurimi</a>.'),
 udhezim('faqja-web', 'web', 'Faqja web dhe domeni', 'vitrina juaj në internet', 'Një faqe e hakuar mund të shpërndajë viruse te klientët tuaj, dhe një domen i skaduar mund të blihet nga dikush tjetër.', [
  '<strong>HTTPS</strong> kudo: faqja duhet të hapet me drynin në shfletues.',
  '<strong>Përditësoni</strong> WordPress-in, temën dhe shtojcat, dhe fshini shtojcat që nuk i përdorni.',
  '<strong>Llogaria e administratorit</strong> me fjalëkalim të gjatë dhe verifikim me dy hapa.',
  '<strong>Kopje rezervë e faqes</strong>, të ruajtur jashtë serverit ku ndodhet faqja.',
  '<strong>Domeni:</strong> rinovim automatik, verifikim me dy hapa te kompania ku e keni regjistruar, dhe një email kontakti që e lexoni.',
  '<strong>Email-i i biznesit:</strong> kërkojini atij që ju menaxhon domenin të vendosë SPF, DKIM dhe DMARC. Këto rregulla e bëjnë shumë më të vështirë që dikush të dërgojë email-e false në emrin tuaj.',
 ]),
 udhezim('incidenti', 'alarm', 'Kur ndodh incidenti', 'plani që e shkruani sot', 'Në momentin e sulmit nuk ka kohë për të menduar. Shkruajeni planin sot, në letër, dhe mbajeni diku ku e gjen kushdo.', [
  '<strong>Shkëputeni pajisjen nga rrjeti</strong>: hiqni kabllon e internetit dhe fikni Wi-Fi-në. Kjo ndalon përhapjen te pajisjet e tjera.',
  '<strong>Telefononi personin përgjegjës</strong>: kush është, cili është numri i tij dhe kush e zëvendëson kur mungon.',
  '<strong>Mos paguani për t\'i liruar skedarët</strong> dhe mos negocioni vetë me hacker-at.',
  '<strong>Ruani provat:</strong> fotografoni ekranin, mesazhet dhe email-et e dyshimta. Mos fshini asgjë.',
  '<strong>Ndryshoni fjalëkalimet</strong> nga një pajisje e pastër, duke filluar nga email-i dhe banka.',
  '<strong>Njoftoni:</strong> bankën nëse ka para në mes; policinë; dhe autoritetin kombëtar të sigurisë kibernetike (në Shqipëri, AKCESK). Nëse janë prekur të dhëna personale të klientëve, ligji mund t\'ju detyrojë të njoftoni edhe Komisionerin për mbrojtjen e të dhënave personale.',
  '<strong>Rikthejeni nga kopjet</strong>, vetëm pasi të jeni të sigurt që hacker-i nuk është më brenda.',
 ], 'Nuk e dini nga t\'ia filloni? <a href="../#ndihme">Na shkruani</a>.'),
 udhezim('ekipi', 'ekip', 'Ekipi juaj', 'mbrojtja më e lirë dhe më e fortë', 'Programet më të shtrenjta nuk ndihmojnë nëse dikush i jep fjalëkalimin një telefonate. Ekipi duhet të dijë dy gjëra: si duken mashtrimet dhe që askush nuk ndëshkohet kur gabon.', [
  '<strong>Bëni bashkë kuizin</strong> <a href="../#kuizi">«I sigurt apo mashtrim?»</a>: çdo herë dalin mesazhe të reja.',
  '<strong>Një rregull i vetëm:</strong> «Ndal dhe verifiko». Çdo kërkesë për para, fjalëkalime apo kode verifikohet me një rrugë tjetër.',
  '<strong>Raportimi pa frikë:</strong> kush klikoi gabim dhe e tregon menjëherë, ju kursen ditë pune. Kush fshihet nga frika, ju kushton shumë më shumë.',
  '<strong>Pesë minuta në muaj:</strong> ndani me ekipin një lajm nga <a href="../lajme/">Lajmet</a> dhe flisni për të.',
 ]),
]
trupi = '<p>Bizneset e vogla mendojnë shpesh se janë «shumë të vogla» për hacker-at. Përkundrazi, janë objektivi i preferuar: kanë para, të dhëna klientësh dhe më pak mbrojtje se kompanitë e mëdha. Këto shtatë fusha mbulojnë pjesën më të madhe të rrezikut, pa ju kërkuar një departament IT.</p>\n' + '\n'.join(BIZ)
faqe('bizneset', 'Siguria për bizneset e vogla: udhëzime hap pas hapi', 'Kopjet rezervë, qasja, faturat e rreme, pajisjet, faqja web, plani për incidentin dhe ekipi: udhëzime të thjeshta sigurie për bizneset e vogla.',
     'Bizneset', 'BIZNESET', 'Siguria Për <span class="gradient-teksti">Bizneset E Vogla</span>',
     'Shtatë fusha që mbrojnë një biznes të vogël nga shumica e sulmeve, të shpjeguara thjesht dhe hap pas hapi.',
     trupi, permbajtja=[('kopjet', 'Kopjet rezervë'), ('qasja', 'Qasja'), ('faturat', 'Faturat e rreme'), ('pajisjet', 'Pajisjet'), ('faqja-web', 'Faqja web'), ('incidenti', 'Incidenti'), ('ekipi', 'Ekipi')])

# ---------------------------------------------------------------- KANALI (videot e Cyberilly)
# Shtoni videot e reja në fillim të listës: (skedari në assets/video/ pa .mp4, titulli, përshkrimi, lidhja në YouTube ose '')
VIDEOT = [
 ('reel-mashtrim-apo-jo', 'Mashtrim apo jo?', 'Një SMS «nga posta» kërkon 1,99 € për pakon tuaj. Keni 5 sekonda të vendosni, pastaj shihni 3 shenjat që e tradhtojnë mashtrimin.', ''),
 ('reel-whatsapp-dy-hapa', 'Mbyllni derën e WhatsApp-it', 'Verifikimi me dy hapa në WhatsApp, në një minutë: ku ndodhet në cilësime dhe pse ju mbron kur dikush ju kërkon «kodin me 6 shifra».', ''),
 ('reel-fjalekalimi-123456', '23,2 milionë llogari me «123456»', 'Çfarë gjeti Qendra Kombëtare e Sigurisë Kibernetike e Britanisë te fjalëkalimet e rrjedhura, dhe si krijoni një fjalëkalim të fortë që e mbani mend.', ''),
]
trupi = '''<p>Videot tona janë të shkurtra, në shqip dhe me shembuj nga jeta e përditshme: një SMS i dyshimtë, një kod që nuk duhet ta jepni, një fjalëkalim që gjendet në një sekondë. Animacionet dhe muzika krijohen nga Cyberilly me ndihmën e AI; nuk përdorim zëra ose fytyra të njerëzve të vërtetë.</p>
<p><a class="butoni-shkarkimit" href="https://www.youtube.com/@Cyberilly" target="_blank" rel="noopener">Ndiqni kanalin në YouTube ↗</a> <a class="butoni-shkarkimit" href="https://www.instagram.com/cyberilly.al/" target="_blank" rel="noopener">Instagram ↗</a></p>
<div class="videot">
''' + '\n'.join(f'''<figure class="video-karta" id="{f}">
    <video controls preload="none" playsinline poster="../assets/video/{f}.jpg" width="720" height="1280"><source src="../assets/video/{f}.mp4" type="video/mp4"></video>
    <figcaption><strong>{t}</strong><span>{d}</span><small>Krijuar me ndihmën e AI · animacion dhe muzikë origjinale{(' · <a href="' + yt + '" target="_blank" rel="noopener">në YouTube ↗</a>') if yt else ''}</small></figcaption>
</figure>''' for f, t, d, yt in VIDEOT) + '\n</div>'
faqe('kanali', 'Videot e Cyberilly: siguria me shembuj nga jeta e përditshme', 'Video të shkurtra në shqip për mashtrimet, fjalëkalimet dhe llogaritë: shikojini këtu ose në kanalin e Cyberilly në YouTube.',
     'YouTube', 'VIDEO', 'Kanali I <span class="gradient-teksti">Cyberilly</span>',
     'Video të shkurtra që shpjegojnë sigurinë me shembuj nga jeta e përditshme. Çdo video e krijuar me ndihmën e AI shënohet qartë.',
     trupi)

# ---------------------------------------------------------------- TRENDET
# Shtoni trendet e reja në fillim: (id, data, titulli, përshkrimi i shkurtër, burimi, url, kredia e fotos)
# Foto: një foto falas nga Unsplash, e prerë 1200×630 te assets/img/trendet/<id>.jpg, kredia = ('Fotografi', 'lidhja e fotos').
# Nëse nuk gjendet foto e përshtatshme: node tools/trend_foto.js <id> "<shifra>" "<titulli i shkurtër>" "<burimi · data>" dhe kredia = None.
TRENDET = [
 ('ransomware-grupet-dyfishuar-2026', '15 dhjetor 2026', 'Sulmet që mbajnë skedarët peng u trefishuan në katër vjet',
  'Sipas një studimi të NordLayer (shërbim sigurie për bizneset, pjesë e kompanisë Nord Security), që analizoi më shumë se 35.000 njoftime në faqet ku hacker-at publikojnë viktimat e tyre, nga nëntori 2021 deri në tetor 2026, grupet aktive të ransomware (<em>skedarët peng për pagesë</em>) u rritën nga 82 në 173, ndërsa sulmet e publikuara nga 3.694 në 11.328 në vit. Mesatarisht, sot regjistrohen rreth 31 sulme në ditë, nga 10 që ishin. Rreth një në pesë viktima të publikuara vjen nga një grup i ri, i krijuar po atë vit.',
  'The Hacker News', 'https://thehackernews.com/expert-insights/2026/12/ransomware-groups-doubled-and-attacks.html', None),
 ('ai-skedare-llogari-personale-2026', '21 dhjetor 2026', 'Një në katër skedarë pune që u jepen mjeteve të inteligjencës artificiale kalon përmes llogarive personale',
  'Kompania e sigurisë NROC Security analizoi rreth 280.000 përdorime të AI në kompanitë e klientëve të saj dhe gjeti se një e katërta e skedarëve të punës që punonjësit ngarkojnë te këto mjete kalon përmes llogarive falas ose personale, jashtë kontrollit të kompanisë. Rreth një në katër punonjës i përdor të paktën një herë në javë, nga rreth një në shtatë në fillim të vitit. Studiuesit këshillojnë që kompanitë të zgjedhin së pari cilat shërbime dhe llogari lejohen, dhe pastaj të vendosin mbrojtje për secilën.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/12/21/employee-ai-use-sensitive-data/', None),
 ('ncc-ransomware-rekord-nentor-2026', '17 dhjetor 2026', 'Nëntori 2026: rekord i sulmeve që mbajnë skedarët peng, 1.319 në një muaj',
  'Sipas NCC Group, në nëntor 2026 u regjistruan 1.319 sulme ransomware (<em>skedarët peng për pagesë</em>) në botë, 15% më shumë se në tetor dhe 88% më shumë se në nëntor 2025. Është shifra më e lartë mujore që kompania ka regjistruar ndonjëherë. Amerika e Veriut kishte 55% të sulmeve dhe Evropa 19%, ndërsa për herë të parë këtë vit sektori më i goditur ishin bizneset që shesin produkte dhe shërbime për konsumatorët.',
  'NCC Group', 'https://www.nccgroup.com/newsroom/global-ransomware-attacks-hit-all-time-high-in-november-2026-according-to-ncc-group/', None),
 ('phishing-sherbime-falas-2026', '30 dhjetor 2026', 'Pothuajse një e treta e faqeve të phishing-ut ngrihen në shërbime falas të kompanive të njohura',
  'Studiuesit e PhishEye analizuan 29.300 gjurmë faqesh mashtruese nga korriku deri në tetor dhe gjetën 9.169 prej tyre në platforma falas për ndërtimin dhe ruajtjen e faqeve. Shërbimet e Google, Cloudflare, Vercel dhe GitHub Pages mbanin 83,1% të tyre, sepse aty hacker-at ngrenë faqe false shpejt, falas dhe me adresa që duken të besueshme.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/12/30/phisheye-phishing-website-hosting-report/', None),
 ('sophos-spitalet-ransomware-2026', '14 dhjetor 2026', 'Spitalet paguajnë mesatarisht 1,5 milionë dollarë për ransomware',
  'Sipas raportit të Sophos për ransomware në shëndetësi, pagesa mesatare (mediana) e spitaleve dhe klinikave që paguan arriti në 1,5 milionë dollarë. Në 77% të rasteve sulmi nisi nga identiteti: phishing, fjalëkalime të vjedhura ose të gjetura me provë. Shëndetësia kishte edhe rikuperimin më të gjatë nga të gjithë sektorët: mesatarisht 3,87 javë.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/12/14/sophos-healthcare-ransomware-attacks-report/', None),
 ('mcafee-mashtrime-festash-2026', '25 nëntor 2026', '42% e amerikanëve thonë se kanë rënë pre e një mashtrimi gjatë blerjeve të festave',
  'Sipas një sondazhi të McAfee, 42% e amerikanëve thonë se kanë rënë pre e një mashtrimi gjatë blerjeve të festave, nga 22% në 2025, ndërsa vetëm 75% besojnë se e dallojnë një mashtrim online (90% një vit më parë). Nga ata që humbën para, 60% humbën 100 dollarë ose më shumë. Markat më të imituara: Amazon me 40% dhe Temu me 33%. Kujdes: krahasimi bëhet mes dy sondazheve të ndryshme.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/11/25/mcafee-holiday-shopping-scams-report/', None),
 ('check-point-microsoft-imitim-2026', '19 tetor 2026', 'Microsoft është marka që hacker-at imitojnë më shumë',
  'Sipas Check Point Research, në korrik–shtator 2026, Microsoft ishte marka e imituar në 33% të përpjekjeve për phishing me marka të njohura, nga 23% në tremujorin e mëparshëm. Pas saj vinin Apple dhe Google me nga 8%. Arsyeja: fjalëkalimi i një llogarie Microsoft të punës mund të hapë gjithë sistemin e një kompanie.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/10/19/check-point-brand-impersonation-scams-q3-2026-report/', None),
 ('zimperium-phishing-telefon-2026', '24 dhjetor 2026', 'Phishing-u në telefonat e punonjësve u rrit me 380%',
  'Sipas raportit vjetor të Zimperium për rreziqet në telefona, ngjarjet e phishing të zbuluara në telefonat e punonjësve janë rritur me 380% që nga janari 2025, ndërsa numri i pajisjeve ku punonjësit klikuan lidhje të dëmshme u rrit me 110% në 2025 krahasuar me vitin para. Ndër mashtrimet që raporti pret për 2027 janë mesazhet e shkruara me AI që hiqen si dikush tjetër, SMS-të false për pako dhe taksa rrugore, kodet QR të rreme dhe aplikacionet false të punës. Këshilla jonë: në telefon, mos klikoni lidhje në mesazhe të papritura dhe mos skanoni kode QR nga burime që nuk i njihni.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/12/24/zimperium-report-mobile-phishing-employee-devices/', None),
 ('cloudflare-sulmet-ai-dhjetor-2026', '23 dhjetor 2026', 'Thirrjet për ndihmë pas sulmeve u rritën me 3 000% te Cloudflare',
  'Sipas Cloudflare, që nga 1 dhjetori thirrjet drejt ekipit të saj që ndihmon pas sulmeve u rritën me 3 000%, ndërsa hacker-at përdorin gjithnjë e më shumë mjete AI që provojnë vetë teknika të ndryshme ose lista të mëdha fjalëkalimesh derisa një të funksionojë. Objektiv i preferuar janë faqet e provës dhe të zhvillimit, që shpesh kanë më pak mbrojtje. Këshilla: mbani një listë të të gjitha faqeve dhe nëndomeneve tuaja dhe mbrojini edhe ato «të përkohshmet».', 'TechCrunch', 'https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/', None),
 ('mesazhet-zanore-telefononi-2026', '11 dhjetor 2026', 'Mesazhet zanore «na telefononi» u rritën me 168%',
  'Sipas raportit të Hoxhunt, bazuar në mesazhet e dyshimta që punonjësit e kompanive kliente i raportuan, në shtator 2026 mesazhet voicemail (<em>mesazhet zanore</em>) që ju kërkojnë të telefononi një numër u rritën me 168%, ndërsa email-et false që shtiren si lajme nga media të njohura u rritën me 92%. Këshilla: mos telefononi kurrë numrin që ju jepet në mesazh; gjeni vetë numrin zyrtar të kompanisë.', 'Help Net Security (Hoxhunt)', 'https://www.helpnetsecurity.com/2026/12/11/hoxhunt-recruitment-phishing-scams-report/', None),
 ('marrja-llogarive-bankat-2026', '21 dhjetor 2026', 'Account takeover (<em>marrja e llogarisë</em>) është tani mashtrimi më i shpeshtë që raportojnë bankat amerikane',
  'Në një sondazh të Harris Poll për kompaninë Alloy me 508 përgjegjës për mashtrimet në banka, kooperativa krediti (<em>banka të vogla që u përkasin vetë anëtarëve të tyre</em>) dhe fintech-e (<em>kompani që ofrojnë shërbime bankare vetëm përmes aplikacionit ose internetit</em>) në SHBA, gati gjysma e vendosin marrjen e llogarisë së një klienti të vërtetë mes tri llojeve më të shpeshta të mashtrimit. Më pas vjen mashtrimi ku vetë klienti bindet të dërgojë paratë. 58% thanë se përpjekjet për mashtrim u shtuan këtë vit, dhe më shumë se tre të katërtat e kanë të vështirë të ndjekin mashtrimet e krijuara me AI. Këshilla jonë: aktivizoni verifikimin me dy hapa te banka dhe mos ia jepni askujt kodin që ju vjen me SMS.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/12/21/customer-account-takeover-fraud/', None),
 ('investitoret-sulmet-2027', '17 dhjetor 2026', 'Për investitorët, rreziku nr. 1 për 2027 është një sulm kibernetik',
  'Në sondazhin vjetor të Deutsche Bank për tregjet, me mbi 400 të anketuar, 55% e shohin kërcënimin për sigurinë digjitale si rrezik për 2027, nga vetëm 7% një vit më parë. Sipas Jim Reid, rreziku më i madh për stabilitetin e tregjeve financiare konsiderohet një sulm i madh kibernetik, para rënies së vlerës së kompanive të teknologjisë, rritjes së papritur të normave të interesit dhe borxheve të shteteve. Këshilla jonë: siguria kibernetike nuk është më vetëm punë e informatikanëve, por pjesë e çdo plani biznesi.',
  'Insurance Journal (Bloomberg)', 'https://www.insurancejournal.com/news/international/2026/12/17/896242.htm', None),
 ('kpmg-gatishmeria-2027', 'dhjetor 2026', 'Sulmet po shtohen, por vetëm 14% e kompanive janë gati nëse sistemet bien për një kohë të gjatë',
  'Në sondazhin e KPMG të dhjetorit 2026 me 300 drejtues kompanish në SHBA, 65% thonë se sulmet kibernetike u shtuan gjatë vitit të fundit, por vetëm 14% e ndiejnë kompaninë plotësisht gati të vazhdojë punën nëse sistemet bien për një kohë të gjatë. 66% presin që malware (<em>programet e dëmshme</em>) dhe ransomware (<em>skedarët peng për pagesë</em>) të fuqizuar me AI të jenë sfidë e madhe në dy deri në tre vitet e ardhshme. Këshilla jonë për bizneset e vogla: shkruani që sot, në letër, si do të punoni një javë pa kompjuterë dhe provoni rikthimin nga backup-i (<em>kopjet rezervë</em>).',
  'KPMG', 'https://kpmg.com/us/en/articles/cyber-technology-risk-survey.html', None),
 ('dobesite-dyfishuar-2026', '17 dhjetor 2026', 'Dobësitë e publikuara u dyfishuan këtë vit, por pak prej tyre shkaktojnë dëme',
  'Sipas kompanisë Root Evidence, këtë vit janë publikuar rreth dy herë më shumë dobësi të regjistruara me numër CVE se në gjithë vitin 2025, por nga 409 080 dobësi të regjistruara, vetëm 625 shfaqen te dëmet që u kanë paguar kompanitë e sigurimit (<em>policat që i mbulojnë bizneset për humbjet nga sulmet kibernetike</em>). Mbi gjysma e tyre janë te VPN-të dhe firewall-et (<em>«muret» që filtrojnë trafikun e rrjetit</em>), te aplikacionet e biznesit dhe serverat web, dhe te programet për qasje nga larg (<em>për të punuar në kompjuterin e zyrës nga shtëpia</em>). Kur bizneset e instalonin brenda një jave përditësimin që prodhuesi nxirrte për të mbyllur dobësinë, ia dilnin para sulmit të parë pak më shumë se në gjysmën e rasteve, ndërsa rreth një në tri herë hacker-at kishin nisur sulmet që në ditën kur doli përditësimi. Këshilla jonë për bizneset: përditësoni sa më shpejt VPN-të, firewall-et dhe programet për qasje nga larg.',
  'Help Net Security', 'https://www.helpnetsecurity.com/2026/12/17/cve-exploited-vulnerabilities-2026/', None),
 ('mashtrimet-krishtlindje-2026', '17 dhjetor 2026', 'Gjashtë nga dhjetë mesazhe për Krishtlindjet janë mashtrim',
  'Sipas Bitdefender, mbi 61% e mesazheve spam (<em>mesazhe të padëshiruara</em>) me temë Krishtlindjesh, nga 1 deri më 14 dhjetor, ishin mashtrime ose phishing (<em>përpjekje për vjedhje të dhënash</em>): dhurata «falas», dyqane false me ulje 85%, pako që «do të kthehen» nëse nuk paguani një tarifë të vogël dhe bamirësi të rreme. Këshilla: kontrolloni ofertat vetëm në faqen zyrtare të dyqanit dhe mos paguani kurrë «tarifë» për të marrë një çmim.',
  'Bitdefender', 'https://www.bitdefender.com/en-us/blog/hotforsecurity/christmas-scam-report-2026', None),
 ('ai-mashtrimet-2027', '9 dhjetor 2026', 'AI po i bën mashtrimet më të lira dhe më personale',
  'Gen bllokon tani një sulm të lidhur me chatbot-et (<em>programet me të cilat bisedoni me shkrim, si ChatGPT</em>) AI çdo 30 sekonda. Këshilla e saj: përditësime automatike, passkeys dhe asnjë numër «ndihme» pa e verifikuar vetë.',
  'Gen Digital', 'https://newsroom.gendigital.com/2026-12-09-Gen-Reveals-Predictions-for-2027-as-AI-Rewrites-the-Rules-of-Cybercrime', ('Sanket Mishra', 'https://unsplash.com/photos/qAKPcrIcRG8')),
 ('agjentet-ai-2027', '1 dhjetor 2026', 'Hacker-at do të përdorin asistentët AI të vetë bizneseve',
  'WatchGuard parashikon për 2027 sulme përmes AI agents (<em>asistentë me inteligjencë artificiale që kryejnë vetë veprime, p.sh. dërgojnë email-e ose hapin dokumente</em>) të vetë kompanive, me udhëzime të fshehura në email-e e dokumente. Për bizneset e vogla: jepini çdo mjeti AI vetëm lejet që i duhen.',
  'WatchGuard (GlobeNewswire)', 'https://www.financialcontent.com/article/gnwcq-2026-12-1-watchguard-red-cell-researchers-identify-top-cybersecurity-predictions-for-2027', ('Mohamed Nohassi', 'https://unsplash.com/photos/-0xMiYQmk8g')),
 ('passkeys-perdorim', '30 tetor 2026', 'Passkeys (<em>çelësat pa fjalëkalim</em>) po zënë vendin e fjalëkalimeve',
  'Sipas FIDO Alliance, hyrjet me çelës kalimi kanë sukses 93% të herëve, kundrejt 78% me fjalëkalim, dhe i bëjnë mashtrimet phishing (<em>vjedhjen e të dhënave me faqe false</em>) më të vështira. Nëse llogaria juaj e ofron, aktivizojeni.',
  'Biometric Update / FIDO Alliance', 'https://www.biometricupdate.com/202610/passkeys-move-from-availability-to-everyday-use-fido-index-finds', ('Onur Binay', 'https://unsplash.com/photos/Uw_8vSroCSc')),
]
trupi = """<p>Këtu mbledhim çfarë po ndodh në botë te teknologjia dhe siguria: secili trend me lidhjen te burimi origjinal, i besuar, dhe një përmbledhje të shkurtër në shqip.</p>
<div class="trendet">
""" + '\n'.join(f"""<article class="trendi-karta" id="{i}">
    <a class="trendi-foto" href="{u}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="../assets/img/trendet/{i}.jpg" alt="" width="1200" height="630" loading="lazy"></a>
    <div><p class="trendi-meta">{d} · {html.escape(b)}</p><h2><a href="{u}" target="_blank" rel="noopener">{t}</a></h2><p>{p}</p><a class="trendi-burimi" href="{u}" target="_blank" rel="noopener">Lexoni burimin ↗</a>{(f'<small class="trendi-kredi">Foto: <a href="{k[1]}" target="_blank" rel="noopener">{html.escape(k[0])}</a> / Unsplash</small>') if k else ''}</div>
</article>""" for i, d, t, p, b, u, k in TRENDET) + '\n</div>'
faqe('trendet', 'Trendet: çfarë po ndodh në botë te siguria kibernetike', 'Trendet më të reja të teknologjisë dhe sigurisë kibernetike, me lidhje te burime të besuara dhe përmbledhje të shkurtër në shqip.',
     'Trendet', 'TRENDET', 'Çfarë Po Ndodh <span class="gradient-teksti">Në Botë</span>',
     'Trendet më të reja të teknologjisë dhe sigurisë, me lidhjen te burimi dhe një përmbledhje të shkurtër në shqip.',
     trupi)

# ---------------------------------------------------------------- kartat në kreu dhe sitemap
idx = (REPO / 'index.html').read_text(encoding='utf-8')
idx = re.sub(r'<a href="rubrikat/">Rubrikat</a>|<div class="menuja-grupi">.*?</div>\n                </div>', lambda m: grupi_rubrikave(''), idx, count=1, flags=re.S)
def live(tag, href, tekst, pershkrim=None):
    global idx
    blloku = re.search(r'<p class="udhezimi-tag">' + re.escape(tag) + r'</p>.*?</article>', idx, re.S)
    assert blloku, tag
    b = blloku.group(0)
    b2 = re.sub(r'<span class="se-shpejti">Në përgatitje</span>', f'<a class="lexo-me-shume" href="{href}">{tekst} <span aria-hidden="true">→</span></a>', b)
    if pershkrim:
        b2 = re.sub(r'(</h3>\s*<p>).*?(</p>)', lambda mm: mm.group(1) + pershkrim + mm.group(2), b2, flags=re.S)
    idx = idx.replace(b, b2)
live('VIRUSET', 'viruset/', 'Tani në faqe: njihni viruset', 'Llojet e viruseve, si funksionojnë dhe si përhapen, si i dalloni dhe si i hiqni. Me grafika të thjeshta; shpjegimi me zë vjen me videot.')
live('MJETE SIGURIE FALAS', 'kod-i-hapur/', 'Tani në faqe: 18 mjete')
live('KONFIGURIMI', 'konfigurimi/', 'Tani në faqe: udhëzimet')
live('YOUTUBE', 'kanali/', 'Tani në faqe: shikoni videot')
live('TRENDET', 'trendet/', 'Tani në faqe: shikoni trendet', 'Trendet më të reja të teknologjisë dhe sigurisë, me lidhje te burime të besuara dhe një përmbledhje të shkurtër në shqip.')
if 'kuriozitete/' not in idx:
    karta_kur = '''                    <article class="karta udhezimi shfaq">
                        <p class="udhezimi-tag">KURIOZITETE</p>
                        <h3>Histori Të Vërteta Nga Siguria</h3>
                        <p>Mola që u bë «bug», virusi «Të dua» dhe 23 milionë llogari me fjalëkalimin 123456. Me mësimin që vlen edhe sot.</p>
                        <a class="lexo-me-shume" href="kuriozitete/">Tani në faqe: lexoni kuriozitetet <span aria-hidden="true">→</span></a>
                    </article>
'''
    a = '                    <article class="karta udhezimi shfaq">\n                        <p class="udhezimi-tag">YOUTUBE</p>'
    assert idx.count(a) == 1
    idx = idx.replace(a, karta_kur + a)
if '<link rel="canonical"' not in idx:
    idx = idx.replace('    <meta name="color-scheme" content="dark">\n', f'    <meta name="color-scheme" content="dark">\n    <link rel="canonical" href="{BAZA}">\n', 1)
idx = idx.replace('<meta property="og:image" content="assets/img/og-cyberilly.jpg">', f'<meta property="og:image" content="{BAZA}assets/img/og-cyberilly.jpg">\n    <meta property="og:url" content="{BAZA}">')
(REPO / 'index.html').write_text(shpjego(idx), encoding='utf-8')

faqet = [''] + [f'{d}/' for d in ('lajme', 'kuriozitete', 'viruset', 'kod-i-hapur', 'konfigurimi', 'bizneset', 'kanali', 'trendet')] + sorted(f'lajme/{p.name}' for p in (REPO / 'lajme').glob('*.html') if p.name != 'index.html')
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{BAZA}{f}</loc><lastmod>{__import__('datetime').date.today().isoformat()}</lastmod></url>\n' for f in faqet) + '</urlset>\n'
(REPO / 'sitemap.xml').write_text(xml, encoding='utf-8')
(REPO / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BAZA}sitemap.xml\n', encoding='utf-8')
print('gati', len(faqet), 'faqe në sitemap')
