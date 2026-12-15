<div align="center">

<img src="assets/img/logo-cyberilly.png" width="160" alt="Logoja e Cyberilly">

# Cyberilly

**Shtëpia juaj e sigurisë kibernetike**

*Faqe web për teknologjinë dhe sigurinë kibernetike: udhëzime të thjeshta për familjet dhe bizneset e vogla, mjete që provohen menjëherë dhe ndihmë kur pajisjet ose llogaritë kanë probleme.*

`Që nga 2024 · në shërbimin tuaj`

</div>

---

## 📌 Çfarë ka faqja

| Seksioni | Çfarë bën |
|---|---|
| **Hero** | Mburoja e logos me radar, qarqe që lëvizin në sfond dhe një terminal që “skanon” shtëpinë. |
| **Misioni** | Qëllimi i Cyberilly dhe tri gjërat që bën: faqja, udhëzimet, ndihma. |
| **Laboratori** | Analizues fjalëkalimi (forca, koha për ta thyer, entropia), gjenerator frazash të sigurta dhe test 60-sekondësh “Sa e sigurt është shtëpia juaj digjitale?”. |
| **Kuizi** | 6 mesazhe (SMS, email, WhatsApp, thirrje): i sigurt apo mashtrim? Pas çdo përgjigjeje shpjegohen shenjat. |
| **Udhëzimet** | Këshilla për familjet dhe për bizneset e vogla. Udhëzimet e plota shënohen “së shpejti”. |
| **Lajme** | Lajmet e sigurisë kibernetike nga bota, të shpjeguara shkurt në shqip, secili me foto dhe me burimin e tij. Lista e plotë është te `lajme/`. |
| **Kuriozitete** | Histori të vërteta nga bota e sigurisë, secila me burimin. Te `kuriozitete/`. |
| **Viruset** | Dhjetë llojet më të zakonshme të programeve të këqija: si përhapen, si dallohen, si hiqen. Te `viruset/`. |
| **Kod i hapur** | Dhjetë mjete falas me kod të hapur, me lidhjen zyrtare të shkarkimit. Te `kod-i-hapur/`. |
| **Konfigurimi** | Udhëzime hap pas hapi për Android, iPhone, Windows, router-in, WhatsApp, Google, Facebook dhe fëmijët online. Te `konfigurimi/`. |
| **Bizneset** | Kopjet rezervë, qasja, faturat e rreme, pajisjet, faqja web, plani për incidentin dhe ekipi. Te `bizneset/`. |
| **Rubrikat** | Çfarë është gati dhe çfarë po vjen: kanali në YouTube (videot me AI shënohen qartë) dhe trendet. |
| **Forma e kontaktit** | Mesazhet vijnë në email përmes Web3Forms; nëse shërbimi nuk përgjigjet, mesazhi hapet gati në email ose WhatsApp. |
| **Ndihmë** | Protokolli i urgjencës kur hakohet një llogari dhe kanalet e kontaktit. |

**Privatësia:** mjetet punojnë vetëm në shfletues. Asgjë nuk dërgohet në internet dhe faqja nuk ka gjurmues ose cookies.

## 🗂️ Struktura

```
cyberilly/
├── index.html            ← faqja kryesore
├── 404.html              ← faqja “nuk u gjet”
├── lajme/                ← lista e lajmeve (index.html) dhe një faqe për çdo lajm
├── kuriozitete/, viruset/, kod-i-hapur/, konfigurimi/, bizneset/  ← faqet e njohurive
├── sitemap.xml           ← lista e faqeve për motorët e kërkimit
├── robots.txt
├── .nojekyll             ← GitHub Pages i shërben skedarët siç janë
└── assets/
    ├── css/style.css     ← ngjyrat, shkronjat dhe gjithë dizajni
    ├── css/lajme.css     ← kartat e lajmeve dhe faqja e artikullit
    ├── js/main.js        ← sfondi, terminali, laboratori, kuizi, skedat
    └── img/              ← logoja, ikona (favicon), imazhi për rrjetet sociale
                            dhe img/lajme/ me fotot e lajmeve (nga Unsplash, me emrin e fotografit te çdo lajm)
```

## 🎨 Dizajni

Logoja është ilustrimi me kube dhe mburojë, i ringjyrosur me ngjyrat e logos jeshile-blu:

| Ngjyra | Kodi | Ku përdoret |
|---|---|---|
| Blu e errët | `#0a1733` / `#153059` | sfondi (bluja e ilustrimit) |
| Jeshile neon | `#00e85e` | theksi kryesor, kubet |
| Gardh-blu | `#00a5af` | mesi i gradientit, mburoja |
| Blu | `#0076e9` | fundi i gradientit |
| E kuqe | `#ff4d6d` | **vetëm** për rreziqet dhe paralajmërimet |

Tema aktivizohet me `<html data-tema="hibride">`. Te `style.css` ka edhe një temë të kuqe (`data-tema="kuqe"`) për krahasim.

Shkronjat: **Chakra Petch** (tituj), **Montserrat** (tekst, si te logoja) dhe **JetBrains Mono** (kodi).
Mburoja e logos së vogël është rivizatuar në SVG, që të jetë e mprehtë në çdo madhësi. Faqja respekton `prefers-reduced-motion` për ata që nuk duan animacione.

## 🚀 Publikimi me GitHub Pages

1. Repoja është `NikuCyber26/Cyberilly` (publike).
2. Te repoja: **Settings → Pages → Build and deployment → Deploy from a branch**, zgjidh `main` dhe `/ (root)`, pastaj **Save**.
3. Pas 1–2 minutash faqja hapet te `https://nikucyber26.github.io/Cyberilly/`.

## 🌐 Lidhja me domenin cyberilly.al (më vonë)

Kur të regjistrohet domeni:

1. Krijo skedarin `CNAME` në rrënjë të repos, me një rresht të vetëm: `cyberilly.al`
2. Te regjistruesi i domenit shto këto rekorde DNS:
   - `A` për `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` për `www` → `nikucyber26.github.io`
3. Te **Settings → Pages** shkruaj `cyberilly.al` te *Custom domain* dhe aktivizo **Enforce HTTPS** kur të lejohet.
4. Te `404.html` ndrysho `/Cyberilly/` në `/` (dy vende), sepse faqja do të jetë në rrënjë të domenit.

> Mos e shto `CNAME` para se domeni të jetë regjistruar: faqja te `github.io` do të ridrejtohej në një adresë që ende nuk punon.

## 🛠️ Si ta shohësh në kompjuter

Hape `index.html` në shfletues, ose për rezultat më të saktë:

```bash
python3 -m http.server 8000
# pastaj hap http://localhost:8000
```

---

<div align="center">

Ndërtuar dhe mirëmbajtur nga <a href="https://nikucyber26.github.io/Projekti/">Kreshnik Kamolli</a>

</div>
