# Three header ideas, injected into the homepage preview for screenshots only.
LOGO_A = '<a class="phx-brand" href="#phx" aria-label="The Phoenix Inn, back to top"><i class="phx-logo" aria-hidden="true"></i><span><b>THE PHOENIX INN</b><small>Pub &amp; dining &middot; Hartley Wintney</small></span></a>'
BURGER = '<button class="phx-burger" type="button" aria-label="Open the site menu"><span></span></button>'
MENUBTN = '<button class="hx-menu" type="button" aria-label="Open the site menu"><i></i><em>Menu</em></button>'
BOOK = '<a class="phx-btn phx-btn--ember hx-book" href="/reservations/">Book a table</a>'
LINKS = '<nav class="hx-links" aria-label="Main"><a href="#phx-menus">Menus</a><a href="#phx-christmas">Christmas</a><a href="#phx-whatson">What&rsquo;s on</a><a href="#phx-gallery">Gallery</a><a href="#">Gift vouchers</a></nav>'
PHONE_SVG = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

COMMON = '''
#phx .phx-top .hx-book{white-space:nowrap}
#phx .hx-links{display:flex;gap:clamp(18px,2.2vw,30px);font:500 12.5px/1 var(--sans);letter-spacing:.16em;text-transform:uppercase}
#phx .hx-links a{padding:8px 0;border-bottom:1px solid transparent}
#phx .hx-links a:hover{color:var(--ember);border-color:currentColor}
#phx .hx-menu{display:inline-flex;align-items:center;gap:10px;min-height:42px;padding:0 16px 0 14px;border:1.5px solid var(--line);border-radius:999px;font:500 12px/1 var(--sans);letter-spacing:.16em;text-transform:uppercase}
#phx .hx-menu i{position:relative;display:block;width:16px;height:1.5px;background:currentColor;box-shadow:0 -5px 0 currentColor,0 5px 0 currentColor}
#phx .hx-menu em{font-style:normal}
@media (max-width:1099px){#phx .hx-links{display:none}}
@media (max-width:379px){#phx .phx-top .phx-brand b{font-size:13.5px!important;letter-spacing:.1em!important}}
@media (max-width:760px){
  #phx .phx-top .phx-brand .phx-logo{display:none}
  #phx .phx-top .phx-brand b{font-size:14.5px;letter-spacing:.12em}
  #phx .phx-top .hx-book{min-height:40px;padding:0 13px;font-size:11.5px;letter-spacing:.11em}
  #phx .phx-top .phx-burger{width:40px;height:40px}
  #phx .hx-menu{padding:0;width:40px;justify-content:center}
  #phx .hx-menu em{display:none}
  #phx .phx-top>.phx-wrap,#phx .phx-top .hx-main{gap:8px}
  #phx .phx-top-r{gap:8px}
}
'''

OPTIONS = {
 'A': {
  'title': 'Option A: info strip on top',
  'blurb': 'A thin dark strip with today’s opening hours, phone number and address. Below it, the name on the left, the main links in the middle (on computers) and Book a table on the right. The menu button opens the same full list as now.',
  'html': f'''<header class="phx-top hA">
  <div class="hA-strip"><div class="phx-wrap"><span><b>Open today</b> 12 noon &ndash; 10pm</span><span class="hA-r"><a href="#">{PHONE_SVG}01252 842484</a><span class="hA-addr">&middot;&nbsp; Phoenix Green, Hartley Wintney</span></span></div></div>
  <div class="phx-wrap hx-main">{LOGO_A}{LINKS}<div class="phx-top-r">{BOOK}{BURGER}</div></div>
</header>''',
  'css': COMMON + '''
#phx .hA-strip{background:var(--deep);color:#e9dfc9;font:500 11.5px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase}
#phx .hA-strip .phx-wrap{display:flex;justify-content:space-between;align-items:center;min-height:34px;gap:14px}
#phx .hA-strip b{color:var(--gold);font-weight:500;margin-right:6px}
#phx .hA-strip a,#phx .hA-r{display:inline-flex;align-items:center;gap:7px}
#phx .hA-r{gap:0}
#phx .hA-addr{margin-left:8px}
#phx .hA-strip svg{display:inline-block;color:var(--gold)}
#phx .hx-main{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:72px}
@media (max-width:760px){#phx .hA-addr{display:none}#phx .hA-strip{font-size:10.5px;letter-spacing:.1em}#phx .hx-main{min-height:62px}}
'''},
 'B': {
  'title': 'Option B: one clean bar',
  'blurb': 'The closest to what you have now, tidied up. The name on the left, and on the right Book a table (full words on phones too) and a “Menu” button that opens the same list as now. No extra links.',
  'html': f'''<header class="phx-top hB">
  <div class="phx-wrap">{LOGO_A}<div class="phx-top-r">{BOOK}{MENUBTN}</div></div>
</header>''',
  'css': COMMON + '''
#phx .hB{border-bottom:0;box-shadow:inset 0 -1px 0 var(--line),inset 0 -4px 0 rgba(252,250,240,.96),inset 0 -5px 0 rgba(150,118,60,.35)}
#phx .hB>.phx-wrap{min-height:78px}
@media (max-width:760px){#phx .hB>.phx-wrap{min-height:64px}}
'''},
 'C': {
  'title': 'Option C: dark bar with links',
  'blurb': 'A deep plum bar like the footer, with the name in cream on the left, the main links across the middle (on computers), and the orange Book a table standing out on the right. The menu button opens the same list as now.',
  'html': f'''<header class="phx-top hC">
  <div class="phx-wrap hx-main">{LOGO_A}{LINKS}<div class="phx-top-r">{BOOK}{BURGER}</div></div>
</header>''',
  'css': COMMON + '''
#phx .hC{background:rgba(44,33,39,.97);color:#f4ebd3;border-bottom:1px solid rgba(220,195,150,.25)}
#phx .hC .phx-brand{color:#f4ebd3}
#phx .hC .phx-brand small{color:var(--gold)}
#phx .hC .phx-brand .phx-logo{color:var(--ember)}
#phx .hC .hx-links a:hover{color:var(--gold)}
#phx .hC .phx-burger{border-color:rgba(244,235,211,.35)}
#phx .hC .phx-burger span{background:#f4ebd3;box-shadow:0 -6px 0 #f4ebd3,0 6px 0 #f4ebd3}
#phx .hx-main{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px}
@media (max-width:760px){#phx .hx-main{min-height:64px}}
'''},
}
