/* =========================================================
   KUIZI: mesazhe që krijohen automatikisht
   Çdo mesazh ndërtohet nga një model me pjesë që ndryshojnë
   (dërguesi, shuma, arsyeja, afati, adresa), që kuizi të sjellë
   gjithmonë diçka të re. Të gjithë emrat, numrat dhe adresat janë
   të sajuara për mësim; nuk i përkasin kompanive të vërteta.
   ========================================================= */
(function () {
    "use strict";
    const z = (a) => a[Math.floor(Math.random() * a.length)];
    const nr = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
    const euro = (a, b, presje) => (presje ? `${nr(a, b)},${z(["49", "90", "99", "50", "20"])}` : String(nr(a, b) * 10)) + " €";
    const leke = (a, b) => (nr(a, b) * 100).toLocaleString("sq-AL").replace(/ |,/g, " ") + " lekë";
    const shuma = (a, b) => (Math.random() < 0.6 ? euro(a, b, true) : leke(a * 10, b * 10));
    const numerHuaj = () => `+44 7700 900 ${nr(100, 999)}`;
    const domen = (fjale) => `${z(fjale)}-${z(["al", "online", "sherbim", "verifiko", "info", "24", "kthim", "pagesa"])}.${z(["info", "top", "xyz", "net", "com", "site", "live"])}`;
    const lidhja = (fjale, shtegu) => `<span class="lidhja">${domen(fjale)}/${z(shtegu)}</span>`;
    const afat = () => z(["brenda 24 orëve", "sot deri në ora 23:59", "brenda 12 orëve", "brenda 2 orëve", "para mesnatës"]);
    const ora = () => `${nr(8, 18)}:${z(["00", "15", "30", "45"])}`;
    const kod = () => `${nr(100, 999)} ${nr(100, 999)}`;
    const emer = () => z(["Ana", "Arben", "Elira", "Dritan", "Sara", "Blerim", "Klea", "Erion", "Jonida", "Gentian", "Mira", "Fatos", "Ilda", "Besnik", "Rina"]);

    // Shenja që përsëriten, që shpjegimet të mbeten të qarta edhe kur mesazhi ndryshon
    const S = {
        adresa: "Adresa e lidhjes nuk është adresa zyrtare e kompanisë: shikojeni me kujdes para se të klikoni.",
        urgjenca: "Urgjenca dhe afati i shkurtër janë aty për t'ju nxituar, që të mos mendoni.",
        karta: "Shuma e vogël është kurthi: ata synojnë të dhënat e kartës dhe kodin e bankës, jo shumën.",
        zyrtare: "Kontrollojeni vetë në aplikacionin ose faqen zyrtare, duke e shkruar adresën ju, jo nga lidhja.",
        kodi: "Askush i vërtetë nuk jua kërkon kodin e verifikimit. Kush e merr, merr llogarinë ose paratë tuaja.",
        telefono: "Telefonojeni personin në numrin që e keni nga më parë, para se të bëni çdo gjë.",
        sekret: "«Mos i trego askujt» është shenjë e qartë alarmi.",
        para: "Kërkesë për para të dërgohen shpejt, në një mënyrë që nuk kthehet dot.",
        garanci: "Askush nuk garanton fitim të lehtë. Kur duket shumë mirë për të qenë e vërtetë, nuk është e vërtetë.",
        pagese: "Për të marrë një çmim, një rimbursim apo një punë, nuk paguani kurrë diçka paraprakisht.",
        fjalekalim: "Asnjë shërbim serioz nuk jua kërkon fjalëkalimin me mesazh ose me email."
    };

    const MASHTRIME = [
        () => ({
            kanali: "SMS", dergues: z(["POSTA-INFO", "KORRIERI", "DERGESA", "PAKO-AL", "Express-Info"]),
            teksti: `Pakoja juaj ${z(["nuk u dorëzua", "është mbajtur në depo", "u kthye mbrapsht"])} për shkak të ${z(["adresës së paplotë", "një tarife doganore të papaguar", "kodit postar të gabuar", "mungesës suaj në shtëpi"])}. Paguani ${shuma(1, 3)} për ridërgim ${afat()}: ${lidhja(["posta", "dergesa", "pako", "korrier"], ["pagesa", "ridergim", "paguaj", "adresa"])}`,
            pergjigja: "mashtrim", shenjat: [S.adresa, S.urgjenca, S.karta]
        }),
        () => ({
            kanali: "SMS", dergues: z(["BANKA", "Banka-Info", "SIGURIA-BANKA", "KARTA"]),
            teksti: `Karta juaj u përdor për një pagesë prej ${shuma(150, 900)} ${z(["në një dyqan online", "jashtë vendit", "në një faqe lojërash", "në një bastore online"])}. Nëse nuk e keni bërë ju, anulojeni ${z(["menjëherë", "brenda 30 minutave", "tani"])}: ${lidhja(["banka", "karta", "anulim", "siguria"], ["anulo", "blloko", "verifiko"])}`,
            pergjigja: "mashtrim", shenjat: ["Frika nga një pagesë e madhe është bërë për t'ju shtyrë të klikoni pa menduar.", S.adresa, "Telefononi bankën në numrin pas kartës suaj, ose shikoni në aplikacionin zyrtar."]
        }),
        () => {
            const lidh = z(["Mami", "Babi", "Gjyshe", "Teze", "Xhaxhi", "Motër"]);
            return {
                kanali: "WHATSAPP", dergues: numerHuaj(),
                teksti: `${lidh}, ky është numri im i ri, ${z(["telefoni më ra në ujë", "m'u prish telefoni", "humba telefonin në autobus", "m'u vodh telefoni"])} 😩 Më duhen ${euro(15, 60)} urgjent për ${z(["një faturë", "qiranë", "një gjobë", "biletën", "riparimin e makinës"])}, t'i kthej ${z(["nesër", "të hënën", "sa të marr rrogën"])}. ${z(["Mos i thuaj askujt të lutem!", "Mos i trego të tjerëve, të lutem.", "Ma bëj sot se jam në hall."])}`,
                pergjigja: "mashtrim", shenjat: ["Një numër i panjohur që thotë se është dikush nga familja.", S.sekret, S.telefono]
            };
        },
        () => ({
            kanali: "WHATSAPP", dergues: `${emer()} (kontakt)`,
            teksti: `${z(["Hej", "Ç'kemi", "Përshëndetje"])}, më fal, të erdhi gabimisht një kod ${z(["6-shifror", "me 6 shifra"])} me SMS. ${z(["E prisja unë", "Ishte për llogarinë time", "Ma dërgon pak se më duhet urgjent"])}, ma dërgon? 🙏`,
            pergjigja: "mashtrim", shenjat: ["Kodi që ju vjen me SMS është për llogarinë TUAJ. Kush e merr, ju merr WhatsApp-in.", "Llogaria e kontaktit tuaj ka shumë mundësi të jetë hakuar.", S.telefono]
        }),
        () => ({
            kanali: "EMAIL", dergues: `${z(["Siguria", "Mbështetja", "Llogaria", "Njoftim"])} <no-reply@${domen(["llogaria", "email", "kutia", "posta"])}>`,
            teksti: `${z(["Kemi vënë re një hyrje të dyshimtë", "Kutia juaj postare është plot", "Fjalëkalimi juaj skadon sot", "Llogaria juaj nuk është verifikuar"])}. Llogaria do të ${z(["mbyllet", "bllokohet", "fshihet"])} ${afat()} nëse nuk e konfirmoni fjalëkalimin këtu: ${lidhja(["llogaria", "verifikim", "email", "kutia"], ["konfirmo", "hyr", "verifiko"])}`,
            pergjigja: "mashtrim", shenjat: [S.fjalekalim, S.urgjenca, S.zyrtare]
        }),
        () => ({
            kanali: z(["SMS", "EMAIL"]), dergues: z(["Supermarketi", "Shpërblime", "Klubi i Klientëve", "Lotaria Online"]),
            teksti: `Urime! ${z(["Jeni fitues", "Numri juaj u përzgjodh", "Jeni klienti ynë i 1 000 000-të"])} i ${z(["një telefoni të ri", "një kuponi prej 500 €", "një televizori", "një udhëtimi për dy persona"])}. Paguani vetëm ${shuma(1, 4)} për transportin: ${lidhja(["fitues", "shperblim", "dhurata", "kupon"], ["merr", "konfirmo", "paguaj"])}`,
            pergjigja: "mashtrim", shenjat: ["Nuk keni marrë pjesë në asnjë lojë, por paskeni fituar.", S.pagese, S.karta]
        }),
        () => ({
            kanali: z(["TELEGRAM", "WHATSAPP"]), dergues: z(["Punësim Online", "HR Rekrutim", "Agjencia e Punës", "Puna nga Shtëpia"]),
            teksti: `Ju kemi zgjedhur për punë nga shtëpia: ${euro(5, 15)} në ditë ${z(["vetëm duke pëlqyer video", "duke lënë vlerësime për hotele", "duke shkruar komente", "me 1 orë në ditë"])}. Për të filluar, paguani ${euro(2, 6)} ${z(["regjistrim", "trajnim", "garanci"])} te administratori.`,
            pergjigja: "mashtrim", shenjat: ["Askush nuk paguan kaq shumë për punë kaq të lehtë.", S.pagese, "Në fillim mund t'ju japin pak para, për t'ju bindur të paguani shuma më të mëdha."]
        }),
        () => ({
            kanali: z(["WHATSAPP", "TELEGRAM", "INSTAGRAM"]), dergues: z(["Investime 🚀 (grup)", "Kripto Fitim VIP", "Ekspertja e Tregut", "Sinjale Forex"]),
            teksti: `${z(["Ditën e parë fitova", "Këtë javë anëtarët fituan", "Klientja jonë fitoi"])} ${euro(80, 500)} me platformën tonë ${z(["kripto", "të ari", "të aksioneve"])}! Filloni me vetëm ${euro(10, 30)}. Fitimi është ${z(["i garantuar", "100% i sigurt", "pa rrezik"])}.`,
            pergjigja: "mashtrim", shenjat: [S.garanci, "«Fitimtarët» në këto grupe janë shpesh llogari false.", "Paratë e dërguara në platforma të tilla zakonisht nuk kthehen më."]
        }),
        () => ({
            kanali: "SMS", dergues: z(["AUTOSTRADA", "GJOBA-INFO", "POLICIA-RRUGORE", "PARKIMI"]),
            teksti: `Keni ${z(["një tarifë rruge të papaguar", "një gjobë parkimi të papaguar", "një kundërvajtje rrugore"])} prej ${shuma(3, 9)}. Shmangni ${z(["gjobën", "dyfishimin e shumës", "pezullimin e lejes"])} duke paguar ${afat()}: ${lidhja(["tarifa", "gjoba", "rruga", "parkim"], ["paguaj", "pagesa", "kontrollo"])}`,
            pergjigja: "mashtrim", shenjat: ["Faqet false të tarifave të rrugës dhe të gjobave janë ndër mashtrimet më të përhapura.", S.karta, "Gjobat i kontrolloni vetë në faqen zyrtare të institucionit."]
        }),
        () => ({
            kanali: "THIRRJE", dergues: z(["«Mbështetja Teknike»", "«Departamenti i Sigurisë»", "«Mbështetja e Windows»", "«Ofruesi i internetit»"]),
            teksti: `«${z(["Kompjuteri juaj po dërgon viruse", "Ruteri juaj është hakuar", "Llogaria juaj po përdoret nga hakerë", "Licenca juaj e Windows ka skaduar"])}. Instaloni ${z(["këtë program", "aplikacionin që po ju dërgojmë", "programin për ndihmë nga larg"])} dhe pastaj na jepni kodin që ju shfaqet.»`,
            pergjigja: "mashtrim", shenjat: ["Kompanitë e mëdha nuk ju telefonojnë vetë për viruse ose licenca.", "Programi «për ndihmë nga larg» u jep mashtruesve kontroll të plotë mbi pajisjen.", "Mbyllni telefonin. Nëse keni dyshime, pyesni dikë që e njihni."]
        }),
        () => ({
            kanali: "THIRRJE", dergues: "Banka (numri duket i saktë)",
            teksti: `«Jemi nga ${z(["departamenti i mashtrimeve", "siguria e kartave", "zyra qendrore"])} e bankës. Dikush po përpiqet të tërheqë ${shuma(200, 900)} nga llogaria juaj. Për ta ndaluar, na lexoni kodin që sapo ju erdhi me SMS.»`,
            pergjigja: "mashtrim", shenjat: ["Numri në ekran mund të falsifikohet; nuk është provë.", S.kodi, "Mbylleni dhe telefononi vetë bankën në numrin pas kartës."]
        }),
        () => ({
            kanali: z(["MESSENGER", "EMAIL", "INSTAGRAM"]), dergues: z(["Meta Support ✓", "Qendra e Ndihmës ✓", "Ekipi i Sigurisë ✓"]),
            teksti: `${z(["Faqja juaj", "Llogaria juaj", "Profili juaj i biznesit"])} ka shkelur ${z(["rregullat e të drejtave të autorit", "rregullat e komunitetit", "politikën e reklamave"])} dhe do të fshihet ${afat()}. Nëse mendoni se është gabim, apeloni këtu: ${lidhja(["apelim", "ndihma", "verifikim", "llogaria"], ["apelo", "forma", "verifiko"])}`,
            pergjigja: "mashtrim", shenjat: ["Rrjetet sociale nuk ju shkruajnë në mesazhe private për të mbyllur faqen. Shenjën ✓ mund ta vërë kushdo.", "Faqja e «apelimit» është false dhe kërkon fjalëkalimin dhe kodin e verifikimit.", S.zyrtare]
        }),
        () => ({
            kanali: "EMAIL", dergues: `${z(["Drejtori", "Pronari", "Administratorja"])} <${z(["drejtori", "pronari", "zyra.drejtori"])}.${z(["kompania", "biznesi", "firma"])}@gmail.com>`,
            teksti: `Jam në ${z(["mbledhje", "aeroport", "takim me klientë"])} dhe s'mund të flas. ${z([`Më bli urgjent ${nr(3, 8)} karta dhuratë nga 100 € dhe më dërgo kodet me foto.`, `Bëj sot një transfertë prej ${euro(150, 900)} te furnitori i ri, IBAN-in ta dërgoj tani.`])} T'i shpjegoj nesër.`,
            pergjigja: "mashtrim", shenjat: ["Adresa është Gmail personal, jo adresa e kompanisë.", S.para, "Pyeteni personin me telefon, edhe nëse «nuk mund të flasë»."]
        }),
        () => ({
            kanali: "EMAIL", dergues: `Kontabiliteti <finance@${domen(["furnitori", "shpërndarja", "partneri", "importi"])}>`,
            teksti: `Përshëndetje, ju njoftojmë se kemi ndryshuar bankë. Fatura nr. ${nr(1000, 9999)} prej ${euro(80, 600)} duhet paguar ${afat()} në IBAN-in e ri në attachment (<em>bashkëngjitje</em>).`,
            pergjigja: "mashtrim", shenjat: ["Ndryshimi i IBAN-it me email është mashtrimi që u kushton më shumë bizneseve.", "Verifikojeni me telefon, në numrin që e keni nga më parë, jo në atë të email-it.", S.urgjenca]
        }),
        () => ({
            kanali: z(["WHATSAPP", "SMS"]), dergues: `Blerësi (${numerHuaj()})`,
            teksti: `${z(["Përshëndetje, e dua", "Jam i interesuar për", "E blej menjëherë"])} ${z(["biçikletën", "telefonin", "divanin", "kamerën", "lojën"])} që po shisni. Ju pagova tashmë; për të marrë paratë, futni të dhënat e kartës këtu: ${lidhja(["pagesa", "marketplace", "transferta", "porosia"], ["merr", "konfirmo", "karta"])}`,
            pergjigja: "mashtrim", shenjat: ["Për të marrë para nuk ju duhet kurrë të futni të dhënat e kartës në një lidhje.", S.adresa, "Pranoni pagesat vetëm brenda platformës zyrtare ose në dorë."]
        }),
        () => ({
            kanali: "EMAIL", dergues: `Tatimet <rimbursim@${domen(["tatime", "rimbursim", "financa", "fiskal"])}>`,
            teksti: `Keni të drejtë për një rimbursim tatimi prej ${leke(80, 400)}. Plotësoni të dhënat e kartës ${afat()} që ta merrni: ${lidhja(["tatime", "rimbursim", "fiskal"], ["formular", "merr", "karta"])}`,
            pergjigja: "mashtrim", shenjat: ["Institucionet nuk ju kërkojnë të dhënat e kartës me email për t'ju kthyer para.", S.adresa, S.zyrtare]
        }),
        () => ({
            kanali: "NJOFTIM", dergues: "Dritare në shfletues",
            teksti: `⚠ ${z(["Telefoni juaj ka", "U gjetën", "Pajisja juaj është infektuar me"])} ${nr(2, 9)} viruse! ${z(["Bateria do të dëmtohet", "Fotot tuaja do të fshihen", "Të dhënat e bankës janë në rrezik"])} brenda ${nr(1, 5)} minutave. Shkarkoni «${z(["Pastruesin", "Antivirus Pro", "Optimizuesin"])}» tani.`,
            pergjigja: "mashtrim", shenjat: ["Një faqe interneti nuk mund ta dijë nëse telefoni juaj ka viruse.", "Numëruesi i kohës është aty për t'ju trembur.", "Mbylleni faqen dhe mos shkarkoni asgjë."]
        }),
        () => ({
            kanali: z(["EMAIL", "WHATSAPP"]), dergues: z(["Pronari i apartamentit", "Rezervimet", "Host-i juaj"]),
            teksti: `Rezervimi juaj për ${nr(2, 7)} netë do të anulohet nëse nuk e konfirmoni. Paguani ${euro(15, 50)} direkt me transfertë te ky IBAN, jashtë platformës, që të keni ${z(["zbritje", "çmim më të mirë", "konfirmim më të shpejtë"])}.`,
            pergjigja: "mashtrim", shenjat: ["Pagesat jashtë platformës së rezervimit nuk mbrohen nga askush.", S.urgjenca, "Kontrolloni rezervimin vetëm në aplikacionin ku e bëtë."]
        })
    ];

    const TE_SIGURTA = [
        () => ({
            kanali: "SMS", dergues: z(["Verify", "INFO", "Kodi"]),
            teksti: `Kodi juaj i verifikimit është ${kod()}. Mos ia jepni askujt këtë kod, as atyre që thonë se janë nga ne.`,
            pergjigja: "sigurt", kushti: "Supozojmë se sapo provuat të hyni vetë në llogarinë tuaj.",
            shenjat: ["Nëse e kërkuat vetë kodin, ky mesazh është normal.", "Nuk ka lidhje dhe ju paralajmëron të mos e ndani kodin.", "Por nëse NUK e kërkuat ju, dikush e ka fjalëkalimin tuaj: ndryshojeni menjëherë."]
        }),
        () => ({
            kanali: "EMAIL", dergues: `${z(["Dyqani", "Libraria", "Shtëpia e Lodrave", "Elektronika"])} <info@${z(["dyqani-yt", "libraria-ime", "lodrat-tona", "elektronika-jote"])}.al>`,
            teksti: `Faleminderit për porosinë #${nr(10000, 99999)}! Do t'ju njoftojmë kur të niset. Të gjitha detajet i gjeni në llogarinë tuaj në faqen tonë.`,
            pergjigja: "sigurt", kushti: "Supozojmë se sapo bëtë vetë një porosi në këtë dyqan.",
            shenjat: ["Prisnit një mesazh të tillë, sepse sapo bëtë porosinë.", "Nuk ju kërkon pagesë, të dhëna karte apo klikime urgjente.", "Për çdo pyetje, hyni vetë në llogari, jo nga lidhje në email."]
        }),
        () => ({
            kanali: "SMS", dergues: z(["OPERATORI", "Fatura", "INFO-FATURA"]),
            teksti: `Fatura juaj e ${z(["dhjetorit", "nëntorit", "këtij muaji"])} është ${leke(8, 30)}. Mund ta paguani në aplikacionin tonë ose në çdo pikë shitjeje.`,
            pergjigja: "sigurt", kushti: "Supozojmë se jeni klient i këtij operatori dhe shuma përputhet me faturat tuaja të zakonshme.",
            shenjat: ["Nuk ka lidhje dhe nuk ju kërkon të dhëna.", "Ju tregon mënyrat zyrtare të pagesës.", "Shuma dhe dërguesi janë ata që prisnit."]
        }),
        () => ({
            kanali: "SMS", dergues: z(["KLINIKA", "Dentisti", "Qendra Shëndetësore", "Sallon"]),
            teksti: `Ju kujtojmë takimin tuaj ${z(["nesër", "të hënën", "pasnesër"])} në orën ${ora()}. Nëse nuk mund të vini, ju lutemi na telefononi.`,
            pergjigja: "sigurt", kushti: "Supozojmë se e keni lënë vërtet këtë takim.",
            shenjat: ["Përputhet me diçka që e keni rregulluar vetë.", "Nuk ka lidhje, pagesë apo kërkesë për të dhëna.", "Nëse duhet të telefononi, përdorni numrin që e keni nga më parë."]
        }),
        () => ({
            kanali: "SMS", dergues: z(["KORRIERI", "Dërgesa"]),
            teksti: `Pakoja juaj do të dorëzohet ${z(["nesër", "sot"])} midis orës ${nr(9, 12)}:00 dhe ${nr(13, 18)}:00. Nuk keni nevojë të bëni asgjë.`,
            pergjigja: "sigurt", kushti: "Supozojmë se keni porositur vërtet diçka dhe po e prisni.",
            shenjat: ["Nuk ka lidhje, pagesë apo kërkesë për të dhëna.", "Thjesht ju njofton, pa urgjencë dhe pa kërcënime.", "Nëse dyshoni, ndiqeni pakon në aplikacionin e dyqanit ku e porositët."]
        }),
        () => ({
            kanali: "SMS", dergues: z(["BANKA", "Karta"]),
            teksti: `Pagesa prej ${shuma(5, 60)} me kartën që mbaron me ${nr(1000, 9999)} u krye me sukses te ${z(["një supermarket", "një farmaci", "një karburant", "një restorant"])}.`,
            pergjigja: "sigurt", kushti: "Supozojmë se sapo paguat vetë këtë shumë me kartë.",
            shenjat: ["Përputhet me një pagesë që sapo bëtë.", "Nuk ka lidhje dhe nuk ju kërkon asgjë.", "Nëse NUK e bëtë ju këtë pagesë, telefononi bankën në numrin pas kartës."]
        }),
        () => ({
            kanali: "EMAIL", dergues: `Drejtoria <drejtoria@${z(["shkolla-jote", "shkolla-e-femijes", "gjimnazi-yne"])}.edu.al>`,
            teksti: `Përshëndetje, ${z(["takimi me prindërit", "shfaqja e fundvitit", "ekskursioni"])} i së ${z(["enjtes", "premtes", "mërkurës"])} zhvendoset në orën ${ora()}. Faleminderit për mirëkuptimin.`,
            pergjigja: "sigurt",
            shenjat: ["Dërguesi është një adresë që e njihni dhe nga e cila keni marrë mesazhe edhe më parë.", "Nuk kërkon para, fjalëkalime, shkarkime ose klikime.", "Informacion i zakonshëm, pa urgjencë të sajuar."]
        }),
        () => ({
            kanali: "WHATSAPP", dergues: `${z(["Mami", "Babi", "Motra", "Vëllai"])} (numri i ruajtur)`,
            teksti: `${z(["Do vish për darkë", "Do kalosh nga shtëpia", "Do vish të dielën"])} ${z(["sonte", "nesër", "këtë fundjavë"])}? ${z(["Kam gatuar byrek", "Do vijnë edhe gjyshërit", "Na merr pak bukë kur të vish"])} 🙂`,
            pergjigja: "sigurt", kushti: "Supozojmë se mesazhi vjen nga numri i ruajtur prej kohësh në telefonin tuaj.",
            shenjat: ["Vjen nga numri që e njihni prej kohësh.", "Nuk kërkon para, kode apo klikime.", "Bisedë e zakonshme, pa urgjencë dhe pa sekrete."]
        }),
        () => ({
            kanali: "EMAIL", dergues: `${emer()} <${emer().toLowerCase()}@kompania-jote.al>`,
            teksti: `Dokumenti për ${z(["mbledhjen e nesërme", "raportin e muajit", "prezantimin"])} është në dosjen e përbashkët të ekipit, siç folëm sot ${z(["në mëngjes", "në drekë", "në telefon"])}.`,
            pergjigja: "sigurt", kushti: "Supozojmë se e folët vërtet këtë dhe adresa është ajo e kolegut tuaj.",
            shenjat: ["Vjen nga adresa e njohur e kolegut dhe i referohet një bisede të vërtetë.", "Nuk ka attachment (bashkëngjitje) të çuditshëm, lidhje të panjohura apo urgjencë.", "Dokumentin e hapni vetë nga dosja që e njihni."]
        })
    ];

    window.KuiziMesazhet = {
        mashtrim: () => z(MASHTRIME)(),
        sigurt: () => z(TE_SIGURTA)()
    };
})();
