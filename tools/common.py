# Pjesët e përbashkëta të faqeve të Cyberilly
import html, pathlib
REPO = pathlib.Path(__file__).resolve().parent.parent
BAZA = 'https://nikucyber26.github.io/Cyberilly/'
SVG = (pathlib.Path(__file__).resolve().parent / 'svg-defs.html').read_text(encoding='utf-8')

RUBRIKAT_MENU = [('kuriozitete', 'Kuriozitete'), ('trendet', 'Trendet'), ('kanali', 'YouTube'), ('viruset', 'Viruset'),
                 ('kod-i-hapur', 'Mjete Sigurie Falas Dhe Të Besueshme'), ('konfigurimi', 'Konfigurimi'), ('bizneset', 'Bizneset')]

def grupi_rubrikave(rel, aktiv=None):
    nen = '\n'.join(f'                    <a href="{rel}{d}/"{' class="aktiv"' if d == aktiv else ''}>{t}</a>' for d, t in RUBRIKAT_MENU)
    return f'''<div class="menuja-grupi">
                    <a href="{rel}#se-shpejti">Rubrikat <span class="shigjeta" aria-hidden="true">▾</span></a>
                    <div class="nenmenuja">
{nen}
                    </div>
                </div>'''

def koka_faqes(rel, aktiv_lajme=True, aktiv=None):
    return f'''    <a class="kalo" href="#kryesore">Kalo te përmbajtja</a>

    <div class="progresi-leximit" id="progresi-leximit" aria-hidden="true"></div>

{SVG}
    <header class="koka" id="koka">
        <div class="enve koka-brenda">
            <a class="marka" href="{rel}" aria-label="Cyberilly, kthehu në kreu">
                <svg class="marka-ikona" aria-hidden="true"><use href="#mburoja"/></svg>
                <span class="marka-emri">CYBERILLY</span>
            </a>
            <nav class="menuja" id="menuja" aria-label="Menuja kryesore">
                <a href="{rel}#misioni">Misioni</a>
                <a href="{rel}#laboratori">Laboratori</a>
                <a href="{rel}#kuizi">Kuizi</a>
                <a href="{rel}#udhezimet">Udhëzimet</a>
                <a href="{rel}lajme/"{' class="aktiv"' if aktiv_lajme else ''}>Lajme</a>
                {grupi_rubrikave(rel, aktiv)}
                <a href="{rel}#ndihme" class="menuja-cta">Kërkoni Ndihmë</a>
            </nav>
            <button class="butoni-menuse" id="butoni-menuse" aria-expanded="false" aria-controls="menuja" aria-label="Hap menunë">
                <span></span><span></span><span></span>
            </button>
        </div>
    </header>
'''

def fundi_faqes(rel):
    return f'''
    <footer class="fundi">
        <div class="enve fundi-brenda">
            <a class="marka" href="{rel}" aria-label="Cyberilly, kthehu në kreu">
                <svg class="marka-ikona" aria-hidden="true"><use href="#mburoja"/></svg>
                <span class="marka-emri">CYBERILLY</span>
            </a>
            <p class="fundi-moto">Shtëpia juaj e sigurisë kibernetike</p>
            <nav class="fundi-rubrikat" aria-label="Rubrikat"><a href="{rel}lajme/">Lajme</a> · <a href="{rel}kuriozitete/">Kuriozitete</a> · <a href="{rel}kanali/">YouTube</a> · <a href="{rel}trendet/">Trendet</a> · <a href="{rel}viruset/">Viruset</a> · <a href="{rel}kod-i-hapur/">Mjete Sigurie Falas</a> · <a href="{rel}konfigurimi/">Konfigurimi</a> · <a href="{rel}bizneset/">Bizneset</a></nav>
            <p class="fundi-rrjetet"><a href="https://www.instagram.com/cyberilly.al/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.youtube.com/@Cyberilly" target="_blank" rel="noopener">YouTube</a></p>
            <p class="fundi-autori">Themeluar nga <a href="https://nikucyber26.github.io/Projekti/" target="_blank" rel="noopener">Kreshnik Kamolli</a> · © <span id="viti">2026</span> Cyberilly</p>
            <p class="kod-etikete fundi-kodi">// pa gjurmues · pa cookies · kod i hapur në GitHub</p>
        </div>
    </footer>

    <script src="{rel}assets/js/main.js" defer></script>
    <script>
        /* Shiriti që tregon sa keni lexuar */
        (function () {{
            var s = document.getElementById("progresi-leximit"), a = document.querySelector(".artikulli-teksti");
            if (!s || !a) return;
            function p() {{
                var r = a.getBoundingClientRect(), h = r.height - window.innerHeight * 0.6;
                s.style.transform = "scaleX(" + Math.min(1, Math.max(0, -r.top / Math.max(h, 1))) + ")";
            }}
            window.addEventListener("scroll", p, {{ passive: true }}); p();
        }})();
    </script>
</body>
</html>
'''

def head(titulli, pershkrimi, rel, url, foto, lloji='website', data=None):
    t = html.escape(titulli, quote=True); p = html.escape(pershkrimi, quote=True)
    extra = f'\n    <meta property="article:published_time" content="{data}">' if data else ''
    return f'''<!DOCTYPE html>
<html lang="sq" data-tema="hibride">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{t} | Cyberilly</title>
    <meta name="description" content="{p}">
    <meta name="theme-color" content="#0a1733">
    <meta name="color-scheme" content="dark">
    <link rel="canonical" href="{url}">

    <meta property="og:type" content="{lloji}">
    <meta property="og:locale" content="sq_AL">
    <meta property="og:site_name" content="Cyberilly">
    <meta property="og:title" content="{t}">
    <meta property="og:description" content="{p}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{BAZA}assets/img/{foto}">{extra}
    <meta name="twitter:card" content="summary_large_image">

    <link rel="icon" href="{rel}assets/img/favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="{rel}assets/img/apple-touch-icon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=JetBrains+Mono:wght@400;600&family=Montserrat:wght@400;500;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">

    <link rel="stylesheet" href="{rel}assets/css/style.css">
    <link rel="stylesheet" href="{rel}assets/css/lajme.css">
</head>
<body class="faqe-lajmesh">
'''
