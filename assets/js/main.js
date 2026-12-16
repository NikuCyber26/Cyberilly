/* =========================================================
   CYBERILLY · gjithë pjesa interaktive e faqes
   Asnjë e dhënë nuk dërgohet në internet: gjithçka punon këtu.
   ========================================================= */
(function () {
    "use strict";

    const levizjeEReduktuar = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const $ = (s, r = document) => r.querySelector(s);
    const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

    /* ---------- Viti në fund të faqes ---------- */
    const viti = $("#viti");
    if (viti) viti.textContent = new Date().getFullYear();

    /* ---------- Menuja: sfond kur rrotullon, hapje në telefon, lidhja aktive ---------- */
    const koka = $("#koka");
    const menuja = $("#menuja");
    const butoniMenuse = $("#butoni-menuse");

    const perditesoKoken = () => koka.classList.toggle("e-rrotulluar", window.scrollY > 20);
    perditesoKoken();
    window.addEventListener("scroll", perditesoKoken, { passive: true });

    const mbyllMenune = () => {
        menuja.classList.remove("e-hapur");
        butoniMenuse.setAttribute("aria-expanded", "false");
        butoniMenuse.setAttribute("aria-label", "Hap menunë");
    };
    butoniMenuse.addEventListener("click", () => {
        const hapur = menuja.classList.toggle("e-hapur");
        butoniMenuse.setAttribute("aria-expanded", String(hapur));
        butoniMenuse.setAttribute("aria-label", hapur ? "Mbyll menunë" : "Hap menunë");
    });
    $$("a", menuja).forEach((a) => a.addEventListener("click", mbyllMenune));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") mbyllMenune(); });

    const lidhjet = $$(".menuja a[href^='#']");
    const seksionet = lidhjet.map((a) => $(a.getAttribute("href"))).filter(Boolean);
    if ("IntersectionObserver" in window) {
        const vezhguesiMenuse = new IntersectionObserver((hyrjet) => {
            hyrjet.forEach((h) => {
                if (!h.isIntersecting) return;
                lidhjet.forEach((a) => a.classList.toggle("aktiv", a.getAttribute("href") === "#" + h.target.id));
            });
        }, { rootMargin: "-45% 0px -50% 0px" });
        seksionet.forEach((s) => vezhguesiMenuse.observe(s));
    }

    /* ---------- Shfaqja e elementeve kur dalin në ekran ---------- */
    const elementetShfaq = $$(".shfaq");
    if ("IntersectionObserver" in window && !levizjeEReduktuar) {
        const vezhguesi = new IntersectionObserver((hyrjet) => {
            hyrjet.forEach((h) => {
                if (h.isIntersecting) {
                    h.target.classList.add("e-dukshme");
                    vezhguesi.unobserve(h.target);
                }
            });
        }, { threshold: 0.12 });
        elementetShfaq.forEach((el, i) => {
            el.style.transitionDelay = (i % 3) * 90 + "ms";
            vezhguesi.observe(el);
        });
    } else {
        elementetShfaq.forEach((el) => el.classList.add("e-dukshme"));
    }

    /* ---------- Drita që ndjek kursorin ---------- */
    const drita = $(".drita-kursorit");
    if (drita && !levizjeEReduktuar && window.matchMedia("(pointer: fine)").matches) {
        window.addEventListener("pointermove", (e) => {
            drita.style.opacity = "1";
            drita.style.transform = `translate(${e.clientX - 280}px, ${e.clientY - 280}px)`;
        }, { passive: true });
    }

    /* =========================================================
       SFONDI: qarqe elektronike që "rriten" si te logoja
       ========================================================= */
    (function qarqet() {
        const canvas = $("#qarqet");
        if (!canvas || !canvas.getContext) return;
        const ctx = canvas.getContext("2d");
        const HAPI = 32;
        const DREJTIMET = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]];
        let w, h, dpr, agjentet = [], kornizaId = null;

        function permasat() {
            dpr = Math.min(window.devicePixelRatio || 1, 1.5);
            w = window.innerWidth; h = window.innerHeight;
            canvas.width = w * dpr; canvas.height = h * dpr;
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            const sasia = Math.min(26, Math.round((w * h) / 70000) + 6);
            agjentet = Array.from({ length: sasia }, krijoAgjent);
        }

        // ngjyrat merren nga tema në CSS (--c1 dhe --c3), që sfondi të ndjekë logon
        const stili = getComputedStyle(document.documentElement);
        const lexo = (v) => stili.getPropertyValue(v).split(",").map(Number);
        const C1 = lexo("--c1"), C3 = lexo("--c3");
        const NYJA = `rgb(${C3.join(",")})`;
        const KOKA = stili.getPropertyValue("--koka-qarkut").trim() || "#c9ffe0";

        function ngjyra(x) {
            // nga theksi i parë (majtas) te i treti (djathtas), si gradienti i logos
            const t = Math.max(0, Math.min(1, x / w));
            const c = C1.map((v, i) => Math.round(v + (C3[i] - v) * t));
            return `rgb(${c.join(",")})`;
        }

        function krijoAgjent() {
            const x = Math.round((Math.random() * w) / HAPI) * HAPI;
            const y = Math.round((Math.random() * h) / HAPI) * HAPI;
            return {
                x, y, nisjaX: x, nisjaY: y,
                d: Math.floor(Math.random() * 8),
                hapa: 6 + Math.floor(Math.random() * 18),
                progresi: 0,
                shpejtesia: 0.06 + Math.random() * 0.08,
                pikaNisjes: false
            };
        }

        function vizato() {
            // zbeh pak vizatimin e mëparshëm (pa e mbuluar sfondin e faqes)
            ctx.globalCompositeOperation = "destination-out";
            ctx.fillStyle = "rgba(0,0,0,0.035)";
            ctx.fillRect(0, 0, w, h);
            ctx.globalCompositeOperation = "source-over";

            for (const a of agjentet) {
                const [dx, dy] = DREJTIMET[a.d];
                const gjatesia = dx && dy ? HAPI : HAPI;
                const px = a.x + dx * gjatesia * a.progresi;
                const py = a.y + dy * gjatesia * a.progresi;
                a.progresi = Math.min(1, a.progresi + a.shpejtesia);
                const nx = a.x + dx * gjatesia * a.progresi;
                const ny = a.y + dy * gjatesia * a.progresi;

                const c = ngjyra(nx);
                if (!a.pikaNisjes) {
                    ctx.strokeStyle = c; ctx.lineWidth = 1.5;
                    ctx.beginPath(); ctx.arc(a.x, a.y, 4, 0, Math.PI * 2); ctx.stroke();
                    a.pikaNisjes = true;
                }
                ctx.strokeStyle = c; ctx.lineWidth = 1.4; ctx.globalAlpha = 0.55;
                ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(nx, ny); ctx.stroke();
                ctx.globalAlpha = 1;

                // koka që shkëlqen
                ctx.fillStyle = KOKA; ctx.shadowColor = c; ctx.shadowBlur = 10;
                ctx.beginPath(); ctx.arc(nx, ny, 1.6, 0, Math.PI * 2); ctx.fill();
                ctx.shadowBlur = 0;

                if (a.progresi >= 1) {
                    a.x = nx; a.y = ny; a.progresi = 0; a.hapa--;
                    // kthesë me 45° herë pas here, si gjurmët në mburojë
                    const r = Math.random();
                    if (r < 0.18) a.d = (a.d + 1) % 8;
                    else if (r < 0.36) a.d = (a.d + 7) % 8;
                    const jashte = a.x < -HAPI || a.y < -HAPI || a.x > w + HAPI || a.y > h + HAPI;
                    if (a.hapa <= 0 || jashte) {
                        // nyja në fund të gjurmës, si pikat blu të logos
                        ctx.fillStyle = NYJA; ctx.strokeStyle = ngjyra(a.x); ctx.lineWidth = 1.5;
                        ctx.beginPath(); ctx.arc(a.x, a.y, 4.5, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
                        Object.assign(a, krijoAgjent());
                    }
                }
            }
            kornizaId = requestAnimationFrame(vizato);
        }

        permasat();
        let kohaRiPermasimit;
        window.addEventListener("resize", () => {
            clearTimeout(kohaRiPermasimit);
            kohaRiPermasimit = setTimeout(permasat, 200);
        });

        if (levizjeEReduktuar) {
            // një vizatim statik, pa lëvizje
            for (let i = 0; i < 120; i++) { cancelAnimationFrame(kornizaId); vizatoNjeHere(); }
        } else {
            kornizaId = requestAnimationFrame(vizato);
            document.addEventListener("visibilitychange", () => {
                if (document.hidden) { cancelAnimationFrame(kornizaId); kornizaId = null; }
                else if (!kornizaId) kornizaId = requestAnimationFrame(vizato);
            });
        }

        function vizatoNjeHere() {
            vizato();
            cancelAnimationFrame(kornizaId);
        }
    })();

    /* =========================================================
       TERMINALI QË SHKRUAN VETË
       ========================================================= */
    (function terminali() {
        const el = $("#terminali");
        if (!el) return;
        const rreshtat = [
            { t: "$ cyberilly skano --shtepia", k: "t-cmd", shpejt: 38 },
            { t: "  Duke kontrolluar 6 pajisje dhe 14 llogari…", k: "t-info" },
            { t: "  [✓] Fjalëkalimet ................. unike dhe të gjata", k: "t-ok" },
            { t: "  [✓] Verifikimi me dy hapa ........ aktiv te email-i", k: "t-ok" },
            { t: "  [✓] Përditësimet ................. automatike", k: "t-ok" },
            { t: "  [!] Router-i Wi-Fi ............... fjalëkalim i paracaktuar", k: "t-kujdes" },
            { t: "  [✓] Kopja rezervë ................ sot, 09:00", k: "t-ok" },
            { t: "> Rekomandim: ndryshoni fjalëkalimin e router-it. Zgjat 3 minuta.", k: "t-info" }
        ];

        const kursori = document.createElement("span");
        kursori.className = "kursori";

        if (levizjeEReduktuar) {
            rreshtat.forEach((r) => {
                const s = document.createElement("span");
                s.className = r.k; s.textContent = r.t + "\n";
                el.appendChild(s);
            });
            el.appendChild(kursori);
            return;
        }

        // Hija: i gjithë teksti, i padukshëm, mban gjithmonë lartësinë përfundimtare
        // që faqja poshtë terminalit të mos lëvizë ndërsa shkruhen rreshtat.
        const hija = document.createElement("span");
        hija.className = "terminali-hija";
        hija.textContent = rreshtat.map((r) => r.t).join("\n") + "\n\u00a0";
        const gjalle = document.createElement("span");
        gjalle.className = "terminali-gjalle";
        el.textContent = "";
        el.append(hija, gjalle);

        const prit = (ms) => new Promise((r) => setTimeout(r, ms));
        async function luaj() {
            while (true) {
                gjalle.textContent = "";
                gjalle.appendChild(kursori);
                for (const r of rreshtat) {
                    const s = document.createElement("span");
                    s.className = r.k;
                    gjalle.insertBefore(s, kursori);
                    if (r.shpejt) {
                        for (const shkronja of r.t) { s.textContent += shkronja; await prit(r.shpejt); }
                    } else {
                        s.textContent = r.t;
                        await prit(420);
                    }
                    s.textContent += "\n";
                }
                await prit(5200);
            }
        }

        // nis vetëm kur terminali duket në ekran
        if ("IntersectionObserver" in window) {
            const v = new IntersectionObserver((h) => {
                if (h[0].isIntersecting) { v.disconnect(); luaj(); }
            });
            v.observe(el);
        } else { luaj(); }
    })();

    /* =========================================================
       MJETI 1: ANALIZUESI I FJALËKALIMIT
       ========================================================= */
    (function fjalekalimi() {
        const input = $("#fjalekalimi");
        if (!input) return;
        const syri = $("#shfaq-fjalekalimin");
        const matesi = $(".matesi");
        const forca = $("#forca");
        const kohaEl = $("#koha-thyerjes");
        const entropiaEl = $("#entropia");
        const keshilla = $("#keshilla");
        const kontrollet = Object.fromEntries($$("#kontrollet li").map((li) => [li.dataset.kontroll, li]));

        const TE_ZAKONSHME = [
            "password", "fjalekalim", "qwerty", "azerty", "admin", "iloveyou", "tedua", "tedua",
            "tirana", "shqiperia", "shqipe", "albania", "kosova", "prishtina", "durres", "football",
            "futboll", "welcome", "monkey", "dragon", "letmein", "master", "sunshine", "princess",
            "abc123", "test", "user", "login", "secret", "sekret", "parola", "zemra", "dashuri"
        ];
        const RRESHTAT_E_TASTIERES = ["qwertyuiop", "asdfghjkl", "zxcvbnm", "1234567890", "abcdefghijklmnopqrstuvwxyz"];
        const SHPEJTESIA = 1e10; // hamendësime në sekondë (sulm offline me kartë grafike)

        function madhesiaEGrupit(p) {
            let n = 0;
            if (/[a-z]/.test(p)) n += 26;
            if (/[A-Z]/.test(p)) n += 26;
            if (/[0-9]/.test(p)) n += 10;
            if (/[^A-Za-z0-9\s]/.test(p)) n += 33;
            if (/\s/.test(p)) n += 1;
            if (/[^\x00-\x7F]/.test(p)) n += 20;
            return Math.max(n, 1);
        }

        function vleresimi(p) {
            const grupi = madhesiaEGrupit(p);
            const bitPerShenje = Math.log2(grupi);
            let bit = p.length * bitPerShenje;
            const i_vogel = p.toLowerCase();
            let kaModel = false;

            // fjalë të njohura
            for (const f of TE_ZAKONSHME) {
                if (i_vogel.includes(f)) {
                    bit -= Math.max(0, f.length * bitPerShenje - 6);
                    kaModel = true;
                }
            }
            // radhë të tastierës ose alfabetit (3+ shenja)
            for (const rr of RRESHTAT_E_TASTIERES) {
                for (let gj = rr.length; gj >= 3; gj--) {
                    for (let i = 0; i + gj <= rr.length; i++) {
                        const copa = rr.slice(i, i + gj);
                        const mbrapsht = copa.split("").reverse().join("");
                        if (i_vogel.includes(copa) || i_vogel.includes(mbrapsht)) {
                            bit -= (gj - 1) * bitPerShenje;
                            kaModel = true;
                            gj = 0; break;
                        }
                    }
                }
            }
            // shenja të përsëritura (aaa, 111)
            const perseritjet = p.match(/(.)\1{2,}/g) || [];
            perseritjet.forEach((m) => { bit -= (m.length - 1) * bitPerShenje; kaModel = true; });
            // vite (1950–2039)
            const vitet = p.match(/(19[5-9]\d|20[0-3]\d)/g) || [];
            vitet.forEach(() => { bit -= Math.max(0, 4 * Math.log2(10) - 7); kaModel = true; });

            bit = Math.max(0, bit);
            return { bit, kaModel };
        }

        function kohaNeTekst(sekonda) {
            if (sekonda < 1) return "menjëherë";
            const njesite = [
                [60, "sekondë", "sekonda"],
                [60, "minutë", "minuta"],
                [24, "orë", "orë"],
                [30.44, "ditë", "ditë"],
                [12, "muaj", "muaj"],
                [100, "vit", "vjet"],
                [Infinity, "shekull", "shekuj"]
            ];
            let vlera = sekonda;
            for (const [kufiri, nj, shum] of njesite) {
                if (vlera < kufiri) {
                    const v = Math.floor(vlera);
                    return `${String(v).replace(/\B(?=(\d{3})+(?!\d))/g, ".")} ${v === 1 ? nj : shum}`;
                }
                vlera /= kufiri;
            }
            return "shekuj";
        }

        function kohaPerBit(bit) {
            const sekonda = Math.pow(2, bit - 1) / SHPEJTESIA;
            if (sekonda > 3.15e7 * 1e9) return "miliarda vjet";
            if (sekonda > 3.15e7 * 1e6) return "miliona vjet";
            return kohaNeTekst(sekonda);
        }

        const NIVELET = [
            [28, 1, "Shumë i dobët"],
            [36, 2, "I dobët"],
            [60, 3, "Mesatar"],
            [80, 4, "I fortë"],
            [Infinity, 5, "Shumë i fortë"]
        ];

        function perditeso() {
            const p = input.value;
            if (!p) {
                matesi.removeAttribute("data-niveli");
                forca.textContent = kohaEl.textContent = entropiaEl.textContent = "—";
                forca.style.color = "";
                Object.values(kontrollet).forEach((li) => li.classList.remove("ok"));
                keshilla.textContent = "";
                return;
            }
            const { bit, kaModel } = vleresimi(p);
            const [, niveli, emri] = NIVELET.find(([kufiri]) => bit < kufiri);
            matesi.dataset.niveli = niveli;
            forca.textContent = emri;
            forca.style.color = ["", "#ff4d6d", "#ff7b47", "#ffb020", "#22b8b0", "#00e85e"][niveli];
            kohaEl.textContent = kohaPerBit(bit);
            entropiaEl.textContent = Math.round(bit) + " bit";

            const gjendja = {
                gjatesia: p.length >= 12,
                shkronja: /[a-z]/.test(p) && /[A-Z]/.test(p),
                numra: /\d/.test(p),
                simbole: /[^A-Za-z0-9\s]/.test(p),
                modele: !kaModel
            };
            for (const [k, ok] of Object.entries(gjendja)) kontrollet[k].classList.toggle("ok", ok);

            if (!gjendja.modele) keshilla.textContent = "Përmban modele që sulmuesit i provojnë të parat (fjalë të njohura, 123, vite). Hiqini.";
            else if (!gjendja.gjatesia) keshilla.textContent = "Gjatësia ka më shumë rëndësi se simbolet: shtoni fjalë, jo vetëm shenja.";
            else if (niveli < 4) keshilla.textContent = "Pothuajse! Një frazë me 5–6 fjalë të rastësishme është më e fortë dhe mbahet mend më lehtë.";
            else keshilla.textContent = "";
        }

        input.addEventListener("input", perditeso);
        syri.addEventListener("click", () => {
            const shfaq = input.type === "password";
            input.type = shfaq ? "text" : "password";
            syri.setAttribute("aria-pressed", String(shfaq));
            syri.setAttribute("aria-label", shfaq ? "Fshih fjalëkalimin" : "Shfaq fjalëkalimin");
        });

        /* ---------- Gjeneratori ---------- */
        const FJALET = Array.from(new Set((
            "mali deti lumi guri dielli hena ylli qielli era shiu bora reja vala liqeni pylli lisi pisha molla dardha " +
            "qershia fiku ulliri rrushi limoni kali qeni macja ujku dhelpra ariu luani tigri shqiponja pula gjeli peshku " +
            "delfini breshka bleta flutura milingona zogu sorra lepuri dreri dhia delja lopa gomari buka djathi mjalti " +
            "kafe supa pica byreku tava kungulli domatja speci patatja karota hudhra qepa misri orizi fasulja dera " +
            "dritarja muri tavani kati shkalla kopshti oborri rruga ura sheshi qyteti fshati kalaja kulla porti anija " +
            "varka treni avioni makina autobusi rrota motori libri fleta lapsi tabela shkolla klasa harta globi ora " +
            "kalendari drita llamba zjarri uji ajri toka bari lulja trendafili gjethja dega fara kodra fusha lugina " +
            "shpella bregu rera guaska ishulli gjiri kepi vullkani akulli bubullima ylberi mjegulla vesa agimi nata " +
            "dita java muaji viti pranvera vera vjeshta dimri janari shkurti marsi prilli maji qershori korriku gushti " +
            "tetori dhjetori kitara violina daullja fyelli vallja festa dasma loja topi goli fitorja kupa medalja vrapi " +
            "noti kampi shporta kutia dryni zinxhiri unaza byzylyku kapela xhaketa fustani pallto shalli doreza syzet " +
            "ombrella portofoli monedha kartela zarfi pulla posta telefoni ekrani tastiera miu kablloja serveri rrjeti " +
            "kodi roboti raketa sateliti planeti kometa galaktika orbita magneti atomi kristali diamanti ari argjendi " +
            "bakri hekuri druri letra xhami plastika balona flamuri gjarpri krokodili zhirafa elefanti zebra majmuni " +
            "papagalli pinguini balena peshkaqeni karavidhja oktapodi meduza koralli sfungjeri arra bajamja lajthia " +
            "fistiku kumbulla pjeshka kajsia shalqiri pjepri banania ananasi mango kivi manaferra boronica"
        ).split(/\s+/)));
        const NDARESIT = ["-", ".", "_", "+", "=", "!", "@", "#"];
        const SHENJAT = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789!@#$%&*?-_+=";

        // numër i rastit, i barabartë për çdo vlerë (pa anim nga "%")
        function rastesor(max) {
            const kufiri = Math.floor(0x100000000 / max) * max;
            const b = new Uint32Array(1);
            do { crypto.getRandomValues(b); } while (b[0] >= kufiri);
            return b[0] % max;
        }

        let lloji = "fraze";
        const dalja = $("#gjeneruar");
        const kopjo = $("#kopjo");

        function gjenero() {
            let rezultati, bit;
            if (lloji === "fraze") {
                const fjale = Array.from({ length: 6 }, () => {
                    const f = FJALET[rastesor(FJALET.length)];
                    return rastesor(2) ? f[0].toUpperCase() + f.slice(1) : f;
                });
                const numri = String(rastesor(100)).padStart(2, "0");
                rezultati = fjale[0];
                for (let i = 1; i < fjale.length; i++) rezultati += NDARESIT[rastesor(NDARESIT.length)] + fjale[i];
                rezultati += NDARESIT[rastesor(NDARESIT.length)] + numri;
                bit = 6 * (Math.log2(FJALET.length) + 1) + 6 * Math.log2(NDARESIT.length) + Math.log2(100);
            } else {
                rezultati = Array.from({ length: 18 }, () => SHENJAT[rastesor(SHENJAT.length)]).join("");
                bit = 18 * Math.log2(SHENJAT.length);
            }
            dalja.textContent = rezultati;
            dalja.title = `≈ ${Math.round(bit)} bit entropi e vërtetë · për ta thyer: ${kohaPerBit(bit)}`;
            $("#gjeneruar-info").textContent = `≈ ${Math.round(bit)} bit entropi e vërtetë · për ta thyer: ${kohaPerBit(bit)}`;
            kopjo.disabled = false;
            kopjo.textContent = "Kopjo";
        }

        $$(".zgjedhesi button").forEach((b) => b.addEventListener("click", () => {
            lloji = b.dataset.lloji;
            $$(".zgjedhesi button").forEach((x) => {
                x.classList.toggle("aktiv", x === b);
                x.setAttribute("aria-pressed", String(x === b));
            });
            gjenero();
        }));
        $("#gjenero").addEventListener("click", gjenero);
        kopjo.addEventListener("click", async () => {
            try {
                await navigator.clipboard.writeText(dalja.textContent);
                kopjo.textContent = "U kopjua ✓";
            } catch {
                const r = document.createRange(); r.selectNodeContents(dalja);
                const s = getSelection(); s.removeAllRanges(); s.addRange(r);
                kopjo.textContent = "Zgjidhe & kopjo";
            }
            setTimeout(() => { kopjo.textContent = "Kopjo"; }, 2000);
        });
    })();

    /* =========================================================
       MJETI 2: PIKËT E SIGURISË
       ========================================================= */
    (function piket() {
        const kutite = $$("#lista-piket input");
        if (!kutite.length) return;
        const rrethi = $("#rrethi-vlera");
        const numri = $("#piket-numri");
        const niveli = $("#piket-teksti");
        const hapi = $("#hapi-radhes");
        const PERIMETRI = 2 * Math.PI * 52;
        let vleraAktuale = 0, animacioni;

        function numeroDeri(objektivi) {
            cancelAnimationFrame(animacioni);
            const nisja = vleraAktuale, t0 = performance.now(), koha = levizjeEReduktuar ? 1 : 600;
            const hap = (t) => {
                const p = Math.min(1, (t - t0) / koha);
                vleraAktuale = Math.round(nisja + (objektivi - nisja) * (1 - Math.pow(1 - p, 3)));
                numri.textContent = vleraAktuale;
                if (p < 1) animacioni = requestAnimationFrame(hap);
            };
            animacioni = requestAnimationFrame(hap);
        }

        function perditeso() {
            const te_shenuara = kutite.filter((k) => k.checked).length;
            const piket = Math.round((te_shenuara / kutite.length) * 100);
            rrethi.style.strokeDashoffset = PERIMETRI * (1 - piket / 100);
            let ngjyra, teksti;
            if (piket < 38) { ngjyra = "#ff4d6d"; teksti = "Rrezik i lartë"; }
            else if (piket < 63) { ngjyra = "#ffb020"; teksti = "Mbrojtje mesatare"; }
            else if (piket < 100) { ngjyra = "#22b8b0"; teksti = "Mbrojtje e mirë"; }
            else { ngjyra = "#00e85e"; teksti = "Shkëlqyeshëm!"; }
            rrethi.style.stroke = ngjyra;
            rrethi.style.color = ngjyra;
            niveli.textContent = teksti;
            niveli.style.color = ngjyra;
            const radhes = kutite.find((k) => !k.checked);
            hapi.classList.toggle("perfundoi", !radhes);
            hapi.textContent = radhes ? radhes.dataset.hapi : "Jeni shembull për të tjerët. Ndajeni këtë faqe me familjen dhe miqtë.";
            numeroDeri(piket);
        }
        kutite.forEach((k) => k.addEventListener("change", perditeso));
        perditeso();
    })();

    /* =========================================================
       KUIZI: I SIGURT APO MASHTRIM?
       ========================================================= */
    (function kuizi() {
        const trupi = $("#kuizi-trupi");
        if (!trupi) return;

        // Shembuj të krijuar për mësim, me emra të përgjithshëm (jo kompani të vërteta).
        const TE_GJITHA = [
            {
                kanali: "SMS", dergues: "POSTA-INFO",
                teksti: 'Pakoja juaj nuk u dorëzua për shkak të adresës së paplotë. Paguani 1,99 € për ridërgim brenda 24 orëve: <span class="lidhja">posta-dergesa-al.info/pagesa</span>',
                pergjigja: "mashtrim",
                shenjat: [
                    "Adresa e faqes nuk është adresa zyrtare e postës.",
                    "Urgjenca («brenda 24 orëve») është aty për t'ju nxituar.",
                    "Pagesa e vogël është kurthi: ata synojnë të dhënat e kartës suaj, jo 1,99 €."
                ]
            },
            {
                kanali: "EMAIL", dergues: "Siguria <no-reply@llogaria-irne.com>",
                teksti: 'Kemi vënë re një hyrje të dyshimtë. Llogaria juaj do të mbyllet sot nëse nuk e konfirmoni fjalëkalimin këtu: <span class="lidhja">llogaria-irne.com/konfirmo</span>',
                pergjigja: "mashtrim",
                shenjat: [
                    "Shikoni me kujdes: «irne» në vend të «ime» (r dhe n bashkë duken si m).",
                    "Asnjë shërbim serioz nuk jua kërkon fjalëkalimin me email.",
                    "Hyni vetë në llogari nga aplikacioni ose duke e shkruar adresën, jo nga lidhja."
                ]
            },
            {
                kanali: "WHATSAPP", dergues: "+44 7700 900 412",
                teksti: "Mami, ky është numri im i ri, telefoni më ra në ujë 😩 Më duhen 300 € urgjent për një faturë, ta kthej nesër. Mos i thuaj babit të lutem!",
                pergjigja: "mashtrim",
                shenjat: [
                    "Një numër i panjohur që thotë se është dikush nga familja.",
                    "Kërkesë urgjente për para dhe «mos i trego askujt».",
                    "Telefononi numrin e vjetër ose bëni një pyetje që e di vetëm fëmija juaj."
                ]
            },
            {
                kanali: "SMS", dergues: "Verify",
                teksti: "Kodi juaj i verifikimit është 482 913. Mos ia jepni askujt këtë kod, as atyre që thonë se janë nga ne.",
                pergjigja: "sigurt",
                kushti: "Supozojmë se sapo provuat të hyni vetë në llogarinë tuaj.",
                shenjat: [
                    "Nëse e kërkuat vetë kodin, ky mesazh është normal.",
                    "Nuk ka lidhje dhe ju paralajmëron të mos e ndani kodin: shenjë e mirë.",
                    "Por nëse NUK e kërkuat ju, dikush e ka fjalëkalimin tuaj: ndryshojeni menjëherë."
                ]
            },
            {
                kanali: "EMAIL", dergues: "Drejtoria <drejtoria@shkolla-jote.edu.al>",
                teksti: "Përshëndetje, takimi me prindërit i së enjtes zhvendoset në orën 17:00, në sallën 3. Faleminderit për mirëkuptimin.",
                pergjigja: "sigurt",
                shenjat: [
                    "Dërguesi është një adresë që e njihni dhe nga e cila keni marrë mesazhe edhe më parë.",
                    "Nuk kërkon para, fjalëkalime, shkarkime ose klikime.",
                    "Informacion i zakonshëm, pa urgjencë të sajuar."
                ]
            },
            {
                kanali: "THIRRJE", dergues: "«Mbështetja Teknike»",
                teksti: "Ju telefonojmë nga mbështetja teknike. Kompjuteri juaj po dërgon viruse. Instaloni këtë program që t'ju ndihmojmë nga larg dhe pastaj na jepni kodin që ju shfaqet.",
                pergjigja: "mashtrim",
                shenjat: [
                    "Kompanitë e mëdha nuk ju telefonojnë vetë për viruse në kompjuterin tuaj.",
                    "Programi «për ndihmë nga larg» u jep mashtruesve kontroll të plotë mbi pajisjen tuaj.",
                    "Mbyllni telefonin. Nëse keni dyshime, kërkoni ndihmë nga dikush që e njihni."
                ]
            },
            {
                kanali: "EMAIL", dergues: "Rimbursimet <refund@fluturime-kthim.com>",
                teksti: 'Fluturimi juaj u anulua. Keni të drejtë për një rimbursim prej 186 €. Plotësoni të dhënat e kartës brenda 48 orëve: <span class="lidhja">fluturime-kthim.com/rimbursim</span>',
                pergjigja: "mashtrim",
                shenjat: [
                    "Linjat ajrore e kthejnë rimbursimin në kartën me të cilën paguat, pa ju kërkuar të dhënat e saj me email.",
                    "Pas çdo rrjedhjeje të dhënash nga një kompani, mashtruesit dërgojnë pikërisht mesazhe të tilla.",
                    "Kontrolloni vetë në aplikacionin ose faqen zyrtare të linjës ajrore."
                ]
            },
            {
                kanali: "WHATSAPP", dergues: "Ana (kontakt)",
                teksti: "Hej, më fal, të erdhi gabimisht një kod 6-shifror me SMS. E prisja unë, ma dërgon pak? 🙏",
                pergjigja: "mashtrim",
                shenjat: [
                    "Kodi që ju vjen me SMS është për llogarinë TUAJ. Kush e merr, ju merr WhatsApp-in.",
                    "Llogaria e Anës ka shumë mundësi të jetë hakuar dhe tani mashtruesi po provon me kontaktet e saj.",
                    "Telefonojeni Anën në numrin që e njihni dhe aktivizoni verifikimin me dy hapa."
                ]
            },
            {
                kanali: "SMS", dergues: "BANKA",
                teksti: 'Karta juaj u përdor për një pagesë prej 749 € në një dyqan online. Nëse nuk e keni bërë ju, anulojeni menjëherë këtu: <span class="lidhja">banka-anulime.net</span>',
                pergjigja: "mashtrim",
                shenjat: [
                    "Frika nga një pagesë e madhe është bërë për t'ju shtyrë të klikoni pa menduar.",
                    "Adresa nuk është ajo e bankës suaj. Banka nuk ju dërgon lidhje për të «anuluar» pagesa.",
                    "Telefononi bankën në numrin që është pas kartës suaj, ose shikoni në aplikacionin zyrtar."
                ]
            },
            {
                kanali: "MESSENGER", dergues: "Meta Support ✓",
                teksti: 'Faqja juaj ka shkelur rregullat e të drejtave të autorit dhe do të fshihet brenda 24 orëve. Nëse mendoni se është gabim, apeloni këtu: <span class="lidhja">meta-apelim-faqe.com</span>',
                pergjigja: "mashtrim",
                shenjat: [
                    "Meta nuk ju shkruan në Messenger për të mbyllur faqen. Shenja ✓ në emër mund ta vërë kushdo.",
                    "Faqja e «apelimit» është false dhe ju kërkon fjalëkalimin dhe kodin e verifikimit.",
                    "Njoftimet e vërteta i gjeni te Accounts Center dhe te «Account status», brenda aplikacionit."
                ]
            },
            {
                kanali: "VIDEO-THIRRJE", dergues: "Numër i ri",
                teksti: "Ju shfaqet mbesa juaj në video, me fytyrën dhe zërin e saj: «Gjyshe, kam bërë një aksident, më duhen 1 500 € për avokatin sot. Mos i thuaj mamit!»",
                pergjigja: "mashtrim",
                shenjat: [
                    "Me inteligjencën artificiale, fytyra dhe zëri mund të falsifikohen edhe në një video-thirrje.",
                    "Numër i ri, urgjencë, para dhe «mos i thuaj askujt»: të gjitha shenjat bashkë.",
                    "Mbylleni dhe telefonojeni mbesën ose prindërit e saj në numrin e vjetër. Bini dakord në familje për një «fjalë sekrete»."
                ]
            },
            {
                kanali: "SMS", dergues: "AUTOSTRADA",
                teksti: 'Keni një tarifë rruge të papaguar prej 4,60 €. Shmangni gjobën prej 50 € duke paguar sot: <span class="lidhja">tarifa-rruges-pagese.com</span>',
                pergjigja: "mashtrim",
                shenjat: [
                    "Sipas Google, faqet false të postës dhe të tarifave të rrugës janë ndër mashtrimet më të përhapura këtë vit.",
                    "Shuma e vogël ju bën të mos dyshoni; qëllimi është karta dhe kodi i bankës.",
                    "Gjobat dhe tarifat i kontrolloni vetë në faqen zyrtare të institucionit."
                ]
            },
            {
                kanali: "EMAIL", dergues: "Dyqani <info@dyqani-yt.al>",
                teksti: "Faleminderit për porosinë #48213! Do t'ju njoftojmë kur të niset. Të gjitha detajet i gjeni në llogarinë tuaj në faqen tonë.",
                pergjigja: "sigurt",
                kushti: "Supozojmë se sapo bëtë vetë një porosi në këtë dyqan.",
                shenjat: [
                    "Prisnit një mesazh të tillë, sepse sapo bëtë porosinë.",
                    "Nuk ju kërkon pagesë, të dhëna karte apo klikime urgjente.",
                    "Për çdo pyetje, hyni vetë në llogari, jo nga lidhje në email."
                ]
            },
            {
                kanali: "THIRRJE", dergues: "Banka (numri duket i saktë)",
                teksti: "«Jemi nga departamenti i mashtrimeve të bankës. Dikush po përpiqet të tërheqë para nga llogaria juaj. Për ta ndaluar, na lexoni kodin që sapo ju erdhi me SMS.»",
                pergjigja: "mashtrim",
                shenjat: [
                    "Numri që shfaqet në ekran mund të falsifikohet; nuk është provë.",
                    "Asnjë bankë nuk jua kërkon kodin e SMS-së. Kodi është pikërisht ai që u duhet mashtruesve për të marrë paratë.",
                    "Mbylleni dhe telefononi vetë bankën në numrin pas kartës."
                ]
            },
            {
                kanali: "INSTAGRAM", dergues: "@shoqja_juaj",
                teksti: 'Po marr pjesë në një konkurs, më voto të lutem 🙏 Duhet vetëm të hysh me llogarinë tënde të Instagram-it: <span class="lidhja">votim-konkurs-ig.com</span>',
                pergjigja: "mashtrim",
                shenjat: [
                    "Llogaria e shoqes suaj ka shumë mundësi të jetë hakuar.",
                    "Faqja e «votimit» ju kërkon fjalëkalimin e Instagram-it: kështu merret edhe llogaria juaj.",
                    "Pyeteni shoqen me telefon ose në një aplikacion tjetër."
                ]
            },
            {
                kanali: "TELEGRAM", dergues: "Punësim Online",
                teksti: "Ju kemi zgjedhur për punë nga shtëpia: 80 € në ditë vetëm duke pëlqyer video. Për të filluar, paguani 30 € regjistrim te administratori.",
                pergjigja: "mashtrim",
                shenjat: [
                    "Askush nuk ju paguan 80 € në ditë për të pëlqyer video.",
                    "Një punë e vërtetë nuk ju kërkon të paguani për t'u regjistruar.",
                    "Në fillim mund t'ju japin pak para, për t'ju bindur të paguani shuma më të mëdha më pas."
                ]
            },
            {
                kanali: "NJOFTIM", dergues: "Dritare në shfletues",
                teksti: "⚠ Telefoni juaj ka 4 viruse! Bateria do të dëmtohet brenda 2 minutash. Shkarkoni «Pastruesin» tani për t'i hequr.",
                pergjigja: "mashtrim",
                shenjat: [
                    "Një faqe interneti nuk mund ta dijë nëse telefoni juaj ka viruse.",
                    "Numëruesi i kohës është aty për t'ju trembur.",
                    "Mbylleni faqen. Mos shkarkoni asgjë; aplikacioni i «pastrimit» është vetë problemi."
                ]
            },
            {
                kanali: "EMAIL", dergues: "Drejtori <drejtori.kompania@gmail.com>",
                teksti: "Jam në mbledhje dhe s'mund të flas. Më bli urgjent 5 karta dhuratë nga 100 € dhe më dërgo kodet me foto. T'i kthej nesër.",
                pergjigja: "mashtrim",
                shenjat: [
                    "Adresa është Gmail personal, jo adresa e kompanisë.",
                    "Kartat dhuratë janë mënyra e preferuar e mashtruesve, sepse paratë nuk kthehen dot.",
                    "Pyeteni drejtorin me telefon ose personalisht, edhe nëse «nuk mund të flasë»."
                ]
            },
            {
                kanali: "SMS", dergues: "OPERATORI",
                teksti: "Fatura juaj e dhjetorit është 1 200 lekë. Mund ta paguani në aplikacionin tonë ose në çdo pikë shitjeje.",
                pergjigja: "sigurt",
                kushti: "Supozojmë se jeni klient i këtij operatori dhe shuma përputhet me faturat tuaja të zakonshme.",
                shenjat: [
                    "Nuk ka lidhje dhe nuk ju kërkon të dhëna.",
                    "Ju tregon mënyrat zyrtare të pagesës: aplikacionin dhe pikat e shitjes.",
                    "Shuma dhe dërguesi janë ata që prisnit."
                ]
            },
            {
                kanali: "WHATSAPP", dergues: "Investime 🚀 (grup)",
                teksti: "Ditën e parë fitova 2 000 € me platformën tonë kripto! Shkruani administratorit dhe filloni me vetëm 250 €. Fitimi është i garantuar.",
                pergjigja: "mashtrim",
                shenjat: [
                    "Askush nuk mund të garantojë fitim në investime, aq më pak në kripto.",
                    "Ju shtuan në një grup të panjohur dhe «fitimtarët» janë shpesh llogari false.",
                    "Paratë e dërguara në platforma të tilla zakonisht nuk kthehen më."
                ]
            },
            {
                kanali: "SMS", dergues: "KLINIKA",
                teksti: "Ju kujtojmë vizitën tuaj nesër në orën 10:30. Nëse nuk mund të vini, ju lutemi na telefononi.",
                pergjigja: "sigurt",
                kushti: "Supozojmë se keni lënë vërtet një vizitë për nesër.",
                shenjat: [
                    "Përputhet me diçka që e keni rregulluar vetë.",
                    "Nuk ka lidhje, pagesë apo kërkesë për të dhëna.",
                    "Nëse duhet të telefononi, përdorni numrin që e keni nga klinika, jo një numër të ri."
                ]
            },
            {
                kanali: "EMAIL", dergues: "Ardit <ardit@kompania-jote.al>",
                teksti: "Dokumenti për mbledhjen e nesërme është në dosjen e përbashkët të ekipit, siç folëm sot në mëngjes.",
                pergjigja: "sigurt",
                kushti: "Supozojmë se e folët vërtet këtë mëngjes dhe adresa është ajo e kolegut tuaj.",
                shenjat: [
                    "Vjen nga adresa e njohur e kolegut dhe i referohet një bisede të vërtetë.",
                    "Nuk ka bashkëngjitje (attachment) të çuditshme, lidhje të panjohura apo urgjencë.",
                    "Dokumentin e hapni vetë nga dosja e përbashkët që e njihni."
                ]
            }
        ];

        // Çdo raund: 10 mesazhe (3 të sigurta, 7 mashtrime). Disa janë të shkruara me dorë, të tjerat krijohen
        // automatikisht nga modele me pjesë që ndryshojnë (kuizi-mesazhet.js), që «Provoni përsëri» të sjellë
        // gjithmonë mesazhe të reja. Lista e të parëve ruhet vetëm në pajisjen tuaj.
        const PRZIEJ = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
        TE_GJITHA.forEach((p, i) => { p.id = i; });
        let pare = [];
        try { pare = JSON.parse(localStorage.getItem("cyberilly-kuizi-pare") || "[]"); } catch (e) { pare = []; }
        const teksteTePara = new Set();
        const meDore = (lloji, sa) => {
            const grupi = TE_GJITHA.filter((p) => p.pergjigja === lloji);
            let te_reja = grupi.filter((p) => !pare.includes(p.id));
            if (!te_reja.length) { pare = pare.filter((id) => !grupi.some((p) => p.id === id)); te_reja = grupi; }
            return PRZIEJ(te_reja).slice(0, sa);
        };
        const teKrijuara = (lloji, sa) => {
            const G = window.KuiziMesazhet, dalja = [];
            for (let prova = 0; G && dalja.length < sa && prova < 200; prova++) {
                const m = G[lloji]();
                if (!teksteTePara.has(m.teksti)) { teksteTePara.add(m.teksti); dalja.push(m); }
            }
            return dalja;
        };
        const merr = (lloji, sa, saMeDore) => {
            const d = meDore(lloji, window.KuiziMesazhet ? saMeDore : sa);
            return d.concat(teKrijuara(lloji, sa - d.length));
        };
        const zgjidh = () => {
            const raundi = PRZIEJ(merr("sigurt", 3, 1).concat(merr("mashtrim", 7, 2)));
            raundi.forEach((p) => { if (p.id !== undefined && !pare.includes(p.id)) pare.push(p.id); });
            try { localStorage.setItem("cyberilly-kuizi-pare", JSON.stringify(pare)); } catch (e) { /* pa ruajtje */ }
            return raundi;
        };
        let PYETJET = zgjidh();

        let indeksi = 0, piket = 0, perfundoi = false;
        const kanali = $("#mesazhi-kanali");
        const dergues = $("#mesazhi-dergues");
        const teksti = $("#mesazhi-teksti");
        const butonat = $$(".kuizi-butonat .btn");
        const shpjegimi = $("#shpjegimi");
        const titulli = $("#shpjegimi-titulli");
        const shenjat = $("#shpjegimi-shenjat");
        const tjetri = $("#kuizi-tjetri");
        const fundi = $("#kuizi-fundi");
        const shiriti = $("#kuizi-shiriti");

        $("#kuizi-gjithsej").textContent = PYETJET.length;

        function shfaqPyetjen() {
            const p = PYETJET[indeksi];
            kanali.textContent = p.kanali;
            dergues.textContent = p.dergues;
            teksti.innerHTML = p.teksti + (p.kushti ? `<br><br><em style="color:#9fb3d9;font-size:.88em">${p.kushti}</em>` : "");
            // rinis animacionin e flluskës
            teksti.style.animation = "none"; void teksti.offsetWidth; teksti.style.animation = "";
            butonat.forEach((b) => { b.disabled = false; b.classList.remove("zgjedhur"); });
            shpjegimi.hidden = true;
            $("#kuizi-nr").textContent = indeksi + 1;
            $("#kuizi-piket").textContent = piket;
            shiriti.style.width = (indeksi / PYETJET.length) * 100 + "%";
        }

        butonat.forEach((b) => b.addEventListener("click", () => {
            if (perfundoi) return;
            const p = PYETJET[indeksi];
            const sakte = b.dataset.pergjigja === p.pergjigja;
            if (sakte) piket++;
            butonat.forEach((x) => { x.disabled = true; });
            b.classList.add("zgjedhur");
            shpjegimi.className = "shpjegimi " + (sakte ? "sakte" : "gabim");
            titulli.textContent = (sakte ? "✓ Saktë! " : "✗ Jo kësaj radhe. ") +
                (p.pergjigja === "mashtrim" ? "Ky është mashtrim." : "Ky mesazh është i sigurt.");
            shenjat.innerHTML = "";
            p.shenjat.forEach((s) => { const li = document.createElement("li"); li.textContent = s; shenjat.appendChild(li); });
            tjetri.textContent = indeksi === PYETJET.length - 1 ? "Shikoni rezultatin →" : "Mesazhi tjetër →";
            shpjegimi.hidden = false;
            $("#kuizi-piket").textContent = piket;
            shiriti.style.width = ((indeksi + 1) / PYETJET.length) * 100 + "%";
            tjetri.focus({ preventScroll: true });
        }));

        tjetri.addEventListener("click", () => {
            indeksi++;
            if (indeksi < PYETJET.length) { shfaqPyetjen(); return; }
            perfundoi = true;
            trupi.hidden = true;
            fundi.hidden = false;
            $("#rezultati-final").textContent = `${piket}/${PYETJET.length}`;
            const mesazhet = [
                "Për momentin mashtruesit e kanë ende të lehtë, por kjo ndryshon shpejt. Provojeni edhe një herë dhe lexoni shenjat.",
                "Keni instinkt të mirë, por disa kurthe ju kalojnë. Mbani mend: urgjenca dhe lidhjet e çuditshme janë shenjë alarmi.",
                "Shumë mirë! I dalloni shumicën e mashtrimeve. Ndajeni kuizin me familjen.",
                "Perfekt! Jeni mbrojtës i vërtetë. Tani ndihmoni prindërit dhe miqtë ta bëjnë këtë kuiz."
            ];
            const r = piket / PYETJET.length;
            $("#rezultati-mesazhi").textContent = mesazhet[r === 1 ? 3 : r >= .66 ? 2 : r >= .4 ? 1 : 0];
            $("#kuizi-perseri").focus({ preventScroll: true });
        });

        $("#kuizi-perseri").addEventListener("click", () => {
            indeksi = 0; piket = 0; perfundoi = false; PYETJET = zgjidh();
            fundi.hidden = true; trupi.hidden = false;
            shfaqPyetjen();
        });

        shfaqPyetjen();
    })();

    /* =========================================================
       SKEDAT E UDHËZIMEVE
       ========================================================= */
    (function skedat() {
        const skedat = $$(".skedat [role='tab']");
        if (!skedat.length) return;
        const treguesi = $(".skedat-treguesi");

        function vendosTreguesin(s) {
            treguesi.style.width = s.offsetWidth + "px";
            treguesi.style.transform = `translateX(${s.offsetLeft - 5}px)`;
        }
        function zgjidh(s, fokus) {
            skedat.forEach((x) => {
                const aktiv = x === s;
                x.setAttribute("aria-selected", String(aktiv));
                x.tabIndex = aktiv ? 0 : -1;
                $("#" + x.getAttribute("aria-controls")).hidden = !aktiv;
            });
            vendosTreguesin(s);
            if (fokus) s.focus();
        }
        skedat.forEach((s, i) => {
            s.addEventListener("click", () => zgjidh(s));
            s.addEventListener("keydown", (e) => {
                if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
                    e.preventDefault();
                    const tjetra = skedat[(i + (e.key === "ArrowRight" ? 1 : -1) + skedat.length) % skedat.length];
                    zgjidh(tjetra, true);
                }
            });
        });
        const aktive = () => skedat.find((s) => s.getAttribute("aria-selected") === "true");
        window.addEventListener("resize", () => vendosTreguesin(aktive()));
        if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => vendosTreguesin(aktive()));
        vendosTreguesin(aktive());
    })();
})();
