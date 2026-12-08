import json, os, sys

SITE = sys.argv[1]
TR = json.load(open(sys.argv[2], encoding='utf-8'))
# RUDY_V2=1 builds the design preview (photo hero, pick of the week, chalkboard menu)
V2 = os.environ.get('RUDY_V2') == '1'

CUP = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6v-4z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17"/><path d="M9 3c-.8 1 .8 2 0 3M13 3c-.8 1 .8 2 0 3"/></svg>'
LOGO = f'<span class="logo-mark">{CUP}</span><span class="logo-text"><b>Rudy</b><small>COFFEEROOM</small></span>'
IG = '<svg viewBox="0 0 24 24"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM12 2c-2.7 0-3 0-4.1.1C4.3 2.2 2.2 4.3 2.1 7.9 2 9 2 9.3 2 12s0 3 .1 4.1c.1 3.6 2.2 5.7 5.8 5.8 1.1.1 1.4.1 4.1.1s3 0 4.1-.1c3.6-.1 5.7-2.2 5.8-5.8.1-1.1.1-1.4.1-4.1s0-3-.1-4.1c-.1-3.6-2.2-5.7-5.8-5.8C15 2 14.7 2 12 2zm0 1.8c2.7 0 3 0 4 .1 2.6.1 3.9 1.4 4 4 .1 1 .1 1.3.1 4s0 3-.1 4c-.1 2.6-1.4 3.9-4 4-1 .1-1.3.1-4 .1s-3 0-4-.1c-2.6-.1-3.9-1.4-4-4-.1-1-.1-1.3-.1-4s0-3 .1-4c.1-2.6 1.4-3.9 4-4 1-.1 1.3-.1 4-.1z"/></svg>'
TT = '<svg viewBox="0 0 24 24"><path d="M16.6 2h-3.3v13.4a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9.2a6.3 6.3 0 1 0 5.3 6.2V8.6a8 8 0 0 0 4.7 1.5V6.8a4.7 4.7 0 0 1-4.7-4.8z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
IGURL = 'https://www.instagram.com/rudy_cofferoom/'
TTURL = 'https://www.tiktok.com/@rudy_cofferoom'
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=Rudy+Coffeeroom+Strada+Gheorghe+Asachi+69%2F1+Chisinau'

RO = {'contact.address': 'str. Gheorghe Asachi 69/1, Chișinău, MD-2028'}
def t(key, ro, tag='span', attrs=''):
    RO[key] = ro
    a = f' {attrs}' if attrs else ''
    return f'<{tag}{a} data-i18n="{key}">{ro}</{tag}>'
def k(key, ro):
    RO[key] = ro
    return ro
def img(src, altkey, alt, cls='', lazy=True):
    RO[altkey] = alt
    c = f' class="{cls}"' if cls else ''
    l = ' loading="lazy"' if lazy else ''
    return f'<img{c} src="img/{src}" data-i18n-alt="{altkey}" alt="{alt}"{l}>'

VER = '18'
TEL = 'tel:+37368011919'
PHONE_TXT = '0680 11 919'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
MENU_IC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6v-4z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17"/></svg>'
NAVI_IC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l18-8-8 18-2-8-8-2z"/></svg>'

# Opening hours — single source of truth (also mirrored in site.js for the open-now status)
HOURS = [('contact.weekdays', 'Luni – Vineri', '07:00 – 19:00', '1-5'),
         ('contact.weekend', 'Sâmbătă – Duminică', '08:00 – 17:00', '6-0')]

HOURS_JSON = json.dumps({'1': [420, 1140], '2': [420, 1140], '3': [420, 1140], '4': [420, 1140], '5': [420, 1140], '6': [480, 1020], '0': [480, 1020]})

NAV = [('home', 'index.html', 'Acasă'), ('menu', 'meniu.html', 'Meniu'), ('about', 'despre.html', 'Despre noi'), ('contact', 'contact.html', 'Contact')]

def status_pill(extra=''):
    return f'<p class="open-status{extra}" aria-live="polite"><span class="dot"></span><span class="txt"></span></p>'

def hours_table():
    rows = ''.join(f'<tr data-days="{d}">{t(key, ro, "td")}<td>{tm}</td></tr>' for key, ro, tm, d in HOURS)
    return f'<table class="hours">{rows}</table>'

def header(page):
    links = ''.join(
        f'<a href="{href}" data-i18n="nav.{key}"' + (' aria-current="page"' if key == page else '') + f'>{k("nav." + key, ro)}</a>'
        for key, href, ro in NAV)
    return f'''<header class="site">
  <div class="wrap nav">
    <a href="index.html" class="logo" aria-label="Rudy Coffeeroom">{LOGO}</a>
    <nav class="nav-links" id="navLinks" data-i18n-aria="nav.main" aria-label="{k('nav.main', 'Navigare principală')}">{links}</nav>
    <div class="nav-right">
      <div class="lang" role="group" data-i18n-aria="nav.lang" aria-label="{k('nav.lang', 'Limba')}">
        <button type="button" data-lang="ro">RO</button><button type="button" data-lang="ru">RU</button><button type="button" data-lang="en">EN</button>
      </div>
    </div>
  </div>
</header>'''

def action_bar(page):
    # mobile-only bottom bar: one tap to menu / directions / call (not on Contact, which has these as big buttons)
    if page == 'contact':
        return ''
    items = []
    if page != 'menu':
        items.append(f'<a href="meniu.html">{MENU_IC}<span data-i18n="nav.menu">Meniu</span></a>')
    items.append(f'<a href="{MAPS}" target="_blank" rel="noopener">{NAVI_IC}<span data-i18n="bar.directions">{k("bar.directions", "Traseu")}</span></a>')
    items.append(f'<a href="{TEL}" class="call">{PHONE}<span data-i18n="contact.callBtn">{k("contact.callBtn", "Sună")}</span></a>')
    return f'<nav class="action-bar" data-i18n-aria="bar.label" aria-label="{k("bar.label", "Acțiuni rapide")}">{"".join(items)}</nav>'

def footer(page):
    links = ''.join(f'<li><a href="{href}" data-i18n="nav.{key}">{ro}</a></li>' for key, href, ro in NAV)
    visit = '' if page == 'contact' else f'''
      <div>
        <h4 data-i18n="footer.visit">{k('footer.visit', 'Vizitează-ne')}</h4>
        <ul>
          <li><a href="{MAPS}" target="_blank" rel="noopener" data-i18n="contact.address">{RO['contact.address']}</a></li>
          <li class="foot-phone"><a href="{TEL}">{PHONE_TXT}</a></li>
        </ul>
        {hours_table()}
      </div>'''
    return f'''<footer class="site{' no-visit' if page == 'contact' else ''}">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a href="index.html" class="logo" aria-label="Rudy Coffeeroom">{LOGO}</a>
        <p class="tagline">{t('footer.tagline', 'Cafea, patiserie și atmosferă plăcută în centrul Chișinăului.')}</p>
        <div class="foot-social">
          <a href="{IGURL}" target="_blank" rel="noopener" aria-label="Instagram">{IG}</a>
          <a href="{TTURL}" target="_blank" rel="noopener" aria-label="TikTok">{TT}</a>
        </div>
      </div>
      <div>
        <h4 data-i18n="footer.nav">{k('footer.nav', 'Navigare')}</h4>
        <ul>{links}</ul>
      </div>{visit}
    </div>
    <div class="foot-bottom">
      <span>© <span class="year">2026</span> Rudy Coffeeroom</span>
      <span data-i18n="footer.rights">{k('footer.rights', 'Toate drepturile rezervate.')}</span>
    </div>
  </div>
</footer>'''

JSONLD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"CafeOrCoffeeShop","name":"Rudy Coffeeroom",
"address":{"@type":"PostalAddress","streetAddress":"Strada Gheorghe Asachi 69/1","addressLocality":"Chișinău","postalCode":"MD-2028","addressCountry":"MD"},
"telephone":"+37368011919","servesCuisine":["Coffee","Tea","Pastries"],"priceRange":"1–100 MDL","acceptsReservations":false,"hasMenu":"meniu.html",
"openingHoursSpecification":[
{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"07:00","closes":"19:00"},
{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday"],"opens":"08:00","closes":"17:00"}],
"sameAs":["https://www.instagram.com/rudy_cofferoom/","https://www.tiktok.com/@rudy_cofferoom"]}
</script>'''

def page(page_key, title_key, title_ro, body):
    RO[title_key] = title_ro
    RO.setdefault('meta.desc', 'Rudy Coffeeroom — cafea, patiserie și atmosferă plăcută. Chișinău, str. Gheorghe Asachi 69/1.')
    ld = JSONLD if page_key == 'home' else ''
    return f'''<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#241915">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Ccircle cx='12' cy='12' r='12' fill='%23b3232d'/%3E%3Cpath d='M6 10h9v3a4 4 0 0 1-4 4h-1a4 4 0 0 1-4-4v-3zM15 10.5h1a2 2 0 0 1 0 4h-1' fill='none' stroke='%23fff' stroke-width='1.6'/%3E%3C/svg%3E">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Rudy Coffeeroom">
<meta property="og:title" content="{title_ro}">
<meta property="og:description" content="{RO['meta.desc']}">
<title data-i18n="{title_key}">{title_ro}</title>
<meta name="description" data-i18n-content="meta.desc" content="{RO['meta.desc']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&amp;family=Lobster&amp;family=Manrope:wght@400;500;600;700{'&amp;family=Caveat:wght@600;700' if V2 else ''}&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css?v={VER}">
{ld}{'<meta name="robots" content="noindex">' if V2 else ''}{'<link rel="preload" as="image" href="img/hero-sm.jpg" media="(max-width: 980px)"><link rel="preload" as="image" href="img/hero.jpg" media="(min-width: 981px)">' if V2 and page_key == 'home' else ''}
</head>
<body{' class="v2"' if V2 else ''} data-page="{page_key}" data-hours='{HOURS_JSON}'>
<a class="skip" href="#main" data-i18n="a11y.skip">{k('a11y.skip', 'Sari la conținut')}</a>
{header(page_key)}
<main id="main">
{body}
</main>
{footer(page_key)}
{action_bar(page_key)}
<script src="i18n.js?v={VER}"></script>
<script src="site.js?v={VER}"></script>
</body>
</html>
'''

TEAS = [('teaSeaBuckthornHoney', 'Cătină + miere'), ('teaGingerHoney', 'Ghimbir + miere'), ('teaSeaBuckthornGinger', 'Cătină + ghimbir'),
        ('teaRaspberry', 'Zmeură'), ('teaBlackcurrantRaspberry', 'Coacăză + zmeură'), ('teaAloeKiwi', 'Aloe vera + kiwi')]

def winter_section():
    cards = ''.join(f'''<li><a href="meniu.html#ceai"><span class="leaf" aria-hidden="true">🫖</span><span data-i18n="item.{key}">{k('item.' + key, ro)}</span></a></li>''' for key, ro in TEAS)
    return f'''<section class="season">
    <div class="wrap season-grid">
      <div class="season-copy">
        {t('winter.eyebrow', 'Pentru zilele reci', 'p', 'class="eyebrow"')}
        {t('winter.title', 'Ceaiuri naturale, calde', 'h2', 'class="title"')}
        {t('winter.text', 'Cătină, ghimbir, zmeură, coacăză sau aloe cu kiwi — alături de un desert.', 'p', 'class="lead"')}
        <a href="meniu.html#ceai" class="btn btn-red" data-i18n="winter.cta">{k('winter.cta', 'Vezi ceaiurile')}</a>
      </div>
      <ul class="tea-list">{cards}</ul>
    </div>
  </section>'''

def social_section():
    return f'''<section class="social">
    <div class="wrap">
      <div class="section-head">
        <div>
          {t('social.eyebrow', 'Urmărește-ne', 'p', 'class="eyebrow"')}
          {t('social.title', 'Rudy pe rețele', 'h2', 'class="title"')}
        </div>
      </div>
      <div class="social-grid">
        <a class="social-card" href="{IGURL}" target="_blank" rel="noopener">
          <span class="social-ic ig">{IG}</span>
          <div><h3>Instagram</h3><div class="handle">@rudy_cofferoom</div></div>
          <span class="go">{ARROW}</span>
        </a>
        <a class="social-card" href="{TTURL}" target="_blank" rel="noopener">
          <span class="social-ic tt">{TT}</span>
          <div><h3>TikTok</h3><div class="handle">@rudy_cofferoom</div></div>
          <span class="go">{ARROW}</span>
        </a>
      </div>
    </div>
  </section>'''

# ---------- HOME ----------
CATS = [
    ('cafea', 'coffee', 'Cafea', '☕', 'Espresso, cappuccino, flat white, raff'),
    ('matcha', 'matcha', 'Matcha', '🍵', 'Matcha latte, ice matcha'),
    ('ceai', 'tea', 'Ceai natural', '🫖', 'Cătină, ghimbir, zmeură, aloe și kiwi'),
    ('reci', 'cold', 'Băuturi reci', '🍋', 'Limonade, mojito, ice latte'),
    ('patiserie', 'pastry', 'Patiserie', '🍰', 'Croissante, plăcinte, covrigi'),
]
cat_cards = ''.join(f'''
        <a class="cat" href="meniu.html#{slug}">
          <span class="cat-ic" aria-hidden="true">{ic}</span>
          {t('tab.' + key, name, 'h3')}
          {t('cat.' + key + '.text', desc, 'p')}
          <span class="go">{ARROW}</span>
        </a>''' for slug, key, name, ic, desc in CATS)

home = f'''  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        {status_pill(' on-dark')}
        <h1 data-i18n-html="hero.title">{k('hero.title', 'Cafea bună, <em>patiserie</em> și atmosferă plăcută')}</h1>
        {t('hero.lead', 'Espresso, raff, matcha, ceaiuri naturale și deserturi — în fiecare zi, în centrul Chișinăului.', 'p', 'class="lead"')}
        <div class="hero-actions">
          <a href="meniu.html" class="btn btn-red" data-i18n="hero.ctaMenu">{k('hero.ctaMenu', 'Vezi meniul')}</a>
          <a href="contact.html" class="btn btn-ghost" data-i18n="hero.ctaDirections">{k('hero.ctaDirections', 'Cum ajungi')}</a>
        </div>
      </div>
      <div class="hero-badge" aria-hidden="true">
        <svg viewBox="0 0 400 400">
          <defs><path id="ring" d="M200,200 m-150,0 a150,150 0 1,1 300,0 a150,150 0 1,1 -300,0"/></defs>
          <circle cx="200" cy="200" r="196" fill="#b3232d"/>
          <circle cx="200" cy="200" r="118" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="2"/>
          <text font-family="Manrope, sans-serif" font-size="21" font-weight="700" fill="#fff"><textPath href="#ring" textLength="936" lengthAdjust="spacing">RUDY COFFEEROOM · CHIȘINĂU · RUDY COFFEEROOM · CHIȘINĂU · </textPath></text>
          <g transform="translate(200 205) scale(5.2) translate(-12 -12)" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6v-4z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17"/><path d="M9 3c-.8 1 .8 2 0 3M13 3c-.8 1 .8 2 0 3"/></g>
        </svg>
      </div>
    </div>
  </section>
@@PICK@@
  <section class="cats">
    <div class="wrap">
      <div class="section-head">
        <div>
          {t('menu.eyebrow', 'Meniu', 'p', 'class="eyebrow"')}
          {t('menu.title', 'Ce găsești la Rudy', 'h2', 'class="title"')}
        </div>
        <a href="meniu.html" class="btn btn-outline" data-i18n="home.menuAll">{k('home.menuAll', 'Vezi tot meniul')}</a>
      </div>
      <div class="cat-grid">{cat_cards}
      </div>
    </div>
  </section>

  {winter_section()}'''

# ---------- MENU ----------
# Placeholder prices (MDL) — replace with the café's real price list
PRICES = {
    'espresso': 25, 'americano': 30, 'cappuccino': 40, 'latte': 45, 'flatWhite': 45, 'raff': 50,
    'raffBrulee': 55, 'decaf': 35, 'iceLatte': 50, 'espressoTonic': 55,
    'matchaLatte': 55, 'iceMatcha': 60,
    'teaSeaBuckthornHoney': 45, 'teaGingerHoney': 45, 'teaSeaBuckthornGinger': 45, 'teaAloeKiwi': 50,
    'teaRaspberry': 45, 'teaBlackcurrantRaspberry': 45, 'teaBerries': 45,
    'lemonadeClassic': 50, 'lemonadeAloeKiwi': 55, 'mojitoFresh': 55, 'mojitoStrawberry': 60,
    'cheesecakeBlackcurrant': 55, 'matchaCake': 50, 'cortado': 35, 'mocha': 50, 'hotChocolate': 45,
    # Pastry prices from the in-store display (photo, Dec 2026)
    'croissantFilled': 32, 'snailRaisins': 23, 'sochnik': 22, 'ring': 25, 'sausageRoll': 29,
    'pieMeat': 33, 'pieCabbage': 24, 'piePotato': 24, 'pieCheese': 28, 'pieApple': 24, 'pieCherry': 33,
    'pretzelCheese': 20, 'pretzelSeeds': 16,
}

def pick_section():
    if not V2:
        return ''
    return f'''
  <section class="pick">
    <div class="wrap pick-grid">
      {img('pick.jpg', 'alt.pick', 'Croissante proaspete')}
      <div class="pick-copy">
        {t('pick.eyebrow', 'Recomandarea săptămânii', 'p', 'class="eyebrow"')}
        {t('pick.title', 'Croissant cu fistic', 'h2')}
        {t('pick.text', 'Din vitrina noastră, alături de variantele cu vanilie, mango, Nutella și crispy.', 'p')}
        <p class="pick-price">{PRICES['croissantFilled']} MDL</p>
        <a href="meniu.html#patiserie" class="btn btn-red" data-i18n="pick.cta">{k('pick.cta', 'Vezi patiseria')}</a>
      </div>
    </div>
  </section>
'''

home = home.replace('@@PICK@@', pick_section())

def li(key, name, desc=None, desc_key=None, tag=None):
    RO['item.' + key] = name
    if desc:
        RO[desc_key] = desc
        nm = f'<span class="name"><span data-i18n="item.{key}">{name}</span> <span class="desc" data-i18n="{desc_key}">{desc}</span></span>'
    elif tag:
        RO['tag.vegan'] = 'vegan'
        nm = f'<span class="name"><span data-i18n="item.{key}">{name}</span> <span class="tag" data-i18n="tag.vegan">vegan</span></span>'
    else:
        nm = f'<span class="name" data-i18n="item.{key}">{name}</span>'
    price = PRICES.get(key)
    tail = f'<span class="dots"></span><span class="price">{price} MDL</span>' if price else ''
    return f'<li>{nm}{tail}</li>'

PANELS = [
    ('cafea', 'coffee', 'Cafea', 'cafele.jpg', 'alt.coffees', 'Cafele', [
        li('espresso', 'Espresso'), li('americano', 'Americano'), li('cappuccino', 'Cappuccino'), li('latte', 'Latte'),
        li('flatWhite', 'Flat white'), li('raff', 'Raff'), li('raffBrulee', 'Raff crème brûlée'), li('decaf', 'Decaf'),
        li('cortado', 'Cortado'), li('mocha', 'Mocha'), li('iceLatte', 'Ice latte'), li('espressoTonic', 'Espresso tonic'),
        li('hotChocolate', 'Ciocolată caldă')]),
    ('matcha', 'matcha', 'Matcha', 'matcha-latte.jpg', 'alt.matchaLatte', 'Matcha latte', [
        li('matchaLatte', 'Matcha latte'), li('iceMatcha', 'Ice matcha')]),
    ('ceai', 'tea', 'Ceai natural', 'ceai-catina.jpg', 'alt.teaSeaBuckthorn', 'Ceai natural de cătină', [
        li('teaSeaBuckthornHoney', 'Cătină + miere'), li('teaGingerHoney', 'Ghimbir + miere'), li('teaSeaBuckthornGinger', 'Cătină + ghimbir'),
        li('teaAloeKiwi', 'Aloe vera + kiwi'), li('teaRaspberry', 'Zmeură'), li('teaBlackcurrantRaspberry', 'Coacăză + zmeură'), li('teaBerries', 'Pomușoare')]),
    ('reci', 'cold', 'Băuturi reci', 'meniu-vara.jpg', 'alt.summerMenu', 'Meniu de vară', [
        li('lemonadeClassic', 'Limonadă clasică', 'Lămâie proaspătă, mentă', 'item.lemonadeClassic.desc'),
        li('lemonadeAloeKiwi', 'Limonadă aloe & kiwi', 'Kiwi, aloe, arome exotice', 'item.lemonadeAloeKiwi.desc'),
        li('mojitoFresh', 'Mojito fresh', 'Mentă, lămâie', 'item.mojitoFresh.desc'),
        li('mojitoStrawberry', 'Mojito căpșună', 'Căpșuni, mentă, lămâie', 'item.mojitoStrawberry.desc'),
        li('iceMatcha', 'Ice matcha'), li('iceLatte', 'Ice latte')]),
    ('patiserie', 'pastry', 'Patiserie', 'ceai-zmeura.jpg', 'alt.cheesecake', 'Ceai de zmeură și mini cheesecake cu coacăză', [
        li('croissantFilled', 'Croissant', 'fistic, vanilie, mango, Nutella, crispy', 'desc.croissantFilled'),
        li('snailRaisins', 'Melc cu stafide'), li('sochnik', 'Socinic'), li('ring', 'Inel'),
        li('pieApple', 'Plăcintă cu mere'), li('pieCherry', 'Plăcintă cu vișine'),
        li('cheesecakeBlackcurrant', 'Mini cheesecake coacăză'), li('matchaCake', 'Prăjitură matcha', tag=True),
        li('pieMeat', 'Plăcintă cu carne'), li('pieCabbage', 'Plăcintă cu varză'), li('piePotato', 'Plăcintă cu cartofi'),
        li('pieCheese', 'Plăcintă cu brânză'), li('sausageRoll', 'Crenvușcă în aluat'),
        li('pretzelCheese', 'Covrig cu cașcaval'), li('pretzelSeeds', 'Covrig cu semințe')]),
]
chips = ''.join(f'<a class="chip{" active" if i == 0 else ""}" href="#{slug}" data-i18n="tab.{key}">{name}</a>' for i, (slug, key, name, *_ ) in enumerate(PANELS))
blocks = ''.join(f'''
      <section class="menu-cat" id="{slug}" aria-labelledby="h-{slug}">
        <h2 id="h-{slug}" data-i18n="tab.{key}">{name}</h2>
        <ul class="menu-list">{"".join(items)}</ul>
      </section>''' for i, (slug, key, name, f, ak, al, items) in enumerate(PANELS))

menu = f'''  <section class="page-hero">
    <div class="wrap">
      {t('menu.eyebrow', 'Meniu', 'p', 'class="eyebrow"')}
      {t('menu.title', 'Ce găsești la Rudy', 'h1')}
      {t('page.menu.lead', 'Cafea, matcha, ceaiuri naturale, băuturi reci și patiserie.', 'p')}
    </div>
  </section>
  <nav class="chips-bar" data-i18n-aria="menu.categories" aria-label="{k('menu.categories', 'Categorii meniu')}"><div class="wrap"><div class="chips">{chips}</div></div></nav>
  <div class="menu-wrap">
    <div class="wrap">{blocks}
    </div>
  </div>'''

# ---------- ABOUT ----------
FEATS = [('coffee', '☕', 'Cafea', 'Espresso, raff, flat white'), ('pastry', '🥐', 'Patiserie', 'Deserturi și prăjituri'), ('vibe', '✨', 'Atmosferă', 'Loc cald, oameni faini')]
feats = ''.join(f'<div class="feature"><div class="ic">{ic}</div><div>{t(f"feat.{key}.title", ti, "h3")}{t(f"feat.{key}.text", tx, "p")}</div></div>' for key, ic, ti, tx in FEATS)
about = f'''  <section class="page-hero">
    <div class="wrap">
      {t('about.eyebrow', 'Despre noi', 'p', 'class="eyebrow"')}
      {t('about.title', 'Cafeaua ta „ca de obicei”', 'h1')}
    </div>
  </section>
  <section>
    <div class="wrap about-body">
      <div>
        {t('about.p1', 'Rudy Coffeeroom este o cafenea mică din centrul Chișinăului, deschisă în 2025. Pregătim cafea, ceaiuri naturale și băuturi răcoritoare, alături de patiserie și deserturi.', 'p', 'class="big"')}
        {t('about.p2', 'Te așteptăm să-ți începi ziua cu vibe bun și cafea exact cum îți place.', 'p')}
        <div class="features">{feats}</div>
      </div>
    </div>
  </section>'''

# ---------- CONTACT ----------
contact = f'''  <section class="page-hero">
    <div class="wrap">
      {t('contact.eyebrow', 'Contact', 'p', 'class="eyebrow"')}
      {t('contact.title', 'Te așteptăm', 'h1')}
      {status_pill(' on-dark')}
    </div>
  </section>
  <section>
    <div class="wrap contact-grid">
      <div>
        <div class="info-row">
          <span class="ic">{PIN}</span>
          <div><h4 data-i18n="contact.addressLabel">{k('contact.addressLabel', 'Adresă')}</h4><p data-i18n="contact.address">{RO['contact.address']}</p></div>
        </div>
        <div class="info-row">
          <span class="ic">{PHONE}</span>
          <div><h4 data-i18n="contact.phoneLabel">{k('contact.phoneLabel', 'Telefon')}</h4><p><a href="{TEL}">{PHONE_TXT}</a></p></div>
        </div>
        <div class="info-row">
          <span class="ic">{CLOCK}</span>
          <div style="flex:1"><h4 data-i18n="contact.hoursLabel">{k('contact.hoursLabel', 'Program')}</h4>
            {hours_table()}
          </div>
        </div>
        <div class="contact-actions">
          <a class="btn btn-red" href="{MAPS}" target="_blank" rel="noopener" data-i18n="contact.mapsBtn">{k('contact.mapsBtn', 'Deschide în Google Maps')}</a>
          <a class="btn btn-outline" href="{TEL}" data-i18n="contact.callBtn">Sună</a>
        </div>
        <div class="faq">
          {t('faq.title', 'Întrebări frecvente', 'h3')}
          <details><summary data-i18n="faq.delivery.q">{k('faq.delivery.q', 'Faceți livrare?')}</summary>{t('faq.delivery.a', 'Momentan nu. Te așteptăm la cafenea.', 'p')}</details>
          <details><summary data-i18n="faq.booking.q">{k('faq.booking.q', 'Pot rezerva o masă?')}</summary>{t('faq.booking.a', 'Momentan nu facem rezervări.', 'p')}</details>
        </div>
      </div>
      <div class="map" id="mapBox" data-src="https://www.google.com/maps?q=Strada+Gheorghe+Asachi+69/1,+Chi%C8%99in%C4%83u&amp;output=embed" data-i18n-title="contact.mapTitle" title="{k('contact.mapTitle', 'Hartă Rudy Coffeeroom')}">
        <button type="button" class="map-load" id="mapLoad">{PIN}<span data-i18n="contact.showMap">{k('contact.showMap', 'Arată harta')}</span></button>
      </div>
    </div>
  </section>'''

# status strings (filled by site.js)
for key, ro in [('status.open', 'Deschis acum'), ('status.closed', 'Închis acum'), ('status.until', 'până la {t}'),
                ('status.opensToday', 'deschidem azi la {t}'), ('status.opensTomorrow', 'deschidem mâine la {t}')]:
    k(key, ro)

files = {
    'index.html': page('home', 'meta.title', 'Rudy Coffeeroom — Chișinău', home),
    'meniu.html': page('menu', 'meta.title.menu', 'Meniu — Rudy Coffeeroom', menu),
    'despre.html': page('about', 'meta.title.about', 'Despre noi — Rudy Coffeeroom', about),
    'contact.html': page('contact', 'meta.title.contact', 'Contact — Rudy Coffeeroom', contact),
}
for name, html in files.items():
    open(os.path.join(SITE, name), 'w', encoding='utf-8').write(html)

# i18n.js: RO from the pages; RU/EN from reviewed translations, newer files override older ones
here = os.path.dirname(os.path.abspath(sys.argv[2]))
layers = [TR] + [json.load(open(os.path.join(here, f), encoding='utf-8')) for f in ('tr_new.json', 'tr_new2.json', 'tr_new3.json', 'tr_new4.json', 'tr_new5.json') if os.path.exists(os.path.join(here, f))]
out = {'ro': dict(sorted(RO.items()))}
missing = {}
for lang in ('ru', 'en'):
    d = {}
    for key in RO:
        v = None
        for L in layers:
            v = L.get(lang, {}).get(key, v)
        if v is None:
            missing.setdefault(lang, []).append(key)
        else:
            d[key] = v
    out[lang] = dict(sorted(d.items()))
open(os.path.join(SITE, 'i18n.js'), 'w', encoding='utf-8').write('window.I18N = ' + json.dumps(out, ensure_ascii=False, indent=2) + ';\n')
json.dump({key: RO[key] for key in sorted(set(missing.get('ru', [])) | set(missing.get('en', [])))},
          open(os.path.join(here, 'ro_missing.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('keys', len(RO), 'missing', {l: len(v) for l, v in missing.items()})
