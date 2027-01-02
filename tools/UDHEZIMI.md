# Përditësimi automatik i Cyberilly (2 herë në ditë)

Ky udhëzim është për detyrën e planifikuar që shton një lajm, një kuriozitet dhe (një herë në ditë) një trend në faqe, në mëngjes dhe në mbrëmje. Faqja del direkt, pa miratim nga pronari, ndaj saktësia është rregulli i parë.

## Tema

Vetëm teknologji dhe siguri kibernetike, me fokus te përdoruesi i thjeshtë, familjet dhe bizneset e vogla: mashtrime, rrjedhje të dhënash, dobësi në aplikacione që përdoren shumë (WhatsApp, Android, iPhone, Chrome, Windows, banka), këshilla nga institucionet. Pa politikë, pa thashetheme, pa lajme pa burim.

## Burimet e pranuara

BleepingComputer, The Hacker News, Security Affairs, The Record, Krebs on Security, SecurityWeek, Help Net Security, Dark Reading, Wired, Ars Technica, TechCrunch, BBC Technology, Reuters Technology, si dhe burimet zyrtare: CISA, NCSC (UK), ENISA, Europol, AKCESK (Shqipëri), blogjet zyrtare të Google, Microsoft, Apple, Meta, WhatsApp. Një lajm hyn vetëm nëse e konfirmon një burim i tillë. Mos shpik asnjë fakt, numër, datë apo citim: çdo gjë që shkruan duhet ta kesh lexuar te burimi.

## Hapat

1. `git pull` në `main`. Lexo `tools/lajme_gen.py` (lista `LAJMET`) dhe `tools/faqet_gen.py` (lista `KUR`) që të mos përsëritësh diçka që është publikuar tashmë.
2. **Lajmi:** gjej lajmin më të rëndësishëm të 24–48 orëve të fundit për përdoruesin e thjeshtë. Lexoje te burimi. Shtoje si `dict(...)` në **fillim** të `LAJMET`, me të njëjtat fusha si lajmet e tjera (`slug`, `foto`, `kredi`, `shkurt`, `etiketa`, `shtegu`, `data_iso`, `data_burimit`, `titulli`, `titulli_kartes`, `pershkrimi`, `hyrja`, `burimi`, `trupi`, `veprimi`) plus `publikuar='16 dhjetor 2026'` (data e sotme, me muajin në shqip).
3. **Foto:** një foto falas nga Unsplash që përshtatet me temën, kurrë foto e burimit të lajmit. Shkarkoje me `curl -L "https://unsplash.com/photos/<ID>/download?force=true"`; nëse ajo kthen faqe kontrolli (401), merr nga faqja e fotos adresën `https://images.unsplash.com/photo-…` dhe shkarkoje me `?fm=jpg&q=85&w=2400`. Përdor vetëm foto falas (jo Unsplash+). Pastaj preje në 1200×630 JPEG me Pillow, ruaje te `assets/img/lajme/`. Te `kredi` vendos emrin e fotografit, lidhjen e profilit dhe lidhjen e fotos.
4. **Kurioziteti:** një fakt i vërtetë, interesant dhe i verifikueshëm nga historia ose aktualiteti i sigurisë kibernetike, me burim serioz. Shtoje te `KUR` si `('viti', 'titulli', 'teksti', 'emri i burimit', 'url')`, duke ruajtur rendin sipas vitit. Çdo kuriozitet ka foto, e ndritshme dhe jo e errët. Kërko së pari në internet një foto të vërtetë që i përshtatet (Wikimedia Commons me licencë të lirë ose domen publik, ose Unsplash falas; jo «fair use», jo Unsplash+): një foto falas nga Unsplash ose Wikimedia (si te hapi 3, e prerë 1200×630 te `assets/img/kuriozitete/`, dhe te `KUR` shto si fusha të 6-ta dhe të 7-ta emrin e skedarit dhe `('Fotografi', 'lidhja e fotos')`), dhe vetëm nëse nuk gjen asgjë të përshtatshme, një ilustrim i ri në stilin e Cyberilly: shto një skenë te `SKENAT` në `tools/kur_foto.js` me çelësin e vitit dhe ekzekuto `node tools/kur_foto.js <viti>` (del `kur-<viti>.jpg`). Shiko foton para se ta publikosh.
5. **Trendi (vetëm në ekzekutimin e mëngjesit):** një prirje e re e teknologjisë ose sigurisë nga javët e fundit (raporte, parashikime, statistika nga institucione ose kompani serioze), me burim të besuar si më sipër. Shtoje në **fillim** të `TRENDET` te `tools/faqet_gen.py` si `('id', 'data e burimit', 'titulli', 'përshkrim i shkurtër 2 fjali', 'emri i burimit', 'url', ('Fotografi', 'lidhja e fotos'))`. Foto: një foto falas nga Unsplash si te lajmet (hapi 3), e prerë 1200×630 te `assets/img/trendet/<id>.jpg`. Vetëm nëse nuk gjen foto të përshtatshme, krijoje me `node tools/trend_foto.js <id> "<shifra>" "<titulli i shkurtër>" "<burimi · data>"` dhe vendos kredinë `None`. Pa video dhe pa kredite vidIQ.
6. Ndërto faqet, në këtë radhë: `python3 tools/lajme_gen.py && python3 tools/faqet_gen.py`.
7. Kontrollo: `git diff --stat`; hap faqen e re me Playwright dhe sigurohu që titulli, foto dhe burimi duken; kërko gabime drejtshkrimi.
8. Commit në `main` me mesazh në shqip (p.sh. «Lajm: … · Kuriozitet: … · Trend: …») dhe `git push origin main`. Pas 1–2 minutash kontrollo që faqja e re hapet në https://nikucyber26.github.io/Cyberilly/.

## Si shkruhet

- Zëri i kompanisë («ne», «Cyberilly») dhe lexuesi në «ju». Shqip i ngrohtë, i thjeshtë, për të gjitha moshat, pa fjalë të huaja të panevojshme. Kontrollo drejtshkrimin me kujdes.
- Termi origjinal (zakonisht në anglisht) mbetet siç është dhe shpjegimi ose përshtatja shqip vjen pas tij, në kllapa dhe në kursiv (`<em>…</em>`): p.sh. «attachment (<em>bashkëngjitje</em>)», «ransomware (<em>skedarët peng për pagesë</em>)», «një program ransomware (<em>program i skedarëve peng për pagesë</em>)», «version cracked (<em>version pirat</em>)», «passkeys (<em>çelësat pa fjalëkalim</em>)». Kur termi lakohet, përdorni vizën: «attachment-in (<em>bashkëngjitjen</em>)». Brenda atributeve HTML (title, alt, meta) mos vendosni `<em>`.
- **Fjalori (`tools/fjalori.py`).** Çdo shkurtim (SMS, PIN, Wi-Fi, PDF, QR, IP, AI, VPN, CISA…), kompani, institucion, person ose term i huaj shpjegohet në shqip sa më të thjeshtë, të kuptueshëm nga çdo nivel, **çdo herë që del**, në çdo faqe, sepse lexuesi mund të hapë vetëm atë faqe. Shkurtimet kanë edhe emrin e plotë (p.sh. KPMG = Klynveld Peat Marwick Goerdeler). Kompanitë dhe institucionet kanë lidhjen e faqes zyrtare. Personat kanë shpjegimin se kush janë. Fjalori i shton këto automatikisht kur ndërtohen faqet. **Para se të përdorni një emër ose term të ri, shtojeni te fjalori** (shpjegim i shkurtër, i saktë dhe i verifikuar te burimi).
- Përjashtim: markat shumë të njohura (Google, Apple, WhatsApp, Facebook, Instagram, Microsoft, Android, Windows, Chrome, Safari, Telegram) nuk shpjegohen.
- Një term, një përkthim i vetëm në gjithë faqen: passkeys = çelësat pa fjalëkalim; worm = krimb kompjuterik; email-et (me vizë). Përkthimin e përbashkët e mban fjalori.
- Pa referenca të paqarta: thoni gjithmonë cili përditësim, të cilës kompani, cilat pajisje, punonjësit e kujt. P.sh. jo «përditësimi brenda një jave», por «kur bizneset e instalonin brenda një jave përditësimin që prodhuesi nxirrte për të mbyllur dobësinë».
- Rendi natyral i fjalëve në shqip, pa kalke nga anglishtja: «më pas vjen», «rreth një në tri herë», «bazuar në», «dy deri në tre», «normat e interesit», «7 vjet e 4 muaj» (jo «88 muaj»). Kujdes gjininë: «kompanitë kliente».
- Emërtimi i saktë i fushës: «siguria kibernetike» kur flitet për mbrojtjen; «sigurimet» vetëm për policat e sigurimit, dhe atëherë shpjegoni («kompanitë e sigurimit, policat që mbulojnë humbjet nga sulmet»).
- Ata që sulmojnë quhen gjithmonë «hacker-at», jo «sulmuesit» ose «mashtruesit». Herën e parë në tekst: «hacker-at (<em>mashtruesit online</em>)».
- Paralajmërimet për rrezik shkruhen gjithmonë njësoj: `<strong class="bk-kujdes">⚠️ BËNI KUJDES:</strong>` dhe pastaj teksti me shkronjë të vogël (në faqet_gen.py përdorni konstanten K; te këshillat e mjeteve, një «!» në fillim). Jo «Kujdes:», «Një këshillë, seriozisht» etj.
- Asnjë fjalë që tingëllon si shaka ose sikur nuk flasim seriozisht a me të vërtetë («seriozisht», «vërtet», «pa shaka» etj.). Për theks përdorni «BËNI KUJDES».
- Titujt e menysë dhe të rubrikave (menuja, nënmenuja, kartat e rubrikave në kreu, h1 e faqeve të rubrikave) shkruhen me çdo fjalë me shkronjë të madhe, p.sh. «Mjete Sigurie Falas Dhe Të Besueshme». Titujt e lajmeve dhe teksti i zakonshëm mbeten si fjali.
- Struktura: hyrja, «Në pak fjalë» (3 pika), çfarë ndodhi, kë prek, «Çfarë të bëni» (3–5 hapa konkretë), burimi.
- Pa frikë të tepruar dhe pa pretendime që burimi nuk i bën. Nëse diçka nuk dihet, thuaje.
- Mos përmend kurrë që teksti është shkruar automatikisht dhe mos vendos të dhëna personale të askujt.

## Nëse nuk ka lajm të mirë

Më mirë asnjë lajm sesa një lajm i dobët ose i pakonfirmuar. Në atë rast shto vetëm kuriozitetin.

## Rrjetet sociale (kërkesë e pronarit, 29 dhjetor 2026)

Çdo lajm, trend dhe kuriozitet që publikohet në faqe postohet gjithmonë edhe në Instagram (@cyberilly.al) dhe, kur lejon kufiri, në YouTube (@Cyberilly) si Short. Mjetet janë te `tools/rrjete/`:

1. `python3 tools/rrjete/nga_faqja.py <dosja> lajm:<slug> kur:<viti> trend:<id>` shkruan `postimet.json` dhe përshkrimet `<celes>.txt` (shpjegimet e fjalorit në kllapa të thjeshta). Për trend të ri shto më parë `mesimi` dhe `shifra` te `tools/rrjete/trendet_mesimi.json`.
2. `python3 tools/rrjete/postimi_gen.py <dosja>/postimet.json <dosja>` dhe `node tools/rrjete/xhiro.js <dosja> <celesat...>` bëjnë fotot 1080×1350. Shiko fotot para se t'i postosh.
3. `MUZIKA=... bash tools/rrjete/short.sh <foto.jpg> <dalja.mp4>` bën Short-in 1080×1920 (muzikë e sintetizuar, pa të drejta autori).
4. Fotot ngarkohen me vidiq_upload_image (lidhje + PUT + transferId), videot me vidiq_video_upload localFile dhe `bash tools/rrjete/ngarko_video.sh <mp4> '<url>'`.
5. Një draft për çdo element: Instagram me foton, YouTube (public, categoryId 28, titull + «#shorts») me videon, e njëjta kohë. Pastaj vidiq_social_post_publish.

Kufijtë: përshkrimi i Instagram-it deri në 2 200 shenja; YouTube përmes vidIQ falas lejon vetëm 3 ngarkime në ditë (rifillon në mesnatë sipas orës së Paqësorit), prandaj përparësi kanë lajmet. **Ritmi (vendim i 30 dhjetorit 2026):** gjithsej **4 postime në ditë në Instagram**, në 08:00, 11:30, 14:30 dhe 19:30 UTC (09:00, 12:30, 15:30, 20:30 me orën e Tiranës). Elementet e reja të faqes zënë vendet e para të lira (edhe të ditës tjetër); vendet që mbeten plotësohen nga `tools/rrjete/radha.txt`, nga lart poshtë, duke hequr rreshtin pasi postohen. Kur një rresht ka «draft vidIQ gati: <postId>», fotoja dhe përshkrimi janë ngarkuar tashmë: mjafton t'i vendosësh orën me vidiq_social_post_draft_update dhe ta publikosh. Kontrollo me vidiq_social_post_list sa postime janë planifikuar tashmë për ditën, që të mos kalohet kufiri. Ky ritëm rishikohet pas raportit dyjavor.

**Reels të animuar (vendim i 2 janarit 2027):** 2 në javë, të martën dhe të premten në vendin 19:30 UTC në Instagram (ky vend rezervohet për reel-in), dhe si Short në YouTube (në krye të `radha_youtube.txt`). Bëhen në ekzekutimin e mëngjesit të së hënës dhe të enjtes, falas, me `tools/rrjete/reels/`: kopjo një skenë ekzistuese (p.sh. `mashtrim-banka.html` për kuizin «Mashtrim apo jo?», `whatsapp2fa.html` për këshilla hap pas hapi), ndrysho tekstin dhe xhiro me `bash tools/rrjete/reels/bej.sh <emri> 21 0.2,3.6,8.4,10.3 16.7 /home/user/video/reel-<emri>.mp4`. Shiko kuadrot me `node tools/rrjete/reels/xhiro.js <emri>.html 21 <dosja> 2,8.6,15.5,19` para postimit. Temat: mashtrime të zakonshme në Shqipëri e Kosovë (bankë, postë, punë, dashuri, investime) dhe këshilla praktike; asnjë emër banke apo kompanie reale në mesazhet e rreme. Stories me sondazh nuk mund të postohen nga vidIQ: përgatit 2–3 foto në javë 1080×1920 te /home/user/video/story/ dhe njofto pronarin.

Kur kufiri i YouTube-it është plot, Short-i i një elementi të ri shkon te `tools/rrjete/radha_youtube.txt` dhe publikohet me përparësi në ekzekutimin e radhës, para elementeve të vjetra. Nëse vidIQ sugjeron orë tjetër (`pacing`), përdor orën e sugjeruar: postimet në Instagram duhet të jenë të paktën rreth 45 minuta larg njëri-tjetrit.
