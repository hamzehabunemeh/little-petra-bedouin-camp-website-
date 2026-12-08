"""Generate the static site (English at the root, Arabic in /ar).

Run from the repository root:  python3 tools/build.py
All copy lives in this file; each string is given as T(english, arabic).
"""
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- settings
EMAIL = "reservations@littlepetracamp.com"
WHATSAPP = "962775312882"           # +962 7 7531 2882
WA_DISPLAY = "+962 7 7531 2882"
PHONES = ["+962 777 547 129", "+962 795 352 540", "+962 778 200 299"]
INSTAGRAM = "https://www.instagram.com/little_petra_bedouin_camp/"
FACEBOOK = "https://www.facebook.com/LP.bedouincamp"
MAPS = "https://www.google.com/maps/search/?api=1&query=Little+Petra+Bedouin+Camp"
MAP_EMBED = "https://maps.google.com/maps?q=Little%20Petra%20Bedouin%20Camp%2C%20Al-Beida%2C%20Jordan&z=13&output=embed"

# Indicative rates from Booking.com (2 guests, before 7% tax). TO CONFIRM with the camp.
TENTS = [
    # key, price, en name, ar name, guests, bathroom en/ar, extra en/ar
    ("single", 63, "Single Room Tent", "خيمة غرفة مفردة", 1, ("Shared bathroom", "حمّام مشترك"), ("Ideal for solo travellers", "مثالية للمسافر المنفرد")),
    ("double", 76, "Double Room Tent", "خيمة غرفة مزدوجة", 2, ("Shared bathroom", "حمّام مشترك"), ("Double or twin beds", "سرير مزدوج أو سريران")),
    ("deluxe-double", 102, "Deluxe Double Tent", "خيمة ديلوكس مزدوجة", 2, ("Private bathroom", "حمّام خاص"), ("More space and comfort", "مساحة وراحة أكبر")),
    ("luxury-double", 127, "Luxury Double Tent", "خيمة فاخرة مزدوجة", 2, ("Private bathroom", "حمّام خاص"), ("Our finest tent for two", "أرقى خيامنا لشخصين")),
    ("family", 152, "Deluxe Family Tent", "خيمة ديلوكس عائلية", 4, ("Private bathroom", "حمّام خاص"), ("Room for the whole family", "تتّسع للعائلة كلها")),
]

PAGES = ["index", "tents", "experiences", "dining", "gallery", "location", "about", "book", "contact"]
NAV = {
    "index": ("Home", "الرئيسية"), "tents": ("Tents", "الخيام"), "experiences": ("Experiences", "التجارب"),
    "dining": ("Dining", "المطعم"), "gallery": ("Gallery", "المعرض"), "location": ("Location", "الموقع"),
    "about": ("Our Story", "قصتنا"), "book": ("Book", "احجز"), "contact": ("Contact", "اتصل بنا"),
}

LANG = "en"
CURRENT = ' aria-current="page"'


def T(en, ar):
    return ar if LANG == "ar" else en


def P():  # path prefix back to the site root
    return "../" if LANG == "ar" else ""


def href(page, query=""):
    return f"{page}.html{query}"


def img(name, alt, sizes="100vw", eager=False, cls=""):
    p = P()
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/webp" srcset="{p}assets/img/{name}-800.webp 800w, {p}assets/img/{name}-1600.webp 1600w" sizes="{sizes}">'
            f'<img src="{p}assets/img/{name}-1600.jpg" alt="{escape(alt)}" {load} class="{cls}"></picture>')


ARROW = '<svg class="arr" width="18" height="10" viewBox="0 0 18 10" fill="none" stroke="currentColor"><path d="M0 5h17M13 1l4 4-4 4"/></svg>'

ICONS = {
    "fire": '<svg viewBox="0 0 32 32"><path d="M16 29c-5.5 0-9-3.6-9-8.4 0-5 4.3-7.6 5-12.6 3 2 4.2 5 4 7.6 1.4-1 2.3-2.8 2.4-4.6 3.8 2.8 5.6 6.4 5.6 9.6 0 4.8-3.5 8.4-8 8.4z"/><path d="M16 29c-2.2 0-3.6-1.5-3.6-3.5 0-2.4 2.3-3.6 3.6-5.5 1.3 1.9 3.6 3.1 3.6 5.5 0 2-1.4 3.5-3.6 3.5z"/></svg>',
    "music": '<svg viewBox="0 0 32 32"><path d="M12 24V7l14-3v17"/><circle cx="8.5" cy="24" r="3.5"/><circle cx="22.5" cy="21" r="3.5"/></svg>',
    "hike": '<svg viewBox="0 0 32 32"><path d="M3 27l8-13 5 7 4-5 9 11z"/><circle cx="22" cy="7" r="2.5"/></svg>',
    "horse": '<svg viewBox="0 0 32 32"><path d="M6 27v-8c0-4 3-6 6-6h6l3-6 3 1-1 5 4 4-2 2-4-2v10M12 27v-6"/></svg>',
    "pot": '<svg viewBox="0 0 32 32"><path d="M5 14h22v4a9 9 0 0 1-9 9h-4a9 9 0 0 1-9-9z"/><path d="M3 14h26M11 9c0-2 2-2 2-4M16 9c0-2 2-2 2-4M21 9c0-2 2-2 2-4"/></svg>',
    "bus": '<svg viewBox="0 0 32 32"><rect x="5" y="5" width="22" height="19" rx="2"/><path d="M5 15h22M9 24v3M23 24v3"/><circle cx="10" cy="20" r="1"/><circle cx="22" cy="20" r="1"/></svg>',
    "plane": '<svg viewBox="0 0 32 32"><path d="M3 18l26-9-6 18-6-7-6 3 1-6z"/></svg>',
    "car": '<svg viewBox="0 0 32 32"><path d="M4 21v-5l3-6h18l3 6v5z"/><circle cx="10" cy="22" r="2.5"/><circle cx="22" cy="22" r="2.5"/></svg>',
    "smoke": '<svg viewBox="0 0 32 32"><path d="M13 28h6l1-10h-8zM16 18V9"/><path d="M16 9c-4 0-4-5 0-5s4-3 0-3"/></svg>',
    "star": '<svg viewBox="0 0 32 32"><path d="M16 3l3.5 8.5L28 12l-6.5 6 2 9L16 22.5 8.5 27l2-9L4 12l8.5-.5z"/></svg>',
    "paw": '<svg viewBox="0 0 32 32"><ellipse cx="16" cy="21" rx="6" ry="5"/><circle cx="8" cy="13" r="2.5"/><circle cx="13" cy="8" r="2.5"/><circle cx="19" cy="8" r="2.5"/><circle cx="24" cy="13" r="2.5"/></svg>',
    "clock": '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="12"/><path d="M16 9v7l5 3"/></svg>',
}

WA_SVG = '<svg viewBox="0 0 32 32"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.4.7 4.7 1.9 6.7L3 29l6.9-2.1c1.9 1 4 1.6 6.1 1.6 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23.1c-1.9 0-3.8-.5-5.4-1.5l-.4-.2-4.1 1.2 1.2-4-.3-.4c-1.1-1.7-1.7-3.6-1.7-5.6C5.3 9.8 10.1 5 16 5s10.7 4.8 10.7 10.6S21.9 26.1 16 26.1zm5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.4 1.4 3.6c.2.2 2.4 3.7 5.9 5.1 2.9 1.1 3.5.9 4.1.9.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM21.9 7.1c-.1-1.6-.4-3-1.6-4.2S17.6 1.4 16 1.3C14.3 1.2 9.7 1.2 8 1.3c-1.6.1-3 .4-4.2 1.6S2.2 5.5 2.1 7.1C2 8.8 2 13.3 2.1 15c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.7.1 6.3.1 8 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.7.1-6.2.2-7.9zM19.8 18.8a3.3 3.3 0 0 1-1.8 1.8c-1.3.5-4.3.4-5.7.4s-4.4.1-5.7-.4a3.3 3.3 0 0 1-1.8-1.8c-.5-1.3-.4-4.3-.4-5.7s-.1-4.4.4-5.7a3.3 3.3 0 0 1 1.8-1.8c1.3-.5 4.3-.4 5.7-.4s4.4-.1 5.7.4a3.3 3.3 0 0 1 1.8 1.8c.5 1.3.4 4.3.4 5.7s.1 4.4-.4 5.7z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24"><path d="M14 8.5V6.6c0-.9.6-1.1 1-1.1h2.6V1.6L14 1.5c-4 0-4.9 3-4.9 4.9v2.1H6.8v4h2.3V22.5H14V12.5h3.3l.4-4z"/></svg>'

PRELOADER_DOTS = "".join(
    f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [
        (68, 150, 1.6), (76, 140, 1.3), (86, 132, 1.8), (96, 126, 1.4), (108, 122, 1.9), (120, 128, 1.4),
        (130, 136, 1.7), (138, 146, 1.3), (80, 160, 1.5), (94, 152, 1.9), (110, 146, 1.4), (124, 156, 1.7),
        (100, 166, 1.4), (132, 166, 1.3), (70, 172, 1.4), (116, 172, 1.6), (88, 176, 1.3)])


# ---------------------------------------------------------------- layout
def head(page, title, desc):
    p = P()
    other = f"../{page}.html" if LANG == "ar" else f"ar/{page}.html"
    fonts = ("family=Reem+Kufi:wght@400;500;600&family=Tajawal:wght@300;400;500;700&family=Cinzel:wght@500"
             if LANG == "ar" else
             "family=Cinzel:wght@500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@300;400;500")
    full = f"{title} · Little Petra Bedouin Camp" if page != "index" else T("Little Petra Bedouin Camp · Luxury Bedouin camp near Petra, Jordan", "مخيم البترا الصغيرة البدوي · مخيم بدوي فاخر قرب البترا")
    return f"""<!doctype html>
<html lang="{LANG}" dir="{'rtl' if LANG == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="claude:search" content="A multi-page luxury website for a Bedouin desert camp near Petra, Jordan, in English and Arabic. Visitors browse tents and rates, experiences, dining, a photo gallery and location, and send a booking request. Dark night-sky design with gold accents and scroll animations, like a boutique hotel site.">
<meta name="description" content="{escape(desc)}">
<!-- Demo preview: keep out of search engines until the camp approves -->
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#14171F">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{p}assets/img/aerial-night-1600.jpg">
<link rel="alternate" hreflang="{'en' if LANG == 'ar' else 'ar'}" href="{other}">
<link rel="icon" href="{p}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}assets/brand/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{p}assets/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<link rel="stylesheet" href="{p}assets/css/main.css">
</head>
<body class="page-{page}">
<a class="skip" href="#main">{T('Skip to content', 'انتقل إلى المحتوى')}</a>
"""


def preloader():
    return f"""<div class="preloader" aria-hidden="true"><div>
<svg viewBox="40 40 120 150"><path class="arch" d="M52 182V92a48 48 0 0 1 96 0v90z"/><path class="star" d="M100 64l2.4 5.6 6 .4-4.6 3.9 1.5 5.9-5.3-3.2-5.3 3.2 1.5-5.9-4.6-3.9 6-.4z"/><g class="dots">{PRELOADER_DOTS}</g></svg>
<p>LITTLE PETRA</p></div></div>
"""


def nav(page):
    p = P()
    other = f"../{page}.html" if LANG == "ar" else f"ar/{page}.html"
    links = "".join(
        f'<li><a href="{href(k)}"{CURRENT if k == page else ""}>{T(*NAV[k])}</a></li>'
        for k in PAGES if k not in ("book",))
    menu = "".join(f'<li><a href="{href(k)}" style="--i:{i}">{T(*NAV[k])}</a></li>' for i, k in enumerate(PAGES))
    return f"""<div class="progress" aria-hidden="true"></div>
<div class="curtain" aria-hidden="true"></div>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="{href('index')}" aria-label="Little Petra Bedouin Camp">
      <img src="{p}assets/brand/little-petra-icon-gold.svg" alt="" width="34" height="34">
      <span><b>LITTLE PETRA</b><small>BEDOUIN CAMP</small></span>
    </a>
    <nav aria-label="{T('Main', 'القائمة الرئيسية')}"><ul class="nav__links">{links}</ul></nav>
    <div class="nav__right">
      <a class="lang" href="{other}" hreflang="{'en' if LANG == 'ar' else 'ar'}" lang="{'en' if LANG == 'ar' else 'ar'}">{T('العربية', 'English')}</a>
      <a class="btn" href="{href('book')}"><span>{T('Book your stay', 'احجز إقامتك')}</span></a>
      <button class="burger" aria-label="{T('Menu', 'القائمة')}" aria-expanded="false"><i></i><i></i></button>
    </div>
  </div>
</header>
<div class="menu" id="menu">
  <ol>{menu}</ol>
  <div class="menu__foot"><a href="https://wa.me/{WHATSAPP}" dir="ltr">WhatsApp {WA_DISPLAY}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div>
"""


def footer():
    p = P()
    pages = "".join(f'<li><a href="{href(k)}">{T(*NAV[k])}</a></li>' for k in PAGES[:5])
    pages2 = "".join(f'<li><a href="{href(k)}">{T(*NAV[k])}</a></li>' for k in PAGES[5:])
    phones = "".join(f'<li><a href="tel:{ph.replace(" ", "")}" dir="ltr">{ph}</a></li>' for ph in PHONES)
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div>
        <a class="footer__logo" href="{href('index')}"><img src="{p}assets/brand/little-petra-logo-gold.svg" alt="Little Petra Bedouin Camp" width="220" height="134" loading="lazy"></a>
        <p class="muted small" style="max-width:26em;margin-top:1.4rem">{T('Al-Beida, 1.4 km from Little Petra and about 5 km from the Petra Visitor Centre, Wadi Musa, Jordan.', 'البيضاء، على بعد 1.4 كم من البترا الصغيرة ونحو 5 كم من مركز زوار البترا، وادي موسى، الأردن.')}</p>
        <div class="socials">
          <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a>
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a>
          <a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a>
        </div>
      </div>
      <div><h4>{T('Explore', 'استكشف')}</h4><ul>{pages}</ul></div>
      <div><h4>{T('Plan', 'خطّط')}</h4><ul>{pages2}</ul></div>
      <div><h4>{T('Reservations', 'الحجوزات')}</h4><ul>
        <li><a href="https://wa.me/{WHATSAPP}" dir="ltr">WhatsApp {WA_DISPLAY}</a></li>{phones}
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
    </div>
    <div class="footer__bottom">
      <span>© 2026 Little Petra Bedouin Camp</span>
      <span>{T('Check-in 2–7 PM · Check-out by 10 AM', 'تسجيل الوصول 2–7 مساءً · المغادرة حتى 10 صباحًا')}</span>
    </div>
  </div>
</footer>
<a class="wa" href="https://wa.me/{WHATSAPP}?text={T('Hello%2C%20I%27d%20like%20to%20book%20a%20stay%20at%20Little%20Petra%20Bedouin%20Camp', '%D9%85%D8%B1%D8%AD%D8%A8%D8%A7%D9%8B%D8%8C%20%D8%A3%D9%88%D8%AF%20%D8%AD%D8%AC%D8%B2%20%D8%A5%D9%82%D8%A7%D9%85%D8%A9')}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a>
<script src="{p}assets/vendor/lenis.min.js" defer></script>
<script src="{p}assets/vendor/gsap.min.js" defer></script>
<script src="{p}assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="{p}assets/vendor/SplitText.min.js" defer></script>
<script src="{p}assets/js/main.js" defer></script>
</body>
</html>
"""


def page_hero(image, eyebrow, title, lead, alt):
    return f"""<section class="hero hero--page">
  <div class="hero__media">{img(image, alt, eager=True)}</div>
  <div class="hero__content wrap">
    <p class="eyebrow" data-hero-fade>{eyebrow}</p>
    <h1 class="h1" data-hero-title data-split-hero style="margin-top:1.2rem">{title}</h1>
    <p class="lead" data-hero-fade>{lead}</p>
  </div>
  <div class="scroll-cue" aria-hidden="true"></div>
</section>"""


def cta(image="moonlit-path"):
    return f"""<section class="cta">
  <div class="bg">{img(image, T('Lantern-lit path at night', 'ممر مضاء بالفوانيس ليلًا'))}</div>
  <div class="wrap">
    <p class="eyebrow reveal">{T('Your night in the desert', 'ليلتك في الصحراء')}</p>
    <h2 class="h1" data-split style="margin-top:1.2rem">{T('The stars are <em>waiting</em>', 'النجوم <em>بانتظارك</em>')}</h2>
    <p class="lead reveal" style="margin:1.5rem auto 0">{T('Best rate when you book direct. We confirm every request personally by email or WhatsApp.', 'أفضل سعر عند الحجز المباشر. نؤكّد كل طلب شخصيًا عبر البريد الإلكتروني أو واتساب.')}</p>
    <a class="btn reveal" href="{href('book')}"><span>{T('Check availability', 'تحقّق من التوفر')}</span>{ARROW}</a>
  </div>
</section>"""


def guests_label(n):
    return T({1: "1 guest", 2: "Up to 2 guests"}.get(n, f"Up to {n} guests"), {1: "لشخص واحد", 2: "حتى شخصين"}.get(n, f"حتى {n} أشخاص"))


def price_from(price):
    return T(f"From ${price} / night", f"ابتداءً من {price}$ / الليلة")


# ---------------------------------------------------------------- pages
def page_index():
    stays = ""
    picks = [("tents-black", TENTS[2]), ("room-twin", TENTS[1]), ("tents-white", TENTS[4])]
    for image, t in picks:
        stays += f"""<a class="stay reveal" href="{href('tents')}#{t[0]}">
  {img(image, T(t[2], t[3]), sizes="(min-width:1100px) 33vw, (min-width:700px) 50vw, 100vw")}
  <div class="stay__body"><p class="eyebrow">{guests_label(t[4])}</p>
  <h3 class="h3">{T(t[2], t[3])}</h3>
  <div class="stay__price"><span>{T('From', 'ابتداءً من')}</span><b>${t[1]}</b></div></div>
</a>"""
    panels = [
        ("majlis-guests", T("Bedouin dinner", "العشاء البدوي"), T("Slow-cooked feasts served in the warmth of our red majlis, the way families here have always gathered.", "ولائم مطهوّة على مهل تُقدَّم في دفء مجلسنا الأحمر، كما اعتادت العائلات هنا أن تجتمع.")),
        ("dabke", T("Live music & dabke", "موسيقى حيّة ودبكة"), T("Drums, oud and the swirl of the dabke line. Guests rarely stay in their seats for long.", "طبول وعود وحلقة دبكة لا تهدأ. نادرًا ما يبقى الضيوف في مقاعدهم طويلًا.")),
        ("campfire-guests", T("Campfire nights", "سهرات حول النار"), T("When the mountain lights up, everyone finds a place around the fire.", "حين يضيء الجبل، يجد الجميع مكانًا حول النار.")),
        ("petra-treasury", T("Petra, five minutes away", "البترا على بعد دقائق"), T("Our shuttle drops you at the gate. Or take the quiet back trail from Little Petra up to the Monastery.", "حافلتنا توصلك إلى البوابة، أو اسلك الدرب الخلفي الهادئ من البترا الصغيرة صعودًا إلى الدير.")),
        ("coffee", T("The coffee ritual", "طقس القهوة"), T("Cardamom coffee poured from a brass dallah: the first welcome of every stay.", "قهوة بالهيل تُصبّ من دلّة نحاسية: أول ترحيب في كل إقامة.")),
    ]
    panel_html = "".join(f"""<article class="panel">
  <div class="frame">{img(im, t, sizes="(min-width:900px) 520px, 78vw")}</div>
  <div class="panel__text"><span class="panel__n">0{i + 1}</span><h3 class="h3">{t}</h3><p>{d}</p></div>
</article>""" for i, (im, t, d) in enumerate(panels))
    quotes = [
        (T("More special experience than the ugly hotels in the town.", "تجربة أكثر تميّزًا بكثير من فنادق المدينة."), "Ugur O."),
        (T("Beautifully designed with great lighting.", "مصمَّم بجمال وإضاءة رائعة."), T("Hannah, Germany", "هانا، ألمانيا")),
        (T("It was the best value taxi of our trip.", "كانت أفضل خدمة نقل من حيث القيمة في رحلتنا كلها."), "Richard Evans"),
    ]
    q = "".join(f'<figure class="quote"><blockquote>{a}</blockquote><figcaption>{b}</figcaption></figure>' for a, b in quotes)
    return f"""
<section class="hero">
  <div class="hero__media">{img('night-firepit', T('The camp at night, beneath the illuminated mountain', 'المخيم ليلًا تحت الجبل المضاء'), eager=True)}</div>
  <canvas class="stars" aria-hidden="true"></canvas>
  <div class="hero__content wrap">
    <p class="eyebrow" data-hero-fade>{T('Little Petra · Jordan', 'البترا الصغيرة · الأردن')}</p>
    <h1 class="h-display" data-hero-title style="margin-top:1.4rem">{T('A Mountain<br>of Lights', 'جبلٌ<br>من الأنوار')}</h1>
    <p class="lead" data-hero-fade>{T('A family-run Bedouin camp tucked into the sandstone of Little Petra, five minutes from Petra. Sleep beneath the stars, wake to the silence of the desert.', 'مخيم بدوي عائلي بين صخور البترا الصغيرة الرملية، على بعد خمس دقائق من البترا. نَم تحت النجوم واستيقظ على سكون الصحراء.')}</p>
    <div class="hero__cta" data-hero-fade>
      <a class="btn" href="{href('book')}"><span>{T('Book your stay', 'احجز إقامتك')}</span>{ARROW}</a>
      <a class="btn btn--ghost" href="{href('tents')}"><span>{T('Explore the tents', 'اكتشف الخيام')}</span></a>
    </div>
  </div>
  <div class="hero__meta" data-hero-fade><b>4.9</b>{T('TripAdvisor · 795 reviews', 'تريب أدفايزر · 795 تقييمًا')}</div>
  <div class="scroll-cue" aria-hidden="true"></div>
</section>

<main id="main">
<section class="section">
  <div class="wrap center">
    <p class="eyebrow reveal">{T('Ahlan wa sahlan', 'أهلًا وسهلًا')}</p>
    <p class="manifesto" data-scrub style="margin-top:2.5rem">{T('For over twenty years our family has welcomed travellers to this hidden valley. <em>Over a cup of tea</em>, by the fire, under a sky so full of stars it feels close enough to touch.', 'منذ أكثر من عشرين عامًا تستقبل عائلتنا المسافرين في هذا الوادي الخفي. <em>على فنجان شاي</em>، بجانب النار، تحت سماء مليئة بالنجوم حتى تكاد تلمسها.')}</p>
    <div class="rule reveal" style="margin-top:4rem"></div>
  </div>
</section>

<section class="daynight" aria-label="{T('From day to night at the camp', 'من النهار إلى الليل في المخيم')}">
  <div class="daynight__img daynight__img--day">{img('aerial-day', T('The camp by day among the sandstone hills', 'المخيم نهارًا بين التلال الرملية'))}</div>
  <div class="daynight__img daynight__img--night">{img('aerial-night', T('The camp at night with the fire circle glowing', 'المخيم ليلًا ودائرة النار متوهجة'))}</div>
  <canvas class="stars" aria-hidden="true"></canvas>
  <div class="daynight__text">
    <div class="daynight__a"><p class="eyebrow">{T('By day', 'نهارًا')}</p><h2 class="h2" style="margin-top:1rem">{T('Golden rock, <em>endless quiet</em>', 'صخر ذهبي <em>وسكون لا ينتهي</em>')}</h2><p>{T('Hike the canyons, ride out to Petra, rest in the shade of the pines.', 'تجوّل في الأودية، انطلق إلى البترا، واسترح في ظلال الصنوبر.')}</p></div>
    <div class="daynight__b"><p class="eyebrow">{T('By night', 'ليلًا')}</p><h2 class="h2" style="margin-top:1rem">{T('The mountain <em>comes alive</em>', 'الجبل <em>ينبض بالحياة</em>')}</h2><p>{T('Hundreds of lights, a crackling fire, music drifting through the valley.', 'مئات الأضواء، نار تتّقد، وموسيقى تسري في الوادي.')}</p></div>
  </div>
  <div class="daynight__clock" aria-hidden="true"><span>{T('Day', 'نهار')}</span><i></i><span>{T('Night', 'ليل')}</span></div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid-2">
      <div><p class="eyebrow reveal">{T('Stay', 'الإقامة')}</p><h2 class="h2" data-split style="margin-top:1.2rem">{T('Tents with the comfort of <em>a fine hotel</em>', 'خيام براحة <em>الفنادق الراقية</em>')}</h2></div>
      <div class="stack"><p class="lead reveal">{T('From cosy singles to spacious family tents, each one is a quiet retreat after a day in Petra. Choose shared or private bathrooms.', 'من الخيام المفردة الدافئة إلى الخيام العائلية الواسعة، كل خيمة ملاذ هادئ بعد يوم في البترا. اختر بين الحمّام المشترك أو الخاص.')}</p>
      <a class="link-line reveal" href="{href('tents')}">{T('All tents & rates', 'كل الخيام والأسعار')} {ARROW}</a></div>
    </div>
    <div class="stays">{stays}</div>
  </div>
</section>

<section class="hscroll section--stone" aria-label="{T('Experiences', 'التجارب')}">
  <div class="wrap hscroll__head"><p class="eyebrow">{T('Experiences', 'التجارب')}</p><h2 class="h2" style="margin-top:1.2rem;max-width:14em">{T('Evenings you will <em>talk about for years</em>', 'أمسيات <em>ستحكي عنها لسنوات</em>')}</h2></div>
  <div class="hscroll__track">{panel_html}
    <article class="panel" style="display:grid;place-items:center;align-self:center">
      <a class="btn btn--ghost" href="{href('experiences')}"><span>{T('All experiences', 'كل التجارب')}</span>{ARROW}</a>
    </article>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="grid-2 grid-2--wide-img">
      <div class="frame-duo">
        <div class="frame frame--tall img-reveal">{img('old-cave', T('The Old Cave restaurant entrance', 'مدخل مطعم الكهف القديم'), sizes="(min-width:900px) 50vw, 100vw")}</div>
        <div class="frame frame--sq img-reveal">{img('buffet', T('Fresh fruit at the breakfast buffet', 'فواكه طازجة في بوفيه الإفطار'), sizes="30vw")}</div>
      </div>
      <div class="stack">
        <p class="eyebrow reveal">{T('Dining', 'المطعم')}</p>
        <h2 class="h2" data-split>{T('Dinner inside <em>the Old Cave</em>', 'عشاء داخل <em>الكهف القديم</em>')}</h2>
        <p class="lead reveal">{T('Our restaurant is carved into the rock itself. Start the day with a generous breakfast buffet and end it with a Bedouin feast by candlelight.', 'مطعمنا منحوت في الصخر نفسه. ابدأ يومك ببوفيه إفطار سخي واختمه بوليمة بدوية على ضوء الشموع.')}</p>
        <a class="link-line reveal" href="{href('dining')}">{T('Discover the dining', 'اكتشف المطعم')} {ARROW}</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="eyebrow reveal">{T('Loved by travellers', 'محبوب لدى المسافرين')}</p>
    <h2 class="h2" data-split style="margin-top:1.2rem;max-width:14em">{T('Thousands of guests, <em>one word: hospitality</em>', 'آلاف الضيوف، <em>وكلمة واحدة: الكرم</em>')}</h2>
    <div class="stats">
      <div class="stat reveal"><b data-count="4.9">4.9</b><span>{T('TripAdvisor · Travellers’ Choice', 'تريب أدفايزر · اختيار المسافرين')}</span></div>
      <div class="stat reveal"><b data-count="9.4">9.4</b><span>{T('Booking.com · 616 reviews', 'بوكينج · 616 تقييمًا')}</span></div>
      <div class="stat reveal"><b data-count="4.6">4.6</b><span>{T('Google · 938 reviews', 'جوجل · 938 تقييمًا')}</span></div>
      <div class="stat reveal"><b data-count="20" data-suffix="+">20+</b><span>{T('Years of family welcome', 'عامًا من الضيافة العائلية')}</span></div>
    </div>
  </div>
  <div class="marquee" style="margin-top:5rem"><div class="marquee__track">{q}{q}{q}{q}</div></div>
</section>

<section class="section section--stone">
  <div class="wrap grid-2">
    <div class="stack">
      <p class="eyebrow reveal">{T('Location', 'الموقع')}</p>
      <h2 class="h2" data-split>{T('Minutes from Petra, <em>a world apart</em>', 'دقائق من البترا، <em>وعالم مختلف</em>')}</h2>
      <p class="lead reveal">{T('Hidden in Al-Beida, just 1.4 km from Little Petra and about 5 km from the Petra Visitor Centre. Close to everything, far from the noise.', 'في منطقة البيضاء، على بعد 1.4 كم فقط من البترا الصغيرة ونحو 5 كم من مركز زوار البترا. قريب من كل شيء، بعيد عن الضجيج.')}</p>
      <a class="link-line reveal" href="{href('location')}">{T('How to find us', 'كيف تصل إلينا')} {ARROW}</a>
    </div>
    <div class="frame frame--wide img-reveal">{img('petra-treasury', T('The Treasury at Petra seen from the Siq', 'الخزنة في البترا من السيق'), sizes="(min-width:900px) 50vw, 100vw")}</div>
  </div>
</section>
{cta()}
</main>"""


def page_tents():
    rows = ""
    for i, (key, price, en, ar, guests, bath, extra) in enumerate(TENTS):
        g = T(f"{guests} guest" + ("s" if guests > 1 else ""), {1: "ضيف واحد", 2: "ضيفان", 4: "4 ضيوف"}[guests])
        rows += f"""<div class="rate" id="{key}">
  <span class="rate__n">0{i + 1}</span>
  <h3>{T(en, ar)}</h3>
  <ul><li>{g}</li><li>{T(*bath)}</li><li>{T(*extra)}</li><li>{T('Breakfast available', 'الإفطار متاح')}</li></ul>
  <div class="rate__price"><small>{T('From / night', 'ابتداءً من / الليلة')}</small><b><sup>$</sup>{price}</b>
  <div><a class="link-line" href="{href('book', '?tent=' + key)}">{T('Request', 'اطلب')} {ARROW}</a></div></div>
</div>"""
    feats = [
        ("clock", T("Check-in 2–7 PM", "الوصول 2–7 مساءً"), T("Check-out by 10 AM. Arriving later? Message us and we will wait up.", "المغادرة حتى 10 صباحًا. ستصل متأخرًا؟ راسلنا وسننتظرك.")),
        ("paw", T("Pets welcome", "الحيوانات الأليفة مرحّب بها"), T("Bring your companion along, free of charge.", "اصطحب رفيقك معك مجانًا.")),
        ("bus", T("Shuttle to Petra", "حافلة إلى البترا"), T("Regular shuttle between the camp and the Petra gate.", "حافلة منتظمة بين المخيم وبوابة البترا.")),
        ("fire", T("Campfire every night", "نار كل ليلة"), T("Tea, music and stories around the fire after dinner.", "شاي وموسيقى وحكايات حول النار بعد العشاء.")),
        ("smoke", T("Shisha lounge", "ركن الأرجيلة"), T("Unwind in the outdoor seating under the lit mountain.", "استرخِ في الجلسات الخارجية تحت الجبل المضاء.")),
        ("plane", T("Airport transfers", "التوصيل من المطار"), T("Private transfers from Amman or Aqaba on request (paid).", "توصيل خاص من عمّان أو العقبة عند الطلب (مدفوع).")),
    ]
    feat_html = "".join(f'<div class="feature reveal">{ICONS[ic]}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in feats)
    return f"""{page_hero('tents-black', T('Tents & rates', 'الخيام والأسعار'), T('Your own tent <em>in the valley</em>', 'خيمتك الخاصة <em>في الوادي</em>'), T('Traditional black-and-white Bedouin tents, crisp linen and warm blankets for cool desert nights.', 'خيام بدوية تقليدية بالأبيض والأسود، وأغطية ناعمة وبطانيات دافئة لليالي الصحراء الباردة.'), T('Black and white striped Bedouin tents', 'خيام بدوية مخططة بالأبيض والأسود'))}
<main id="main">
<section class="section">
  <div class="wrap grid-2">
    <div class="frame frame--tall img-reveal">{img('room-twin', T('Twin beds inside a tent', 'سريران داخل خيمة'), sizes="(min-width:900px) 50vw, 100vw")}</div>
    <div class="stack">
      <p class="eyebrow reveal">{T('Inside', 'من الداخل')}</p>
      <h2 class="h2" data-split>{T('Simple luxury, <em>desert calm</em>', 'فخامة بسيطة <em>وهدوء الصحراء</em>')}</h2>
      <p class="lead reveal">{T('Every tent is cleaned daily and dressed with fresh white linen. Choose a tent with a shared bathroom, or step up to a deluxe tent with its own private bathroom.', 'تُنظَّف كل خيمة يوميًا وتُفرش بأغطية بيضاء نظيفة. اختر خيمة بحمّام مشترك، أو ارتقِ إلى خيمة ديلوكس بحمّام خاص.')}</p>
      <div class="frame frame--wide img-reveal" style="margin-top:2.5rem">{img('tents-white', T('White tents among the rocks', 'خيام بيضاء بين الصخور'), sizes="(min-width:900px) 45vw, 100vw")}</div>
    </div>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <p class="eyebrow reveal">{T('Rates', 'الأسعار')}</p>
    <h2 class="h2" data-split style="margin-top:1.2rem">{T('Choose your tent', 'اختر خيمتك')}</h2>
    <p class="lead reveal" style="margin-top:1.2rem">{T('Best rate when you book direct. Send a request and we will confirm availability and your final price personally.', 'أفضل سعر عند الحجز المباشر. أرسل طلبك وسنؤكّد التوفر والسعر النهائي شخصيًا.')}</p>
    <div class="rates">{rows}</div>
    <p class="note">◆ {T('Indicative rates per tent per night for two guests (single tent: one guest), before 7% tax. Your final price is confirmed by email.', 'أسعار تقريبية لكل خيمة لليلة واحدة لشخصين (الخيمة المفردة لشخص واحد)، قبل ضريبة 7%. يُؤكَّد السعر النهائي عبر البريد الإلكتروني.')}</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="eyebrow reveal">{T('Good to know', 'معلومات مفيدة')}</p>
    <h2 class="h2" data-split style="margin-top:1.2rem">{T('Every stay includes', 'كل إقامة تشمل')}</h2>
    <div class="features">{feat_html}</div>
  </div>
</section>
{cta('aerial-night')}
</main>"""


def page_experiences():
    stories = [
        ("majlis-guests", T("Bedouin-themed dinner", "عشاء على الطريقة البدوية"),
         T("Gather in the great red majlis for a feast of traditional dishes, shared at low tables by the fire. It is the heart of every evening at the camp.", "اجتمع في المجلس الأحمر الكبير على وليمة من الأطباق التقليدية تُشارَك على الطاولات المنخفضة بجانب النار. إنها قلب كل أمسية في المخيم."),
         [T("Served nightly", "يُقدَّم كل ليلة"), T("Vegetarian options", "خيارات نباتية"), T("Add it to your booking", "أضِفه إلى حجزك")]),
        ("dabke", T("Live music & dabke", "موسيقى حيّة ودبكة"),
         T("Our troupe brings the sound of the desert to life with drums, oud and the traditional dabke. Join the line: everyone is invited.", "تُحيي فرقتنا صوت الصحراء بالطبول والعود والدبكة التقليدية. انضم إلى الحلقة، فالجميع مدعوّون."),
         [T("On selected evenings", "في أمسيات مختارة"), T("Traditional dress and songs", "أزياء وأغانٍ تراثية")]),
        ("campfire-guests", T("Campfire under the stars", "نار تحت النجوم"),
         T("As the mountain lights up, the fire circle fills with travellers from every corner of the world, sharing tea and stories late into the night.", "حين يضيء الجبل، تمتلئ دائرة النار بمسافرين من كل أنحاء العالم يتشاركون الشاي والحكايات حتى ساعات الليل."),
         [T("Every night", "كل ليلة"), T("Sweet Bedouin tea", "شاي بدوي محلّى")]),
        ("aerial-day", T("Hiking & the Monastery back trail", "المشي ودرب الدير الخلفي"),
         T("Skip the crowds and walk the quiet back route from Little Petra up to the Monastery. We arrange guided walking and hiking tours through the surrounding canyons.", "تجنّب الزحام واسلك الطريق الخلفي الهادئ من البترا الصغيرة صعودًا إلى الدير. ننظّم جولات مشي ورحلات استكشاف بصحبة مرشد في الأودية المحيطة."),
         [T("Guided walking tours", "جولات مشي بصحبة مرشد"), T("Horse riding", "ركوب الخيل"), T("Ask us for the best route", "اسألنا عن أفضل مسار")]),
    ]
    st = ""
    for i, (im, t, d, items) in enumerate(stories):
        li = "".join(f"<li>{x}</li>" for x in items)
        st += f"""<div class="story{' story--flip' if i % 2 else ''}">
  <div class="frame frame--wide img-reveal">{img(im, t, sizes="(min-width:900px) 55vw, 100vw")}</div>
  <div class="stack"><span class="num reveal">0{i + 1}</span><h2 class="h2" data-split>{t}</h2><p class="lead reveal">{d}</p><ul class="reveal">{li}</ul></div>
</div>"""
    more = [
        ("pot", T("Cooking class", "دروس الطبخ"), T("Learn to prepare classic Jordanian dishes with our kitchen team.", "تعلّم تحضير الأطباق الأردنية الكلاسيكية مع فريق مطبخنا.")),
        ("horse", T("Horse riding", "ركوب الخيل"), T("Ride through the sandstone valleys around Little Petra.", "تجوّل على ظهر الخيل في الأودية الرملية حول البترا الصغيرة.")),
        ("bus", T("Shuttle to Petra", "حافلة إلى البترا"), T("Easy rides between the camp and the Petra gate.", "تنقّل سهل بين المخيم وبوابة البترا.")),
        ("smoke", T("Shisha area", "ركن الأرجيلة"), T("Relax in the outdoor lounge under the illuminated mountain.", "استرخِ في الجلسة الخارجية تحت الجبل المضاء.")),
        ("plane", T("Airport transfer", "التوصيل من المطار"), T("Private transfers from Amman or Aqaba (paid).", "توصيل خاص من عمّان أو العقبة (مدفوع).")),
        ("car", T("Car rental", "تأجير السيارات"), T("Explore Wadi Rum, the Dead Sea and beyond at your own pace.", "استكشف وادي رم والبحر الميت وغيرها على راحتك.")),
    ]
    more_html = "".join(f'<div class="feature reveal">{ICONS[ic]}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in more)
    return f"""{page_hero('campfire-guests', T('Experiences', 'التجارب'), T('The desert, <em>lived fully</em>', 'الصحراء <em>كما يجب أن تُعاش</em>'), T('From the Monastery trail at sunrise to music by the fire at midnight.', 'من درب الدير عند الشروق إلى الموسيقى حول النار عند منتصف الليل.'), T('Guests gathered around the campfire at night', 'ضيوف حول النار ليلًا'))}
<main id="main">
<section class="section"><div class="wrap">{st}</div></section>
<section class="section section--stone">
  <div class="wrap">
    <p class="eyebrow reveal">{T('And more', 'والمزيد')}</p>
    <h2 class="h2" data-split style="margin-top:1.2rem">{T('Everything arranged <em>for you</em>', 'كل شيء مُرتَّب <em>من أجلك</em>')}</h2>
    <div class="features">{more_html}</div>
  </div>
</section>
{cta()}
</main>"""


def page_dining():
    return f"""{page_hero('old-cave', T('Dining', 'المطعم'), T('Flavours of the desert, <em>served in stone</em>', 'نكهات الصحراء <em>في قلب الصخر</em>'), T('The Old Cave restaurant, a generous breakfast buffet and Bedouin feasts by the fire.', 'مطعم الكهف القديم، وبوفيه إفطار سخي، وولائم بدوية بجانب النار.'), T('The Old Cave restaurant built into the rock', 'مطعم الكهف القديم المبني في الصخر'))}
<main id="main">
<section class="section">
  <div class="wrap">
    <div class="story">
      <div class="frame frame--tall img-reveal">{img('old-cave', T('The Old Cave restaurant', 'مطعم الكهف القديم'), sizes="(min-width:900px) 55vw, 100vw")}</div>
      <div class="stack"><span class="num reveal">01</span><h2 class="h2" data-split>{T('The Old Cave restaurant', 'مطعم الكهف القديم')}</h2>
        <p class="lead reveal">{T('Behind a Nabataean-style arch, our restaurant opens into the rock of the mountain. Cool by day, glowing with lanterns at night: a dining room you will not find anywhere else.', 'خلف قوس على الطراز النبطي، ينفتح مطعمنا داخل صخر الجبل. بارد نهارًا ومتوهّج بالفوانيس ليلًا: قاعة طعام لن تجد مثلها في أي مكان آخر.')}</p>
        <ul class="reveal"><li>{T('Traditional Jordanian dishes', 'أطباق أردنية تقليدية')}</li><li>{T('Open to guests and visitors', 'مفتوح للنزلاء والزوار')}</li></ul></div>
    </div>
    <div class="story story--flip">
      <div class="frame frame--wide img-reveal">{img('buffet', T('Fresh fruit display at breakfast', 'تشكيلة فواكه طازجة على الإفطار'), sizes="(min-width:900px) 55vw, 100vw")}</div>
      <div class="stack"><span class="num reveal">02</span><h2 class="h2" data-split>{T('Breakfast buffet', 'بوفيه الإفطار')}</h2>
        <p class="lead reveal">{T('Fresh fruit, warm bread, local cheeses, za’atar and olive oil. Fuel up before the long walk through Petra.', 'فواكه طازجة وخبز ساخن وأجبان محلية وزعتر وزيت زيتون. تزوّد بالطاقة قبل المشي الطويل في البترا.')}</p></div>
    </div>
    <div class="story">
      <div class="frame frame--wide img-reveal">{img('majlis', T('The red Bedouin majlis with fireplace', 'المجلس البدوي الأحمر مع المدفأة'), sizes="(min-width:900px) 55vw, 100vw")}</div>
      <div class="stack"><span class="num reveal">03</span><h2 class="h2" data-split>{T('Bedouin dinner in the majlis', 'عشاء بدوي في المجلس')}</h2>
        <p class="lead reveal">{T('Low cushions, sheepskin throws and a crackling fireplace. Dinner here is slow, shared and full of laughter.', 'وسائد منخفضة وفراء دافئ ومدفأة تتّقد. العشاء هنا هادئ، مشترك، ومليء بالضحكات.')}</p></div>
    </div>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap grid-2">
    <div class="frame frame--sq img-reveal">{img('coffee', T('Brass coffee pots on a carved table', 'دلال قهوة نحاسية على طاولة'), sizes="(min-width:900px) 50vw, 100vw")}</div>
    <div class="stack">
      <p class="eyebrow reveal">{T('Tradition', 'تقاليد')}</p>
      <h2 class="h2" data-split>{T('The first cup is <em>for the guest</em>', 'الفنجان الأول <em>للضيف</em>')}</h2>
      <p class="lead reveal">{T('In Bedouin custom, coffee is a promise of welcome. Ours is roasted with cardamom and poured from a brass dallah, the moment you arrive.', 'في العادات البدوية، القهوة وعدٌ بالترحيب. قهوتنا محمّصة بالهيل وتُصبّ من دلّة نحاسية لحظة وصولك.')}</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap grid-2">
    <div class="stack">
      <p class="eyebrow reveal">{T('Al fresco', 'في الهواء الطلق')}</p>
      <h2 class="h2" data-split>{T('Lunch in <em>the garden</em>', 'غداء في <em>الحديقة</em>')}</h2>
      <p class="lead reveal">{T('Mosaic tables in the shade of the trees, framed by the sandstone cliffs.', 'طاولات فسيفساء في ظل الأشجار، تحيط بها المنحدرات الرملية.')}</p>
    </div>
    <div class="frame frame--wide img-reveal">{img('garden-mosaic', T('Mosaic tables in the shaded garden', 'طاولات فسيفساء في الحديقة'), sizes="(min-width:900px) 50vw, 100vw")}</div>
  </div>
</section>
{cta('majlis-guests')}
</main>"""


GALLERY = [
    ("aerial-night", "camp", ("The camp at night from above", "المخيم ليلًا من الأعلى")),
    ("night-firepit", "camp", ("The illuminated mountain", "الجبل المضاء")),
    ("tents-black", "tents", ("Bedouin tents", "الخيام البدوية")),
    ("majlis", "dining", ("The red majlis", "المجلس الأحمر")),
    ("campfire-guests", "experiences", ("Around the fire", "حول النار")),
    ("old-cave", "dining", ("The Old Cave restaurant", "مطعم الكهف القديم")),
    ("room-twin", "tents", ("Inside a tent", "داخل الخيمة")),
    ("dabke", "experiences", ("Live music & dabke", "موسيقى ودبكة")),
    ("aerial-day", "camp", ("The camp by day", "المخيم نهارًا")),
    ("coffee", "dining", ("Bedouin coffee", "القهوة البدوية")),
    ("moonlit-path", "camp", ("The moonlit path", "الممر تحت ضوء القمر")),
    ("tents-white", "tents", ("Tents among the rocks", "خيام بين الصخور")),
    ("majlis-guests", "dining experiences", ("Dinner in the majlis", "عشاء في المجلس")),
    ("petra-treasury", "petra", ("The Treasury, Petra", "الخزنة، البترا")),
    ("seating-red", "camp", ("Outdoor lounge", "الجلسة الخارجية")),
    ("buffet", "dining", ("Breakfast buffet", "بوفيه الإفطار")),
    ("garden-mosaic", "camp dining", ("The garden", "الحديقة")),
    ("seating-pines", "camp", ("Under the pines", "تحت أشجار الصنوبر")),
]


def page_gallery():
    p = P()
    items = "".join(
        f'<a href="{p}assets/img/{im}-1600.webp" data-cat="{cat}" data-caption="{escape(T(*cap))}">'
        f'{img(im, T(*cap), sizes="(min-width:1000px) 33vw, (min-width:640px) 50vw, 100vw")}<span>{T(*cap)}</span></a>'
        for im, cat, cap in GALLERY)
    filters = [("all", T("All", "الكل")), ("camp", T("The camp", "المخيم")), ("tents", T("Tents", "الخيام")),
               ("dining", T("Dining", "المطعم")), ("experiences", T("Experiences", "التجارب")), ("petra", T("Petra", "البترا"))]
    fb = "".join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in filters)
    return f"""{page_hero('aerial-night', T('Gallery', 'المعرض'), T('Moments from <em>the valley</em>', 'لحظات من <em>الوادي</em>'), T('Golden afternoons, lantern-lit nights and everything in between.', 'عصريات ذهبية وليالٍ مضاءة بالفوانيس، وكل ما بينهما.'), T('The camp at night from above', 'المخيم ليلًا من الأعلى'))}
<main id="main">
<section class="section">
  <div class="wrap">
    <div class="filters reveal" role="group" aria-label="{T('Filter photos', 'تصفية الصور')}">{fb}</div>
    <div class="masonry">{items}</div>
    <p class="center muted reveal" style="margin-top:3rem">{T('Follow us on Instagram', 'تابعنا على إنستغرام')} · <a class="gold" href="{INSTAGRAM}" target="_blank" rel="noopener" dir="ltr">@little_petra_bedouin_camp</a></p>
  </div>
</section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="{T('Photo viewer', 'عارض الصور')}">
  <img src="" alt="">
  <button class="lb-close" type="button" aria-label="{T('Close', 'إغلاق')}">✕</button>
  <button class="lb-prev" type="button" aria-label="{T('Previous', 'السابق')}">‹</button>
  <button class="lb-next" type="button" aria-label="{T('Next', 'التالي')}">›</button>
  <p></p>
</div>
{cta()}
</main>"""


def page_location():
    dist = [
        (T("Little Petra (Siq al-Barid)", "البترا الصغيرة (سيق البارد)"), T("1.4 km", "1.4 كم")),
        (T("Petra Visitor Centre", "مركز زوار البترا"), T("≈ 5 km", "≈ 5 كم")),
        (T("Wadi Rum", "وادي رم"), T("≈ 2 hours", "≈ ساعتان")),
        (T("Aqaba", "العقبة"), T("≈ 2 hours", "≈ ساعتان")),
        (T("Amman / Queen Alia Airport", "عمّان / مطار الملكة علياء"), T("≈ 3 hours", "≈ 3 ساعات")),
    ]
    d = "".join(f"<li><span>{a}</span><b>{b}</b></li>" for a, b in dist)
    feats = [
        ("bus", T("Shuttle to Petra", "حافلة إلى البترا"), T("Our shuttle bus takes you to the Petra gate and back.", "حافلتنا تقلّك إلى بوابة البترا وتعيدك.")),
        ("plane", T("Airport transfer", "التوصيل من المطار"), T("Private, paid transfers from Amman or Aqaba. Add it to your booking request.", "توصيل خاص مدفوع من عمّان أو العقبة. أضِفه إلى طلب الحجز.")),
        ("car", T("Driving", "بالسيارة"), T("Follow the road from Wadi Musa towards Little Petra (Al-Beida). Free parking at the camp.", "اتبع الطريق من وادي موسى باتجاه البترا الصغيرة (البيضاء). موقف مجاني في المخيم.")),
    ]
    f = "".join(f'<div class="feature reveal">{ICONS[ic]}<h3>{t}</h3><p>{x}</p></div>' for ic, t, x in feats)
    return f"""{page_hero('petra-treasury', T('Location', 'الموقع'), T('Five minutes <em>from Petra</em>', 'خمس دقائق <em>من البترا</em>'), T('Al-Beida, Wadi Musa, Jordan: between Petra and Little Petra, among the sandstone hills.', 'البيضاء، وادي موسى، الأردن: بين البترا والبترا الصغيرة، وسط التلال الرملية.'), T('The Treasury at Petra', 'الخزنة في البترا'))}
<main id="main">
<section class="section">
  <div class="wrap grid-2">
    <div class="stack">
      <p class="eyebrow reveal">{T('Getting here', 'الوصول إلينا')}</p>
      <h2 class="h2" data-split>{T('Close to the wonders, <em>far from the crowds</em>', 'قريب من العجائب، <em>بعيد عن الزحام</em>')}</h2>
      <ul class="distances reveal">{d}</ul>
      <a class="btn reveal" style="margin-top:2rem" href="{MAPS}" target="_blank" rel="noopener"><span>{T('Open in Google Maps', 'افتح في خرائط جوجل')}</span>{ARROW}</a>
    </div>
    <div class="map reveal"><iframe src="{MAP_EMBED}" title="{T('Map of Little Petra Bedouin Camp', 'خريطة مخيم البترا الصغيرة البدوي')}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>
<section class="section section--stone">
  <div class="wrap">
    <div class="grid-2">
      <div class="frame frame--wide img-reveal">{img('aerial-day', T('The camp among the hills by day', 'المخيم بين التلال نهارًا'), sizes="(min-width:900px) 50vw, 100vw")}</div>
      <div class="stack">
        <p class="eyebrow reveal">{T('Insider tip', 'نصيحة من أهل المكان')}</p>
        <h2 class="h2" data-split>{T('The back door <em>to the Monastery</em>', 'الباب الخلفي <em>إلى الدير</em>')}</h2>
        <p class="lead reveal">{T('From the Little Petra side, a quiet trail climbs to the Monastery (Ad Deir), the most breathtaking monument in Petra. Ask us in the morning and we will point you the way.', 'من جهة البترا الصغيرة، يصعد درب هادئ إلى الدير، أروع معالم البترا. اسألنا في الصباح وسندلّك على الطريق.')}</p>
      </div>
    </div>
    <div class="features">{f}</div>
  </div>
</section>
{cta()}
</main>"""


def page_about():
    values = [
        ("star", T("Family-run", "إدارة عائلية"), T("The same family has welcomed guests here for more than twenty years.", "العائلة نفسها تستقبل الضيوف هنا منذ أكثر من عشرين عامًا.")),
        ("fire", T("Real hospitality", "ضيافة حقيقية"), T("Guests often write about Ahmad and the team by name. That is how we like it.", "كثيرًا ما يذكر الضيوف أحمد والفريق بالاسم في تقييماتهم، وهذا ما نحبه.")),
        ("hike", T("Rooted in the land", "جذور في الأرض"), T("We know every trail, every view and every quiet corner of these valleys.", "نعرف كل درب وكل إطلالة وكل زاوية هادئة في هذه الأودية.")),
    ]
    v = "".join(f'<div class="feature reveal">{ICONS[ic]}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in values)
    return f"""{page_hero('seating-pines', T('Our story', 'قصتنا'), T('Twenty years of <em>open doors</em>', 'عشرون عامًا من <em>الأبواب المفتوحة</em>'), T('A Bedouin family, a hidden valley, and a simple belief: every traveller is a guest of honour.', 'عائلة بدوية، ووادٍ خفي، وإيمان بسيط: كل مسافر ضيف شرف.'), T('Red Bedouin seating under the pines', 'جلسات بدوية حمراء تحت الصنوبر'))}
<main id="main">
<section class="section">
  <div class="wrap center">
    <p class="manifesto" data-scrub>{T('Long before there was a camp, there was a family that never let a traveller pass without <em>coffee, bread and a place by the fire.</em> We simply built tents around that tradition.', 'قبل أن يكون هناك مخيم، كانت هناك عائلة لا تدع مسافرًا يمرّ دون <em>قهوة وخبز ومكان بجانب النار.</em> كل ما فعلناه أننا بنينا الخيام حول هذا التقليد.')}</p>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap grid-2 grid-2--wide-img">
    <div class="frame-duo">
      <div class="frame frame--wide img-reveal">{img('majlis', T('The majlis with its fireplace', 'المجلس ومدفأته'), sizes="(min-width:900px) 55vw, 100vw")}</div>
      <div class="frame frame--sq img-reveal">{img('coffee', T('Bedouin coffee pots', 'دلال القهوة البدوية'), sizes="30vw")}</div>
    </div>
    <div class="stack">
      <p class="eyebrow reveal">{T('Who we are', 'من نحن')}</p>
      <h2 class="h2" data-split>{T('Hosts, guides, <em>storytellers</em>', 'مضيفون ومرشدون <em>ورواة حكايات</em>')}</h2>
      <p class="lead reveal">{T('Little Petra Bedouin Camp is run by a local family from Al-Beida. Our host Ahmad and the team will help you plan every day, from the first light on the Monastery trail to the last song by the fire.', 'يدير مخيم البترا الصغيرة البدوي عائلةٌ محلية من البيضاء. مضيفنا أحمد والفريق سيساعدونك في التخطيط لكل يوم، من أول ضوء على درب الدير إلى آخر أغنية حول النار.')}</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="eyebrow reveal">{T('What we believe', 'ما نؤمن به')}</p>
    <h2 class="h2" data-split style="margin-top:1.2rem">{T('The Bedouin way', 'على الطريقة البدوية')}</h2>
    <div class="features">{v}</div>
    <div class="stats">
      <div class="stat reveal"><b data-count="20" data-suffix="+">20+</b><span>{T('Years welcoming guests', 'عامًا في استقبال الضيوف')}</span></div>
      <div class="stat reveal"><b data-count="4.9">4.9</b><span>TripAdvisor</span></div>
      <div class="stat reveal"><b data-count="9.4">9.4</b><span>Booking.com</span></div>
      <div class="stat reveal"><b data-count="2300" data-suffix="+">2300+</b><span>{T('Guest reviews', 'تقييم من الضيوف')}</span></div>
    </div>
  </div>
</section>
{cta('aerial-night')}
</main>"""


def page_book():
    opts = "".join(
        f'<option value="{en} (from ${price})" data-key="{key}" data-price="{price}">{T(en, ar)} · {T(f"from ${price}", f"من {price}$")}</option>'
        for key, price, en, ar, *_ in TENTS)
    # Field names stay in English on both versions so the camp's emails are consistent.
    return f"""{page_hero('night-firepit', T('Reservations', 'الحجوزات'), T('Request <em>your stay</em>', 'اطلب <em>إقامتك</em>'), T('Tell us your dates and we will confirm availability and your best direct rate, usually within a few hours.', 'أخبرنا بمواعيدك وسنؤكّد التوفر وأفضل سعر مباشر، عادةً خلال ساعات قليلة.'), T('The camp at night beneath the lit mountain', 'المخيم ليلًا تحت الجبل المضاء'))}
<main id="main">
<section class="section">
  <div class="wrap book-layout">
    <div class="book-card">
      <form id="booking-form" class="form" action="https://formsubmit.co/{EMAIL}" method="POST" novalidate>
        <input type="hidden" name="_subject" value="New booking request · Little Petra Bedouin Camp">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="Site language" value="{'Arabic' if LANG == 'ar' else 'English'}">
        <input type="text" name="_honey" class="honey" tabindex="-1" autocomplete="off" aria-hidden="true">

        <div class="field"><label for="f-name">{T('Full name', 'الاسم الكامل')}</label><input id="f-name" name="Name" required autocomplete="name"></div>
        <div class="field"><label for="f-email">{T('Email', 'البريد الإلكتروني')}</label><input id="f-email" type="email" name="email" required autocomplete="email" dir="ltr"></div>
        <div class="field"><label for="f-wa">WhatsApp</label><input id="f-wa" type="tel" name="WhatsApp" required autocomplete="tel" placeholder="+49 151 2345 6789" dir="ltr" pattern="[+0-9 ()\\-]{{7,}}"></div>
        <div class="field"><label for="f-nat">{T('Nationality', 'الجنسية')}</label><input id="f-nat" name="Nationality" required autocomplete="country-name"></div>
        <div class="field"><label for="f-arr">{T('Arrival date', 'تاريخ الوصول')}</label><input id="f-arr" type="date" name="Arrival date" required></div>
        <div class="field"><label for="f-dep">{T('Departure date', 'تاريخ المغادرة')}</label><input id="f-dep" type="date" name="Departure date" required></div>
        <div class="field"><label for="f-ad">{T('Adults', 'البالغون')}</label><div class="stepper"><button type="button" data-step="-1" aria-label="−">−</button><input id="f-ad" type="number" name="Adults" value="2" min="1" max="20" required inputmode="numeric"><button type="button" data-step="1" aria-label="+">+</button></div></div>
        <div class="field"><label for="f-ch">{T('Children', 'الأطفال')}</label><div class="stepper"><button type="button" data-step="-1" aria-label="−">−</button><input id="f-ch" type="number" name="Children" value="0" min="0" max="20" required inputmode="numeric"><button type="button" data-step="1" aria-label="+">+</button></div></div>
        <div class="field full"><label for="f-tent">{T('Tent type', 'نوع الخيمة')}</label><select id="f-tent" name="Tent type" required><option value="">{T('Choose a tent…', 'اختر الخيمة…')}</option>{opts}</select></div>
        <fieldset class="field full"><legend>{T('Extras', 'إضافات')} <span class="opt">({T('optional', 'اختياري')})</span></legend>
          <div class="checks">
            <label class="check"><input type="checkbox" name="Bedouin dinner" value="Yes"><span><b>{T('Bedouin dinner', 'العشاء البدوي')}</b><small>{T('Traditional feast in the majlis', 'وليمة تقليدية في المجلس')}</small></span></label>
            <label class="check"><input type="checkbox" name="Airport transfer" value="Yes"><span><b>{T('Airport transfer', 'التوصيل من المطار')}</b><small>{T('From Amman or Aqaba (paid)', 'من عمّان أو العقبة (مدفوع)')}</small></span></label>
            <label class="check"><input type="checkbox" name="Tours" value="Yes"><span><b>{T('Tours', 'الجولات')}</b><small>{T('Hiking, horse riding, Petra', 'مشي، ركوب خيل، البترا')}</small></span></label>
          </div>
        </fieldset>
        <div class="field full"><label for="f-notes">{T('Notes', 'ملاحظات')} <span class="opt">({T('optional', 'اختياري')})</span></label><textarea id="f-notes" name="Notes" placeholder="{T('Arrival time, dietary needs, special occasions…', 'وقت الوصول، احتياجات غذائية، مناسبات خاصة…')}"></textarea></div>
        <div class="full form__foot">
          <p>{T('This is a booking request, not a payment. We will reply by email or WhatsApp to confirm.', 'هذا طلب حجز وليس دفعًا. سنرد عليك عبر البريد الإلكتروني أو واتساب للتأكيد.')}</p>
          <button class="btn" type="submit"><span>{T('Send request', 'أرسل الطلب')}</span>{ARROW}</button>
        </div>
        <p class="full form-error" hidden style="color:#e59a80;margin:0">{T('Sorry, the request could not be sent. Please try again or message us on WhatsApp.', 'عذرًا، تعذّر إرسال الطلب. حاول مرة أخرى أو راسلنا عبر واتساب.')} <a class="gold" href="https://wa.me/{WHATSAPP}" dir="ltr">{WA_DISPLAY}</a></p>
      </form>
      <div class="success" role="status">
        <svg viewBox="0 0 100 100"><path d="M50 4a46 46 0 1 1 0 92a46 46 0 1 1 0-92"/><path d="M30 52l14 14 27-30"/></svg>
        <h2 class="h2">{T('Shukran! <em>Request received</em>', 'شكرًا! <em>وصلنا طلبك</em>')}</h2>
        <p class="lead" style="margin:1.2rem auto 0">{T('We will confirm availability and your rate by email or WhatsApp very soon. The kettle is already on.', 'سنؤكّد التوفر والسعر عبر البريد الإلكتروني أو واتساب قريبًا جدًا. الشاي على النار.')}</p>
      </div>
    </div>
    <aside class="book-summary reveal">
      <h3>{T('Your request', 'طلبك')}</h3>
      <ul>
        <li><span>{T('Tent', 'الخيمة')}</span><b data-s="tent">—</b></li>
        <li><span>{T('Nights', 'الليالي')}</span><b data-s="nights">—</b></li>
        <li><span>{T('Guests (adults + children)', 'الضيوف (بالغون + أطفال)')}</span><b data-s="guests" dir="ltr">2 + 0</b></li>
        <li><span>{T('Estimate from', 'تقدير ابتداءً من')}</span><b data-s="from">—</b></li>
      </ul>
      <p class="small muted" style="margin-top:1.2rem">{T('Indicative, before 7% tax. Best rate when you book direct.', 'تقديري، قبل ضريبة 7%. أفضل سعر عند الحجز المباشر.')}</p>
      <p class="small muted">{T('Prefer to chat?', 'تفضّل المحادثة؟')} <a class="gold" href="https://wa.me/{WHATSAPP}" dir="ltr">WhatsApp {WA_DISPLAY}</a></p>
    </aside>
  </div>
</section>
</main>"""


def page_contact():
    faqs = [
        (T("What time is check-in and check-out?", "ما موعد تسجيل الوصول والمغادرة؟"), T("Check-in is from 2 PM to 7 PM and check-out is by 10 AM. Arriving later? Send us a WhatsApp and we will arrange it.", "تسجيل الوصول من 2 حتى 7 مساءً والمغادرة حتى 10 صباحًا. ستصل متأخرًا؟ راسلنا عبر واتساب وسنرتّب الأمر.")),
        (T("How do I get to Petra from the camp?", "كيف أصل إلى البترا من المخيم؟"), T("Petra's entrance is about 5 km away. Our shuttle bus runs between the camp and the gate, or ask us about the back trail to the Monastery from Little Petra.", "مدخل البترا على بعد نحو 5 كم. حافلتنا تعمل بين المخيم والبوابة، أو اسألنا عن الدرب الخلفي إلى الدير من البترا الصغيرة.")),
        (T("Are pets allowed?", "هل يُسمح بالحيوانات الأليفة؟"), T("Yes, pets are welcome free of charge.", "نعم، الحيوانات الأليفة مرحّب بها مجانًا.")),
        (T("Do tents have private bathrooms?", "هل تحتوي الخيام على حمّامات خاصة؟"), T("Our standard tents share clean bathroom facilities; deluxe and family tents come with a private bathroom.", "الخيام العادية تتشارك مرافق حمّامات نظيفة، أما خيام الديلوكس والعائلية فلها حمّام خاص.")),
        (T("Can you arrange airport transfers?", "هل يمكنكم ترتيب التوصيل من المطار؟"), T("Yes. We arrange private paid transfers from Amman and Aqaba, plus car rental. Tick the option on the booking form.", "نعم. نرتّب توصيلًا خاصًا مدفوعًا من عمّان والعقبة، إضافة إلى تأجير السيارات. اختر الخيار في نموذج الحجز.")),
    ]
    fq = "".join(f"<details class='reveal'><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    phones = "<br>".join(f'<a href="tel:{ph.replace(" ", "")}" dir="ltr">{ph}</a>' for ph in PHONES)
    return f"""{page_hero('moonlit-path', T('Contact', 'اتصل بنا'), T('We are <em>one message</em> away', 'نحن على بعد <em>رسالة واحدة</em>'), T('Questions, special requests or just want to say marhaba? Reach us any way you like.', 'أسئلة، طلبات خاصة، أو تريد أن تقول مرحبا فقط؟ تواصل معنا بالطريقة التي تناسبك.'), T('Lantern-lit path under the moon', 'ممر مضاء تحت القمر'))}
<main id="main">
<section class="section">
  <div class="wrap">
    <div class="contact-grid">
      <div class="contact-card reveal"><span class="eyebrow">WhatsApp</span><a href="https://wa.me/{WHATSAPP}" dir="ltr">{WA_DISPLAY}</a><span class="muted small">{T('Fastest reply', 'أسرع رد')}</span></div>
      <div class="contact-card reveal"><span class="eyebrow">{T('Email', 'البريد الإلكتروني')}</span><a href="mailto:{EMAIL}">{EMAIL}</a><span class="muted small">{T('Bookings and enquiries', 'الحجوزات والاستفسارات')}</span></div>
      <div class="contact-card reveal"><span class="eyebrow">{T('Phone', 'الهاتف')}</span><p>{phones}</p></div>
      <div class="contact-card reveal"><span class="eyebrow">{T('Find us', 'العنوان')}</span><p>{T('Al-Beida, Little Petra<br>Wadi Musa, Jordan', 'البيضاء، البترا الصغيرة<br>وادي موسى، الأردن')}</p><a class="link-line" href="{MAPS}" target="_blank" rel="noopener">{T('Google Maps', 'خرائط جوجل')} {ARROW}</a></div>
    </div>
    <div class="center" style="margin-top:3rem"><div class="socials" style="justify-content:center">
      <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a>
      <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a>
    </div></div>
  </div>
</section>
<section class="section section--sand">
  <div class="wrap" style="max-width:900px">
    <p class="eyebrow reveal">FAQ</p>
    <h2 class="h2" data-split style="margin:1.2rem 0 2rem">{T('Before you arrive', 'قبل أن تصل')}</h2>
    <div class="faq">{fq}</div>
  </div>
</section>
{cta('seating-red')}
</main>"""


META = {
    "index": (("Home", "الرئيسية"), ("A family-run luxury Bedouin camp in Little Petra, five minutes from Petra, Jordan. Tents, Bedouin dinners, live music and campfires under the stars.", "مخيم بدوي فاخر تديره عائلة في البترا الصغيرة على بعد خمس دقائق من البترا. خيام، عشاء بدوي، موسيقى حيّة وسهرات تحت النجوم.")),
    "tents": (("Tents & Rates", "الخيام والأسعار"), ("Single, double, deluxe, luxury and family tents near Petra. Best rate when you book direct.", "خيام مفردة ومزدوجة وديلوكس وفاخرة وعائلية قرب البترا. أفضل سعر عند الحجز المباشر.")),
    "experiences": (("Experiences", "التجارب"), ("Bedouin dinner, live music and dabke, campfires, hiking to the Monastery, horse riding and more.", "عشاء بدوي، موسيقى ودبكة، سهرات حول النار، المشي إلى الدير، ركوب الخيل والمزيد.")),
    "dining": (("Dining", "المطعم"), ("The Old Cave restaurant, breakfast buffet and Bedouin dinners at Little Petra.", "مطعم الكهف القديم وبوفيه الإفطار والعشاء البدوي في البترا الصغيرة.")),
    "gallery": (("Gallery", "المعرض"), ("Photos of Little Petra Bedouin Camp by day and by night.", "صور مخيم البترا الصغيرة البدوي نهارًا وليلًا.")),
    "location": (("Location", "الموقع"), ("Al-Beida, 1.4 km from Little Petra and about 5 km from Petra. How to get here.", "البيضاء، على بعد 1.4 كم من البترا الصغيرة ونحو 5 كم من البترا. كيف تصل إلينا.")),
    "about": (("Our Story", "قصتنا"), ("A Bedouin family welcoming travellers for more than twenty years.", "عائلة بدوية تستقبل المسافرين منذ أكثر من عشرين عامًا.")),
    "book": (("Book", "احجز"), ("Request your stay at Little Petra Bedouin Camp. Best rate when you book direct.", "اطلب إقامتك في مخيم البترا الصغيرة البدوي. أفضل سعر عند الحجز المباشر.")),
    "contact": (("Contact", "اتصل بنا"), ("WhatsApp, phone and email for Little Petra Bedouin Camp.", "واتساب وهاتف وبريد مخيم البترا الصغيرة البدوي.")),
}


def build():
    global LANG
    for LANG in ("en", "ar"):
        out_dir = ROOT if LANG == "en" else os.path.join(ROOT, "ar")
        os.makedirs(out_dir, exist_ok=True)
        for page in PAGES:
            title, desc = META[page]
            body = globals()[f"page_{page}"]()
            html = head(page, T(*title), T(*desc)) + (preloader() if page == "index" else "") + nav(page) + body + footer()
            with open(os.path.join(out_dir, f"{page}.html"), "w", encoding="utf-8") as f:
                f.write(html)
    print("built", len(PAGES) * 2, "pages")


if __name__ == "__main__":
    build()
