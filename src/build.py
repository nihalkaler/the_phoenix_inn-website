"""Build the Phoenix Inn homepage: a standalone preview and a WordPress Custom HTML block."""
import re, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from menus import MENUS, PDF_DIR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(*parts):
    """Read a source file as UTF-8 (on Windows Python would otherwise guess the wrong encoding)."""
    with open(os.path.join(ROOT, *parts), encoding='utf-8') as f:
        return f.read()

def write(text, *parts):
    """Write a built file as UTF-8 with plain \\n line endings, so the output is the same on Windows, Mac and Linux."""
    path = os.path.join(ROOT, *parts)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)

def fill(template, subs):
    """Swap each {{NAME}} for its value, and stop if any placeholder is left over."""
    for k, v in subs.items():
        template = template.replace('{{' + k + '}}', v)
    left = re.findall(r'\{\{[A-Z_]+\}\}', template)
    assert not left, left
    return template

A = lambda p: read('assets', p)
UP = "https://www.phoenixinnhw.co.uk/wp-content/uploads/"
PH = "https://i0.wp.com/www.phoenixinnhw.co.uk/wp-content/uploads/"
BOOK_URL = "https://www.phoenixinnhw.co.uk/reservations/"
BOOK_PAGE = "/reservations/"  # the Book a table page
LOGO = "/wp-content/uploads/2026/12/phoenix-logo-white.png"  # white phoenix mark, coloured with CSS (mask)
SPRIG = "/wp-content/uploads/2026/12/phoenix-sprig.png"  # white leaf divider, coloured with CSS (mask)
VOUCHER_URL = "https://thephoenixinn-inbuild-ksjdfh.giftpro.co.uk/vouchers/treat-someone-to-a-treat/"  # GiftPro voucher shop (opens in a new tab)
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600'
         '&amp;family=Jost:wght@400;500&amp;display=swap">')
# the other pages' title bands use italic Cormorant; the site name in the header and footer is Playfair Display on every page
FONTS_PAGE = (FONTS.replace('0,500;0,600', '0,500;0,600;1,500')
                   .replace('&amp;display=swap', '&amp;family=Playfair+Display:wght@600&amp;display=swap'))
# the homepage menus also use Old Standard TT (closest free match to Miller Display in the printed menus) and Cinzel for their headings;
# the hero title uses Playfair Display
FONTS_HOME = FONTS.replace('&amp;display=swap', '&amp;family=Cinzel:wght@600&amp;family=Old+Standard+TT:ital,wght@0,400;1,400&amp;family=Playfair+Display:wght@600&amp;display=swap')

ART = A('phoenix-art.svg').replace('<svg ', '<svg role="img" aria-hidden="true" ', 1)

# faint repeating logo pattern, like the sister sites: an uploaded tile (two small phoenixes, 84 x 140 at 2x)
PATTERN = "/wp-content/uploads/2026/12/phoenix-pattern.png"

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

# ---------------------------------------------------------------- Our menus (homepage)
# One printed-menu sheet: the list of menus across the top chooses the menu, and one menu shows at a time (Main Menu
# first). Dishes, prices, PDFs and the names in the list all come from src/menus.py.
MENU_GROUPS = [("food", "Food"), ("drinks", "Drinks"), ("xmas", "Christmas")]

def menu_index():
    """The list of menus across the top of the sheet: one button per menu, in three short groups.
    Each group's name is a button too: on phones the script turns the three names into tabs (Food, Drinks, Christmas)."""
    out = []
    for g, label in MENU_GROUPS:
        links = ''.join(f'<button class="phx-ilink" type="button" data-menu="{m["id"]}" aria-controls="phx-menu-{m["id"]}" '
                        f'aria-pressed="{"true" if m is MENUS[0] else "false"}">{m.get("short", m["title"])}</button>'
                        for m in MENUS if m['group'] == g)
        out.append(f'          <div class="phx-igroup{" phx-igroup--xmas" if g == "xmas" else ""}" id="phx-igroup-{g}" role="group" aria-label="{label}">'
                   f'<button class="phx-ilabel" type="button" aria-controls="phx-igroup-{g}" aria-hidden="true" disabled>{label}</button>{links}</div>')
    return '\n'.join(out)

def menu(m):
    """One menu: its title, intro and buttons, then the courses (the script turns each course heading into a fold-away button for phones)."""
    region = m['id'] in ('wine', 'gin')
    secs = [FWW_BOX] if m.get('fww') else []
    for s in m['sections']:
        h = f'<div class="phx-sec"><h4>{s["title"]}</h4>'
        if s.get('note'): h += f'<p class="phx-secnote">{s["note"]}</p>'
        if s['items']:
            h += f'<ul class="phx-items{" phx-items--cols" if s.get("cols") else ""}">' + ''.join(item(i, region) for i in s['items']) + '</ul>'
        secs.append(h + '</div>')
    foot = '<p class="phx-key"><b class="phx-s">S</b> also served on Sundays</p>' if m.get('key') == 'sunday' else ''
    lines = m.get('footer', [])
    if lines or foot:
        notes = ''.join(f'<p>{l}</p>' for l in lines)
        if len(lines) > 1:  # two or more notes fold behind one line on phones (the page script closes it there)
            notes = '<details class="phx-notes" open><summary>Allergy information and notes</summary>' + notes + '</details>'
        foot = '<div class="phx-panelfoot">' + foot + notes + '</div>'
    intro = f'<p class="phx-intro">{m["intro"]}</p>' if m.get('intro') else ''
    return (f'        <div class="phx-m" id="phx-menu-{m["id"]}" data-menu="{m["id"]}" data-group="{m["group"]}" role="region" aria-label="{m["title"]}"'
            f'{"" if m is MENUS[0] else " hidden"}>'
            f'<div class="phx-mhead"><p class="phx-eyebrow">{m["eyebrow"]}</p><h3>{m["title"]}</h3><i class="phx-sprig" aria-hidden="true"></i>{intro}'
            f'<div class="phx-btns phx-mbtns"><a class="phx-btn phx-btn--ink" href="{PDF_DIR}{m["pdf"]}" target="_blank" rel="noopener">Download PDF</a>'
            f'<a class="phx-btn phx-btn--ember" href="{BOOK_PAGE}">Book a table</a></div></div>'
            f'<div class="phx-dishes{" is-region" if region else ""}"><div class="phx-filterslot"></div>' + ''.join(secs) + foot + '</div></div>')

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


# ---------------------------------------------------------------- Homepage
block = fill(read('src', 'template.html'), {
    "PATTERN": PATTERN, "LOGO": LOGO, "SPRIG": SPRIG,
    "ART": ART, "UP": UP, "PH": PH, "BOOK_URL": BOOK_URL, "VOUCHER_URL": VOUCHER_URL,
    "MENU_INDEX": menu_index(), "MENU_LIST": '\n'.join(menu(m) for m in MENUS),
    "GALLERY": gallery, "HOURS": hours, "BOOK_PAGE": BOOK_PAGE})


HOME_COMMENT = """<!--
  THE PHOENIX INN · homepage 
-->
"""

# Links inside the homepage point at its own sections (#phx-menus). Used on any other page, they need the homepage
# address in front (/#phx-menus). book_to_form: on the booking page, Book links jump to the form instead.
HOME = "/"
SECTIONS = ('menus', 'christmas', 'whatson', 'about', 'gallery', 'vouchers')
def relink(h, book_to_form=False):
    for sec in SECTIONS:
        h = h.replace(f'href="#phx-{sec}"', f'href="{HOME}#phx-{sec}"')
    if book_to_form:
        h = h.replace(f'href="{BOOK_PAGE}"', 'href="#phx-book"')
    return h.replace('href="#phx"', f'href="{HOME}"').replace('back to top', 'home page')

def between(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i)]

# ---------------------------------------------------------------- Shared site header and footer (Twenty Twenty-Five parts)
# Since 16 Dec 2026 the site runs the block theme Twenty Twenty-Five. The header and the footer are the theme's own
# "Header" and "Footer" template parts (Appearance > Editor > Patterns), shown on every page and post, so the WordPress
# version of each page holds neither. build.py makes both parts from this template (out/wordpress/phoenix-theme-header.html
# and phoenix-theme-footer.html). Local previews still get the header and footer inline so they render on their own.
HDR = re.compile(r'\.phx-(top|brand|burger|nav\b|hd-)')
_css = re.search(r'<style>(.*?)</style>', block, re.S).group(1)
_hbase = _css[_css.index('/* header */'):_css.index('/* hero */')]
_hmedia, _css_new = [], _css.replace(_hbase, '')
for m in re.finditer(r'(@media[^{]+)\{\n(.*?)\n\}', _css, re.S):
    if m.group(0) in _hbase: continue  # already in the header's own styles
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
SITE_HEADER = relink(_hm)  # one header for every page: its links work from anywhere on the site
SLOT = '@@SITE_HEADER@@'
def header_slot(inline):
    """Where the header goes on a page: inline for local previews, nothing on WordPress (the theme's Header part shows it)."""
    return '<style>\n' + HEADER_CSS + '\n</style>\n' + SITE_HEADER if inline else ''
home_block = block.replace(_hm, SLOT)
block = home_block.replace(SLOT, header_slot(True))  # the inline version; the rest of the build reads its styles/footer

def preview(title, fonts, body, style='body{margin:0;background:#fcfaf0}'):
    """A standalone local preview of a page (the WordPress theme's own styles are not there)."""
    return ('<!DOCTYPE html>\n<html lang="en-GB">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n' + fonts + '\n<style>:root{color-scheme:light}' + style + '</style>\n</head>\n<body>\n'
            + body + '\n</body>\n</html>\n')

def publish(name, title, fonts, comment, page, page_wp, style=None):
    """Write a page's local preview (out/preview/) and its WordPress block (out/wordpress/).
    page_wp is the same page without the footer and its styles: on WordPress the theme's Footer part shows it."""
    assert '<!-- wp:' not in page + page_wp and 'phx-foot' not in page_wp
    pv = preview(title, fonts, page.replace(SLOT, header_slot(True)), *([style] if style else []))
    wp = ('<!-- wp:html -->\n' + comment + fonts + '\n' + re.sub(r'\n{3,}', '\n\n', page_wp.replace(SLOT, header_slot(False))).strip('\n')
          + '\n<!-- /wp:html -->\n')
    write(pv, 'out', 'preview', name[0] + '.html')
    write(wp, 'out', 'wordpress', name[1] + '.html')
    return pv, wp


# ---------------------------------------------------------------- The other pages
# Each one shares the homepage's colours, type, header and footer: build.py copies these in from the built homepage.
PHONE, TEL, EMAIL = "01252 842484", "+441252842484", "thephoenixinnhw@gmail.com"

css_all = re.search(r'<style>(.*?)</style>', block, re.S).group(1)
css_base = between(css_all, 'html:has(#phx)', '/* hero */').rstrip()
css_foot = between(css_all, '/* footer, shared by all 4 pages', '\n\n@media').rstrip()
SHARED = re.compile(r'\.phx-(foot|hours|social)')
css_media = []
for m in re.finditer(r'(@media[^{]+)\{\n(.*?)\n\}', css_all, re.S):
    keep = [l for l in m.group(2).split('\n') if SHARED.search(l.split('{')[0])]
    if keep and m.group(0) not in css_foot:  # the footer's hover block is already in css_foot
        css_media.append(m.group(1) + '{\n' + '\n'.join(keep) + '\n}')
FOOTER = between(block, '<footer class="phx-foot"', '</footer>') + '</footer>'

def strip_css(text, base, rule):
    """Take a block of styles (base) and every line inside an @media block whose selector matches rule out of a page's <style>."""
    css = re.search(r'<style>(.*?)</style>', text, re.S).group(1)
    new = css.replace(base, '', 1) if base else css
    for m in re.finditer(r'(@media[^{]+)\{\n(.*?)\n\}', new, re.S):
        lines = m.group(2).split('\n')
        rest = [l for l in lines if not rule.search(l.split('{')[0])]
        if rest == lines: continue
        code = [l for l in rest if l.strip() and not l.strip().startswith('/*')]
        new = new.replace(m.group(0), (m.group(1) + '{\n' + '\n'.join(rest) + '\n}') if code else '', 1)
    return text.replace(css, re.sub(r'\n{3,}', '\n\n', new), 1)

# Homepage: the preview keeps the footer; the WordPress version leaves it (and its styles) to the theme's Footer part
home_wp = strip_css(home_block.replace(FOOTER, ''), css_foot, SHARED)
pv, wp = publish(('index', 'phoenix-homepage-block'), 'The Phoenix Inn homepage', FONTS_HOME, HOME_COMMENT, home_block, home_wp,
                 style='html{scroll-behavior:smooth;scroll-padding-top:80px}body{margin:0;background:#fcfaf0}')
print('preview', len(pv), 'wp', len(wp))

# ---------------------------------------------------------------- The theme's Header and Footer parts
# Each part carries its own colours and base styles (copied from the homepage's, under #phx-hd or #phx-ft), so it works
# on any page or post, not only the new ones. They sit in <header>/<footer> elements of the theme's, so ours become <div>s.
BASE_RULE = re.compile(r'^#phx( \*|\{| h1| a\{| img| button| :focus| svg| \.phx-(logo|sr|wrap|btn)\b)')
def scoped(css, sel):
    return re.sub(r'#phx(?![-\w])', sel, css)
def part_base(sel):
    rules = re.findall(r'^#phx[^{]*\{.*?\}\n', css_base + '\n', re.S | re.M)
    return scoped(''.join(r for r in rules if BASE_RULE.match(r)), sel)
PART_FONTS = FONTS_PAGE  # the header part loads the site's fonts for every page and post
THEME_HEADER = ('<!-- wp:html -->\n<!--\n  THE PHOENIX INN · site header (Twenty Twenty-Five "Header" template part, used on every page and post)\n'
    '  Edit it here: Appearance > Editor > Patterns > Header. Afterwards purge the cache: LiteSpeed Cache > Purge All.\n'
    '  It carries its own fonts, colours and menu script, so it works on any page.\n-->\n' + PART_FONTS + '\n<style>\n'
    + read('src', 'theme-frame.css') + part_base('#phx-hd') + scoped(HEADER_CSS, '#phx-hd')
    + '\n/* the theme part around the header is what stays at the top (above), so the bar itself sits still inside it */\n'
    '#phx-hd .phx-top{position:relative;top:auto;margin:0!important}\n</style>\n<div id="phx-hd">\n'
    + SITE_HEADER.replace('<header class="phx-top">', '<div class="phx-top">', 1).replace('</header>', '</div>') + '\n</div>\n<!-- /wp:html -->\n')
THEME_FOOTER = ('<!-- wp:html -->\n<!--\n  THE PHOENIX INN · site footer (Twenty Twenty-Five "Footer" template part, used on every page and post)\n'
    '  Edit it here: Appearance > Editor > Patterns > Footer. Afterwards purge the cache: LiteSpeed Cache > Purge All.\n'
    '  The opening hours are the table below; the homepage hero reads today\'s hours from it.\n-->\n<style>\n'
    + part_base('#phx-ft') + scoped(css_foot + '\n' + '\n'.join(css_media), '#phx-ft') + '\n</style>\n<div id="phx-ft">\n'
    + relink(FOOTER).replace('<footer class="phx-foot"', '<div class="phx-foot"', 1).replace('</footer>', '</div>')
    + '\n</div>\n<script>\n' + read('src', 'theme-footer-links.js') + '</script>\n<!-- /wp:html -->\n')
for t in (THEME_HEADER, THEME_FOOTER):
    assert '#phx .phx' not in re.search(r'<style>(.*?)</style>', t, re.S).group(1), 'a style left under #phx'
    assert '<header' not in t and '<footer' not in t
write(THEME_HEADER, 'out', 'wordpress', 'phoenix-theme-header.html')
write(THEME_FOOTER, 'out', 'wordpress', 'phoenix-theme-footer.html')
print('theme header', len(THEME_HEADER), 'theme footer', len(THEME_FOOTER))

def page(name, src, title, comment, subs=None, here=None, book_to_form=False):
    """Build one page from src/<src>: shared styles, the header slot and the footer go in for you.
    here: the page's own address, so its footer link is marked as the current page."""
    footer = relink(FOOTER, book_to_form)
    if here:
        footer = footer.replace(f'<a href="{here}">', f'<a href="{here}" aria-current="page">')
    body = fill(read('src', src), {"CSS_BASE": css_base, "CSS_FOOT": css_foot, "CSS_MEDIA": '\n'.join(css_media),
                                   "HEADER": SLOT, "FOOTER": footer, **(subs or {})})
    body_wp = fill(read('src', src), {"CSS_BASE": css_base, "CSS_FOOT": '', "CSS_MEDIA": '',
                                      "HEADER": SLOT, "FOOTER": '', **(subs or {})})
    body_wp = re.sub(r'@media \(max-width:760px\)\{#phx \.phx-footbar\{[^}]*\}\}\n', '', body_wp)  # the footer is the theme's now
    pv, wp = publish(name, title, FONTS_PAGE, comment, body, body_wp)
    print(name[0], 'preview', len(pv), name[0], 'wp', len(wp))

# Book a table: the full ResDiary booking form, a bigger-bookings phone card and directions.
RD_URL = "https://booking.resdiary.com/widget/Standard/ThePhoenixInn1/73714"
MAX_ONLINE, BIG_GROUP = "five", "Six"  # ResDiary takes up to 5 online; change both if that limit changes
page(('book', 'phoenix-book-block'), 'book.html', 'Book a table · The Phoenix Inn', """<!--
  THE PHOENIX INN · Book a table page (new owner, Dec 2026)
  Classic Editor: keep this page in the Code tab (never Visual). The page is one wp:html block. The site header and footer are the theme's Header and Footer (Appearance > Editor > Patterns), shared by every page.
  The booking form is ResDiary's (ThePhoenixInn1 / 73714): its dates, times and party sizes are set in ResDiary.
  Home links point at / (the new homepage is the front page). This page lives at /reservations/.
-->
""", {"RD_URL": RD_URL, "PHONE": PHONE, "TEL": TEL, "EMAIL": EMAIL, "MAX_ONLINE": MAX_ONLINE, "BIG_GROUP": BIG_GROUP},
     book_to_form=True)

# Privacy policy: a placeholder adapted from The Surrey Cricketers' policy (pub name, company, registered office,
# company number and pub address changed).
page(('privacy', 'phoenix-privacy-block'), 'privacy.html', 'Privacy Policy · The Phoenix Inn', """<!--
  THE PHOENIX INN · Privacy policy page (new owner, Dec 2026)
  Classic Editor: keep this page in the Code tab (never Visual). The page is one wp:html block. The site header and footer are the theme's Header and Footer (Appearance > Editor > Patterns), shared by every page.
  Text adapted from The Surrey Cricketers' policy. Linked from the footer on every new page.
-->
""", here='/privacy-policy/')

# Work with us: wording copied from The Surrey Cricketers' Work with us page with the pub name and email changed.
page(('work', 'phoenix-work-block'), 'work.html', 'Work with us · The Phoenix Inn', """<!--
  THE PHOENIX INN · Work with us page (Dec 2026)
  Classic Editor: keep this page in the Code tab (never Visual). The page is one wp:html block. The site header and footer are the theme's Header and Footer (Appearance > Editor > Patterns), shared by every page.
  Wording copied from The Surrey Cricketers' Work with us page. Linked from the footer on every new page.
-->
""", {"EMAIL": EMAIL}, here='/work-with-us/')
