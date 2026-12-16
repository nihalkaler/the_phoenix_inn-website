"""Build the Phoenix Inn homepage: a standalone preview and a WordPress Custom HTML block."""
import re, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from menus import MENUS, PDF_DIR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = lambda p: open(os.path.join(ROOT, 'assets', p)).read()
UP = "https://www.phoenixinnhw.co.uk/wp-content/uploads/"
PH = "https://i0.wp.com/www.phoenixinnhw.co.uk/wp-content/uploads/"
BOOK_URL = "https://www.phoenixinnhw.co.uk/reservations/"
BOOK_PAGE = "/reservations/"  # the Book a table page
LOGO = "/wp-content/uploads/2026/12/phoenix-logo-white.png"  # white phoenix mark, coloured with CSS (mask)
SPRIG = "/wp-content/uploads/2026/12/phoenix-sprig.png"  # white leaf divider, coloured with CSS (mask)
VOUCHER_URL = "https://thephoenixinn-inbuild-ksjdfh.giftpro.co.uk/vouchers/treat-someone-to-a-treat/"  # GiftPro voucher shop (opens in a new tab)
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,500;6..96,600;6..96,700'
         '&amp;family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&amp;family=Jost:wght@400;500&amp;display=swap">')
# the menus also use Old Standard TT (closest free match to Miller Display in the printed menus) and Cinzel for their headings; the hero title uses Playfair Display (homepage only)
# the site name in the header and footer is Playfair Display too, so the other pages load it as well
FONTS_PAGE = FONTS.replace('&amp;display=swap', '&amp;family=Playfair+Display:wght@600&amp;display=swap')
FONTS_HOME = FONTS.replace('&amp;display=swap', '&amp;family=Cinzel:wght@600&amp;family=Old+Standard+TT:ital,wght@0,400;1,400&amp;family=Playfair+Display:wght@600&amp;display=swap')

ART = A('phoenix-art.svg').replace('<svg ', '<svg role="img" aria-hidden="true" ', 1)

# faint repeating logo pattern, like the sister sites: an uploaded tile (two small phoenixes, 84 x 140 at 2x)
PATTERN = "/wp-content/uploads/2026/12/phoenix-pattern.png"

PLATE = {"main": "The Menu", "sandwiches": "Sandwiches", "steak": "Steak Night", "sunday": "Roasts", "puddings": "Puddings", "kids": "Little Ones",
         "cocktails": "Cocktails", "wine": "Wine", "gin": "G&amp;T", "festive": "Festive", "xmasday": "25 Dec", "boxing": "26 Dec"}
SPRIG_USE = '<i aria-hidden="true"></i>'  # leaf divider under each menu name (CSS mask, see .phx-plate i)

BOTTLE_PATH = '<path fill="currentColor" d="M4.4 0h3.2v1.4h-.2v7.2c0 1.6 3.1 2.6 3.1 5.6v16.4c0 .8-.6 1.4-1.4 1.4H2.9c-.8 0-1.4-.6-1.4-1.4V14.2c0-3 3.1-4 3.1-5.6V1.4h-.2z"/>'
BOTTLE = ('<svg class="phx-bottle" viewBox="0 0 12 32" role="img" aria-label="Fine Wine Wednesday wine">'
          '<title>Fine Wine Wednesdays: &pound;5 off a bottle</title>' + BOTTLE_PATH + '</svg>')
FWW_BOX = ('<div class="phx-fww"><div><p class="phx-fww-title">Fine Wine Wednesdays</p>'
           '<p class="phx-fww-deal">Every Wednesday enjoy <strong>&pound;5 off</strong> any of our selected bottle-only wines.</p>'
           '<p class="phx-fww-key"><svg class="phx-bottle" viewBox="0 0 12 32" aria-hidden="true">' + BOTTLE_PATH + '</svg>Look for the bottle in the wine list below.</p></div>'
           '<svg class="phx-fww-art" viewBox="0 0 112 112" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<path d="M44 34h22c0 17-4.5 26-11 26s-11-9-11-26z" fill="#fffdf7"/><path d="M45.6 44h18.8c-.9 8.6-4.3 13.4-9.4 13.4s-8.5-4.8-9.4-13.4z" fill="currentColor" stroke="none" opacity=".85"/>'
           '<path d="M55 60v26M47 87.5c2.6-1.4 13.4-1.4 16 0"/><path d="M14 44h26c0 19-5.4 29-13 29s-13-10-13-29z" fill="#fffdf7"/>'
           '<path d="M15.8 55h22.4c-1 9.4-5 14.6-11.2 14.6s-10.2-5.2-11.2-14.6z" fill="currentColor" stroke="none" opacity=".85"/><path d="M27 73v28M18 102.5c3-1.6 15-1.6 18 0"/>'
           '<path d="M79 6h10v4h-1v22c0 6 10 9 10 19v55a4 4 0 0 1-4 4H74a4 4 0 0 1-4-4V51c0-10 10-13 10-19V10h-1z" fill="#fffdf7"/><path d="M80 10h8v9h-8z" fill="currentColor"/>'
           '<rect x="73" y="64" width="22" height="25" rx="1.5" fill="#fcfaf0" stroke-width="1"/><path d="M77 71h14M78.5 76h11M77 82h14" stroke-width="1"/></svg></div>')

def item(it, region):
    t = it.get('t')
    tag = (f' <span class="phx-t">{t}</span>' if region else f' <span class="phx-t">({t})</span>') if t else ''
    s = '<b class="phx-s" title="Also served on Sundays">S</b> ' if it.get('s') else ''
    if it.get('fww'): s = BOTTLE + s
    p = f'<span class="phx-p">{it["p"]}</span>' if it.get('p') else ''
    row = f'<div class="phx-row{"" if p else " phx-row--np"}"><span class="phx-n">{s}{it["n"]}{tag}</span>{p}</div>'
    extra = ''.join(f'<p class="phx-{c}">{it[c]}</p>' for c in ('d', 'g', 'x') if it.get(c))
    return f'<li>{row}{extra}</li>'

def panel(m):
    region = m['id'] in ('wine', 'gin')
    secs = [FWW_BOX] if m.get('fww') else []
    for s in m['sections']:
        h = f'<div class="phx-sec"><h4>{s["title"]}</h4>'
        if s.get('note'): h += f'<p class="phx-secnote">{s["note"]}</p>'
        if s['items']:
            h += f'<ul class="phx-items{" phx-items--cols" if s.get("cols") else ""}">' + ''.join(item(i, region) for i in s['items']) + '</ul>'
        secs.append(h + '</div>')
    foot = ''
    lines = list(m.get('footer', []))
    if m.get('key') == 'sunday':
        foot += '<p class="phx-key"><b class="phx-s">S</b> also served on Sundays</p>'
    if lines or foot:
        foot = '<div class="phx-panelfoot">' + foot + ''.join(f'<p>{l}</p>' for l in lines) + '</div>'
    intro = f'<p>{m["intro"]}</p>' if m.get('intro') else ''
    return (f'<div class="phx-panel{' phx-panel--xmas' if m['group'] == 'xmas' else ''}" id="phx-menu-{m["id"]}" data-menu="{m["id"]}" role="region" aria-label="{m["title"]}" hidden>'
            f'<div class="phx-panelhead"><div><p class="phx-eyebrow">{m["eyebrow"]}</p><h3>{m["title"]}</h3>{intro}</div>'
            f'<div class="phx-btns"><a class="phx-btn phx-btn--ink" href="{PDF_DIR}{m["pdf"]}" target="_blank" rel="noopener">Download PDF</a>'
            f'<a class="phx-btn phx-btn--ember" href="{BOOK_PAGE}">Book a table</a>'
            f'<button class="phx-close" type="button" aria-label="Close the {m["title"]}">&times;</button></div></div>'
            + ''.join(secs) + foot + '</div>')

def card(m):
    plate_cls = {'food': '', 'drinks': ' phx-plate--drinks', 'xmas': ' phx-plate--xmas'}[m['group']]
    badge = ''
    # one long word (e.g. SANDWICHES) gets tighter letter-spacing on small phones so it stays inside the frame
    long = ' class="phx-long"' if (' ' not in PLATE[m['id']] and len(PLATE[m['id']]) >= 10) else ''
    return (f'      <button class="phx-card" type="button" data-menu="{m["id"]}" data-group="{m["group"]}" aria-expanded="false" aria-controls="phx-menu-{m["id"]}">'
            f'<span class="phx-plate{plate_cls}">{badge}<span><b{long}>{PLATE[m["id"]]}</b>{SPRIG_USE}</span></span>'
            f'<span class="phx-cardtxt"><small>{m["eyebrow"]}</small><h3>{m["title"]}</h3></span>'
            f'<span class="phx-cardfoot">View menu <span class="phx-plus" aria-hidden="true">+</span></span></button>')

GALLERY = [
    ("2020/08/DSC_0097.jpg", "Hanging baskets on the front of The Phoenix Inn"),
    ("2025/06/Photo-for-website-30.jpeg", "The dining room"),
    ("2020/08/DSC_0064.jpg", "Tables in the pub garden"),
    ("2025/04/Rest-table.jpeg", "A table laid for dinner"),
    ("2025/06/Photo-for-website-26.jpeg", "The bar"),
    ("2025/07/Photo-for-website-32.jpeg", "Wine at The Phoenix"),
    ("2025/06/Photo-for-website-27.jpeg", "Inside the pub"),
    ("2020/08/DSC_0039.jpg", "The Phoenix Inn courtyard in summer"),
]
gallery = '\n'.join(f'      <figure><img src="{PH}{p}?resize=600%2C750&amp;ssl=1" alt="{a}" loading="lazy" width="600" height="750"></figure>' for p, a in GALLERY)
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
# same hours as the Four Horseshoes (fourhorseshoeschobham.co.uk footer)
HOURS = [("Mon", "12 noon &ndash; 10pm", "12 noon &ndash; 8.30pm"), ("Tue", "12 noon &ndash; 10pm", "12 noon &ndash; 8.30pm"),
         ("Wed", "12 noon &ndash; 10.30pm", "12 noon &ndash; 9pm"), ("Thu", "12 noon &ndash; 11pm", "12 noon &ndash; 9pm"),
         ("Fri", "12 noon &ndash; midnight", "12 noon &ndash; 9.30pm"), ("Sat", "12 noon &ndash; midnight", "12 noon &ndash; 9.30pm"),
         ("Sun", "12 noon &ndash; 8pm", "12 noon &ndash; 7pm")]
hours = '\n'.join(f'            <tr><td>{d}</td><td>{p}</td><td>{k}</td></tr>' for d, p, k in HOURS)

block = open(os.path.join(ROOT, 'src', 'template.html')).read()
subs = {"PATTERN": PATTERN, "LOGO": LOGO, "SPRIG": SPRIG,
        "ART": ART, "UP": UP, "PH": PH, "BOOK_URL": BOOK_URL, "VOUCHER_URL": VOUCHER_URL,
        "MENU_CARDS": '\n'.join(card(m) for m in MENUS), "MENU_PANELS": '\n'.join(panel(m) for m in MENUS),
        "GALLERY": gallery, "HOURS": hours, "BOOK_PAGE": BOOK_PAGE}
for k_, v in subs.items():
    block = block.replace('{{' + k_ + '}}', v)
left = re.findall(r'\{\{[A-Z_]+\}\}', block)
assert not left, left

OVERRIDES = """<style>
/* Canape theme: hide the old header, hero, page title, widgets and footer on any page that holds this block,
   and let the block run full width. Safe to delete if the theme is switched. */
body:has(#phx) #masthead,body:has(#phx) #hero,body:has(#phx) .entry-header,body:has(#phx) #front-page-menu,
body:has(#phx) #front-page-testimonials,body:has(#phx) #secondary,body:has(#phx) .footer-widget-area,body:has(#phx) #colophon,
body:has(#phx) .sharedaddy,body:has(#phx) #jp-relatedposts,body:has(#phx) #comments:not(textarea),body:has(#phx) .comments-area,
body:has(#phx) .entry-footer,body:has(#phx) .post-navigation{display:none!important}
body:has(#phx) #page{overflow:visible!important;overflow-x:clip!important}
body:has(#phx) #tertiary,body:has(#phx) .pre-footer{display:none!important}
body:has(#phx) .content-wrapper{width:auto!important;margin:0!important;padding:0!important;max-width:none!important;background:none!important}
body:has(#phx) #content,body:has(#phx) #primary,body:has(#phx) .hero-container-outer,body:has(#phx) .hero-container-inner,
body:has(#phx) #main,body:has(#phx) .site-main,body:has(#phx) article.hentry,body:has(#phx) .entry-content{max-width:none!important;width:auto!important;margin:0!important;padding:0!important;float:none!important;background:none!important}
</style>"""

HEADER = """<!--
  THE PHOENIX INN · homepage 
-->
"""

# ---------------------------------------------------------------- Shared site header (one WordPress pattern)
# The header (its styles and markup) lives in ONE synced pattern in WordPress: Appearance > Patterns > "Site header".
# Every new page shows it through <!-- wp:block {"ref":HEADER_PATTERN_ID} /-->, so editing the pattern changes all
# the pages at once. Local previews still get the header inline so they render on their own.
HEADER_PATTERN_ID = 2248  # the "Site header" synced pattern (wp_block 2248) in WordPress
HDR = re.compile(r'\.phx-(top|brand|burger|nav\b)')
_css = re.search(r'<style>(.*?)</style>', block, re.S).group(1)
_hbase = _css[_css.index('/* header */'):_css.index('/* hero */')]
_hmedia, _css_new = [], _css.replace(_hbase, '')
for m in re.finditer(r'(@media[^{]+)\{\n(.*?)\n\}', _css, re.S):
    lines = m.group(2).split('\n')
    hl = [l for l in lines if HDR.search(l.split('{')[0]) and not l.strip().startswith('/*')]
    if not hl: continue
    _hmedia.append(m.group(1) + '{\n' + '\n'.join(hl) + '\n}')
    rest = [l for l in lines if l not in hl]
    rest_code = [l for l in rest if l.strip() and not l.strip().startswith('/*')]
    _css_new = _css_new.replace(m.group(0), (m.group(1) + '{\n' + '\n'.join(rest) + '\n}') if rest_code else '', 1)
_css_new = re.sub(r'\n{3,}', '\n\n', _css_new)
block = block.replace(_css, _css_new, 1)
HEADER_CSS = _hbase.rstrip() + '\n' + '\n'.join(_hmedia)
_hs = block.index('<header class="phx-top">')
_hm = block[_hs:block.index('</header>', _hs) + len('</header>')]
HOME = "/"
def _relink_site(h):
    for sec in ('menus', 'christmas', 'whatson', 'about', 'gallery', 'vouchers'):
        h = h.replace(f'href="#phx-{sec}"', f'href="{HOME}#phx-{sec}"')
    return h.replace('href="#phx"', f'href="{HOME}"').replace('back to top', 'home page')
SITE_HEADER = _relink_site(_hm)  # one header for every page: its links work from anywhere on the site
SLOT = '@@SITE_HEADER@@'
def header_slot(inline):
    """Where the header goes on a page: inline for local previews, the shared pattern for WordPress."""
    if inline:
        return '<style>\n' + HEADER_CSS + '\n</style>\n' + SITE_HEADER
    return ('<!-- The site header is shared by every new page: edit it in Appearance > Patterns > "Site header" -->\n'
            '<!-- /wp:html -->\n\n<!-- wp:block {"ref":' + str(HEADER_PATTERN_ID) + '} /-->\n\n<!-- wp:html -->')
home_block = block.replace(_hm, SLOT)
block = home_block.replace(SLOT, header_slot(True))  # the inline version; the rest of the build reads its styles/footer

os.makedirs(os.path.join(ROOT, 'out', 'preview'), exist_ok=True)
os.makedirs(os.path.join(ROOT, 'out', 'wordpress'), exist_ok=True)
preview = ('<!DOCTYPE html>\n<html lang="en-GB">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
           '<title>The Phoenix Inn homepage</title>\n' + FONTS_HOME + '\n<style>:root{color-scheme:light}html{scroll-behavior:smooth;scroll-padding-top:80px}body{margin:0;background:#fcfaf0}</style>\n</head>\n<body>\n'
           + block + '\n</body>\n</html>\n')
open(os.path.join(ROOT, 'out', 'preview', 'index.html'), 'w').write(preview)
wp = HEADER + FONTS_HOME + '\n' + OVERRIDES + '\n' + home_block.replace(SLOT, header_slot(False)) + '\n'
open(os.path.join(ROOT, 'out', 'wordpress', 'phoenix-homepage-block.html'), 'w').write(wp)
print('preview', len(preview), 'wp', len(wp))
HDR_PATTERN = ('<!--\n  THE PHOENIX INN · site header (shared by Home, Book a Table, Privacy Policy and Work With Us)\n'
               '  Edit it here and every page changes. Afterwards, purge the cache: LiteSpeed Cache > Purge All (top bar).\n'
               '  The menu button is opened and closed by a short script on each page: keep the class names phx-burger and phx-nav.\n-->\n'
               '<style>\n' + HEADER_CSS + '\n</style>\n' + SITE_HEADER + '\n')
open(os.path.join(ROOT, 'out', 'wordpress', 'phoenix-header-pattern.html'), 'w').write(HDR_PATTERN)
print('header pattern', len(HDR_PATTERN))

# ---------------------------------------------------------------- Book a table page
# Same header, footer, colours and type as the homepage (taken from the built homepage above), plus the
# full ResDiary booking form, a bigger-bookings phone card and directions.
RD_URL = "https://booking.resdiary.com/widget/Standard/ThePhoenixInn1/73714"
PHONE, TEL, EMAIL = "01252 842484", "+441252842484", "thephoenixinnhw@gmail.com"
MAX_ONLINE, BIG_GROUP = "five", "Six"  # ResDiary takes up to 5 online; change both if that limit changes

def between(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i)]

css_all = re.search(r'<style>(.*?)</style>', block, re.S).group(1)
css_base = between(css_all, 'html:has(#phx)', '/* hero */').rstrip()
css_foot = between(css_all, '/* footer (same layout', '\n\n@media').rstrip()
SHARED = re.compile(r'\.phx-(foot|hours|social)')
css_media = []
for m in re.finditer(r'(@media[^{]+)\{\n(.*?)\n\}', css_all, re.S):
    keep = [l for l in m.group(2).split('\n') if SHARED.search(l.split('{')[0])]
    if keep:
        css_media.append(m.group(1) + '{\n' + '\n'.join(keep) + '\n}')

def relink(h):
    for sec in ('menus', 'christmas', 'whatson', 'about', 'gallery', 'vouchers'):
        h = h.replace(f'href="#phx-{sec}"', f'href="{HOME}#phx-{sec}"')
    h = h.replace(f'href="{BOOK_PAGE}"', 'href="#phx-book"')  # on the booking page, Book links jump to the form
    return h.replace('href="#phx"', f'href="{HOME}"').replace('back to top', 'home page')

footer = relink((between(block, '<footer class="phx-foot"', '</footer>') + '</footer>'))

book = open(os.path.join(ROOT, 'src', 'book.html')).read()
bsubs = {"CSS_BASE": css_base, "CSS_FOOT": css_foot, "CSS_MEDIA": '\n'.join(css_media), 
         "HEADER": SLOT, "FOOTER": footer, "RD_URL": RD_URL, "PHONE": PHONE, "TEL": TEL, "EMAIL": EMAIL,
         "MAX_ONLINE": MAX_ONLINE, "BIG_GROUP": BIG_GROUP}
for k_, v in bsubs.items():
    book = book.replace('{{' + k_ + '}}', v)
left = re.findall(r'\{\{[A-Z_]+\}\}', book)
assert not left, left
assert '<!-- wp:' not in book

BOOK_HEADER = """<!--
  THE PHOENIX INN · Book a table page (new owner, Dec 2026)
  Classic Editor: keep this page in the Code tab (never Visual). The page is one wp:html block, apart from the site header: that is the shared pattern "Site header" (Appearance > Patterns).
  The booking form is ResDiary's (ThePhoenixInn1 / 73714): its dates, times and party sizes are set in ResDiary.
  Home links point at / (the new homepage is the front page). This page lives at /reservations/.
-->
"""
bpreview = ('<!DOCTYPE html>\n<html lang="en-GB">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>Book a table · The Phoenix Inn</title>\n' + FONTS_PAGE + '\n<style>:root{color-scheme:light}body{margin:0;background:#fcfaf0}</style>\n</head>\n<body>\n'
            + book.replace(SLOT, header_slot(True)) + '\n</body>\n</html>\n')
open(os.path.join(ROOT, 'out', 'preview', 'book.html'), 'w').write(bpreview)
bwp = BOOK_HEADER + FONTS_PAGE + '\n' + OVERRIDES + '\n' + book.replace(SLOT, header_slot(False)) + '\n'
open(os.path.join(ROOT, 'out', 'wordpress', 'phoenix-book-block.html'), 'w').write(bwp)
print('book preview', len(bpreview), 'book wp', len(bwp))

# ---------------------------------------------------------------- Privacy policy page
# Same header, footer, colours and type as the homepage. The policy text is a placeholder adapted from
# The Surrey Cricketers' policy (pub name, company, registered office, company number and pub address changed).
def relink_home(h):  # like relink(), but Book links still go to the booking page
    for sec in ('menus', 'christmas', 'whatson', 'about', 'gallery', 'vouchers'):
        h = h.replace(f'href="#phx-{sec}"', f'href="{HOME}#phx-{sec}"')
    return h.replace('href="#phx"', f'href="{HOME}"').replace('back to top', 'home page')

pp = open(os.path.join(ROOT, 'src', 'privacy.html')).read()
psubs = {"CSS_BASE": css_base, "CSS_FOOT": css_foot, "CSS_MEDIA": '\n'.join(css_media), 
         "HEADER": SLOT,
         "FOOTER": relink_home((between(block, '<footer class="phx-foot"', '</footer>') + '</footer>'))
              .replace('<a href="/privacy-policy/">', '<a href="/privacy-policy/" aria-current="page">')}
for k_, v in psubs.items():
    pp = pp.replace('{{' + k_ + '}}', v)
left = re.findall(r'\{\{[A-Z_]+\}\}', pp)
assert not left, left
assert '<!-- wp:' not in pp

PP_HEADER = """<!--
  THE PHOENIX INN · Privacy policy page (new owner, Dec 2026)
  Classic Editor: keep this page in the Code tab (never Visual). The page is one wp:html block, apart from the site header: that is the shared pattern "Site header" (Appearance > Patterns).
  Text adapted from The Surrey Cricketers' policy. Linked from the footer on every new page.
-->
"""
ppreview = ('<!DOCTYPE html>\n<html lang="en-GB">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>Privacy Policy · The Phoenix Inn</title>\n' + FONTS_PAGE + '\n<style>:root{color-scheme:light}body{margin:0;background:#fcfaf0}</style>\n</head>\n<body>\n'
            + pp.replace(SLOT, header_slot(True)) + '\n</body>\n</html>\n')
open(os.path.join(ROOT, 'out', 'preview', 'privacy.html'), 'w').write(ppreview)
pwp = PP_HEADER + FONTS_PAGE + '\n' + OVERRIDES + '\n' + pp.replace(SLOT, header_slot(False)) + '\n'
open(os.path.join(ROOT, 'out', 'wordpress', 'phoenix-privacy-block.html'), 'w').write(pwp)
print('privacy preview', len(ppreview), 'privacy wp', len(pwp))

# ---------------------------------------------------------------- Work with us page
# Same header, footer, colours and type as the homepage. Wording copied from The Surrey Cricketers'
# Work with us page with the pub name and email changed.
wk = open(os.path.join(ROOT, 'src', 'work.html')).read()
wsubs = {"CSS_BASE": css_base, "CSS_FOOT": css_foot, "CSS_MEDIA": '\n'.join(css_media), "EMAIL": EMAIL,
         "HEADER": SLOT,
         "FOOTER": relink_home((between(block, '<footer class="phx-foot"', '</footer>') + '</footer>'))
              .replace('<a href="/work-with-us/">', '<a href="/work-with-us/" aria-current="page">')}
for k_, v in wsubs.items():
    wk = wk.replace('{{' + k_ + '}}', v)
left = re.findall(r'\{\{[A-Z_]+\}\}', wk)
assert not left, left
assert '<!-- wp:' not in wk
WK_HEADER = """<!--
  THE PHOENIX INN · Work with us page (Dec 2026)
  Classic Editor: keep this page in the Code tab (never Visual). The page is one wp:html block, apart from the site header: that is the shared pattern "Site header" (Appearance > Patterns).
  Wording copied from The Surrey Cricketers' Work with us page. Linked from the footer on every new page.
-->
"""
wpreview = ('<!DOCTYPE html>\n<html lang="en-GB">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>Work with us · The Phoenix Inn</title>\n' + FONTS_PAGE + '\n<style>:root{color-scheme:light}body{margin:0;background:#fcfaf0}</style>\n</head>\n<body>\n'
            + wk.replace(SLOT, header_slot(True)) + '\n</body>\n</html>\n')
open(os.path.join(ROOT, 'out', 'preview', 'work.html'), 'w').write(wpreview)
wwp = WK_HEADER + FONTS_PAGE + '\n' + OVERRIDES + '\n' + wk.replace(SLOT, header_slot(False)) + '\n'
open(os.path.join(ROOT, 'out', 'wordpress', 'phoenix-work-block.html'), 'w').write(wwp)
print('work preview', len(wpreview), 'work wp', len(wwp))
