# The Phoenix Inn website: working notes

Handover notes for Claude Code. Last updated 17 Dec 2026. Live state as of the push on 17 Dec 2026 (all the 16–17 Dec work: hero, Christmas, menus sheet, booking card, new footer).

**16 Dec 2026: the site's theme was changed to Twenty Twenty-Five** (it was the Canape child theme "60MinuteWebsiteChallenge"). Since then:
- The **header** and **footer** are the theme's own template parts, `twentytwentyfive//header` and `twentytwentyfive//footer` (Appearance > Editor > Patterns > Header / Footer). They show on every page and post, old ones included.
- The 4 new pages hold neither: each is one `<!-- wp:html -->` block with no Canape CSS. Synced pattern 2248 ("Site header") is no longer used anywhere.
- `build.py` writes both parts (`out/wordpress/phoenix-theme-header.html`, `phoenix-theme-footer.html`). Each carries its own copy of the colours and base styles, under `#phx-hd` / `#phx-ft`. The Twenty Twenty-Five frame fixes are in `src/theme-frame.css` (header part). The footer's link script is in `src/theme-footer-links.js`: it keeps homepage links on the page, sends Book links to the form on /reservations/, marks the current page's footer link and sets the year.
- The homepage hero reads today's hours from the footer table (`#phx-hours`). On WordPress the footer comes after the page, so that script waits for DOMContentLoaded.

- **Site:** https://www.phoenixinnhw.co.uk (Black Peppercorn Pubs). Admin is at `/wp-admin/`.
- **Look:** styled to match Surrey Cricketers and Four Horseshoes.
- **Owner:** Nihal builds these sites. Never add Claude credit lines (`Co-Authored-By`, `Claude-Session`) to commits. Commits are authored as him.
- **Sign-in:** never type passwords. If the WordPress session has expired, ask Nihal to sign in himself.

---

## 1. Site facts

| What | Value |
|---|---|
| Theme | Classic theme, child theme **"60MinuteWebsiteChallenge"** of `canape-wpcom`. The theme's own header, hero, widgets and footer are hidden on the new pages by CSS (`body:has(#phx) …{display:none}`). |
| Editor | Classic Editor. Keep the new pages in the **Code** tab, never Visual. |
| Cache | **LiteSpeed Cache.** Saving a page purges that page. Anything site-wide (the theme's Header and Footer parts, the site icon) needs **LiteSpeed Cache → Purge All** in the admin bar. |
| SEO | Yoast. Page titles and descriptions are set in each page's Yoast box. |
| Phone | 01252 842484 (`tel:+441252842484`) |
| Email | **thephoenixinnhw@gmail.com**. Changed site-wide on 13 Dec; it was thephoenixhw@gmail.com, and festive@/izzy@ before that. |
| Address | The Phoenix Inn, Phoenix Green, London Rd, Hartley Wintney, Hook RG27 8RT |
| Company (privacy policy) | Black Peppercorn Pubs Ltd, 54A Church Road, Ashford, Middlesex, TW15 2TS, company no. 17481824 |
| Gift vouchers | https://thephoenixinn-inbuild-ksjdfh.giftpro.co.uk/vouchers/treat-someone-to-a-treat/ (opens in a new tab) |

### Pages and other WordPress items

The fingerprint column is the first 16 hex characters of the SHA-256 of `content.raw`, after converting `\r\n` to `\n`, **keeping the final newline** (WordPress keeps it). All values below include it (except the unused 2248).

| ID | URL / where | What | Fingerprint (last push) |
|---|---|---|---|
| 2088 | `/` | Homepage | `f197bdc93bc13840` (29 Dec, New Year banner, with final newline) |
| 2116 | `/reservations/` | Book a Table (ResDiary form) | `877410118a6686d1` (17 Dec pm, with final newline) |
| 2156 | `/privacy-policy/` | Privacy Policy, set as WordPress's privacy page | `2bae1d188f245722` (17 Dec pm, with final newline) |
| 2214 | `/work-with-us/` | Work With Us | `d3d71ecfc7c54cdb` (17 Dec pm, with final newline) |
| `twentytwentyfive//header` | Appearance → Editor → Patterns → **Header** | Theme template part: the whole site header | `59306cf070b05757` (29 Dec, with final newline) |
| `twentytwentyfive//footer` | Appearance → Editor → Patterns → **Footer** | Theme template part: the whole site footer | `6a61de702aa778fa` (29 Dec, with final newline) |
| 2248 | Appearance → Patterns → "Site header" | Old synced pattern, **unused since 16 Dec** (left in place) | `a08a0da43c9e03f2` |
| `widget_contact_info-3` | old theme sidebar | Contact widget, email updated | |

**Media**
- **Logo:** `/wp-content/uploads/2026/12/phoenix-logo-white.png`. A white image, coloured with a CSS mask.
- **Leaf divider:** `phoenix-sprig.png` (media 2192), also masked.
- **Background pattern:** `phoenix-pattern.png`.
- **Site icon:** media 2184.
- **Menu PDFs:** all in `/wp-content/uploads/2026/12/`:
  - `PHOENIX-WEB-MENU.pdf`
  - `PHOENIX-KIDS-26-1.pdf`
  - `The-Pheonix_Wine-List_140x297mm-8pp-1.pdf`
  - `The-Phoenix-Inn-FT1276-2.pdf`
  - `PHOENIX-XMAS-DAY-26-2-1.pdf`
  - `PHOENIX-BOXING-DAY-26-2-1.pdf`
  - `Phoenix-Inn-Sandwich-Menu.pdf` (media 2239)
  - `Phoenix_Inn_Steak_Night_Final_A5.pdf` (media 2238)
- **Older festive PDF:** `/2026/10/PHOENIX-FESTIVE-MENU-26.pdf` is also in the library.

---

## 2. How the pages are built and edited

- **Page structure (since 16 Dec):** each new page is one `<!-- wp:html -->` block of self-contained HTML, CSS and JS inside `<div id="phx" class="phx">`, with no header or footer: those are the theme's Header and Footer parts (see the top of these notes). The old split around `<!-- wp:block {"ref":2248} /-->` is gone.
- **Source files:** these lived in the chat workspace at `/home/claude/phoenix/`, not on Nihal's computer. Ask for them if needed.
  - `src/template.html`: the homepage, the source of the shared CSS and footer.
  - `src/menus.py`: the menu data (11 menus).
  - `src/build.py`: builds every page and the theme's Header and Footer parts.
  - `src/book.html`, `src/privacy.html`, `src/work.html`
  - `qa/`: Playwright screenshot and check scripts.
- **Build:** `python src/build.py` (from `site/`) writes the local previews to `out/preview/` (header and footer inline) and the WordPress versions to `out/wordpress/`: `phoenix-{homepage,book,privacy,work}-block.html` (no header or footer) and `phoenix-theme-header.html` / `phoenix-theme-footer.html`.
- **Pushing changes:** use the REST API from a signed-in browser tab.
  1. Get a nonce from `/wp-admin/admin-ajax.php?action=rest-nonce`.
  2. `GET /wp-json/wp/v2/pages/{id}?context=edit&_fields=content`, then convert `\r\n` to `\n`.
  3. **Check the fingerprint before changing anything.**
  4. Apply exact string replacements, each one unique, and check the fingerprint after.
  5. `POST {content}`, then read it back and check again.
  - **Header and footer:** use `/wp-json/wp/v2/template-parts/twentytwentyfive//header` (and `//footer`), same GET/POST.
  - **Big files without pasting them:** add a hidden `<input type=file>` to the signed-in admin page with JS, set a local JSON bundle on it with the browser pane's file upload tool, read it with `file.text()`, then POST each piece and read it back (done 17 Dec). The browser pane can't fetch `localhost` from the live site.
  - **Payload size:** keep each JS call to about 16 KB or less; 64 KB in one call fails.
- **If the "before" fingerprint doesn't match,** someone edited the page in WordPress. Diff it, keep their change, and rebuild on top of it. This happened on 15 Dec: Nihal shortened the homepage's top comment to `THE PHOENIX INN · homepage `, and `build.py` now uses that.
- **Media uploads:** small files can be sent via REST `POST /wp/v2/media` with FormData. Large files such as PDFs: ask Nihal to drag them into Media → Add New, then find them with `/wp-json/wp/v2/media?mime_type=application/pdf`.
- **After editing the Header or Footer part:** run LiteSpeed **Purge All**.

---

## 3. Decisions made

**Brand and look**
- **Logo:** an uploaded white PNG used everywhere and coloured with a CSS mask. The site icon is orange.
- **Pub name** in the header and footer: **Playfair Display 600**.
- **Background pattern and leaf divider:** uploaded images instead of inline SVG.
- **Colours:** cream `#fcfaf0`, ink `#4a3a40`, deep plum `#2c2127`, ember `#ce4720`, gold `#dcc396`. These are the `--` variables on `#phx`.

**Header** (redesigned 15 Dec as "option B, dark")
- **Layout:** a single dark plum bar (`var(--deep)`). The pub name sits on the left in cream with the gold tagline "Pub & dining · Hartley Wintney". The ember logo shows above 520px.
- **Book a table:** an ember button, always the full words, phones included. This replaces the earlier "Book" on mobile.
- **Menu button:** a pill with a burger icon and the word "MENU". At 760px and below it shows the icon only. It opens the same 8-link list as before, now on a dark background.
- **Behaviour:**
  - Sticky.
  - **Solid background, with no blur**, plus `transform:translateZ(0)`. Both are there to stop the jitter Nihal saw while scrolling on his phone.
  - At 600px and below it sticks at `top:0`, because the WordPress admin bar scrolls away on phones.
- **Shared:** it lives in one synced pattern (ID 2248), so all 4 pages show the same header.
  - **Header links** are absolute (`/#phx-menus`, `/reservations/`, …).
  - **Homepage script:** rewrites `/#x` to `#x` and `/` to `#phx`, so links stay on the page.
  - **Book a Table script:** points the header's Book links to `#phx-book` and Find us to `#phx-directions`.
- **Earlier fix:** header nav selector bug, `#phx .phx-top>.phx-wrap` (child combinator).

**Footer**
- **Layout (17 Dec, direction A "the visit card", local only):** replaced the Four Horseshoes-style 4 columns. Left: "Find us", the address set large in Cormorant, then two tap tiles (Call us 01252 842484, Google Maps / Get directions), the email and Facebook / Instagram. Right: the hours table on a `--deep2` panel, with today's row picked out (gold day, orange bar, `aria-current="date"`) by a small script inside the footer, so it works on all 4 pages. Then a strip with the small gold logo and name plus the two buttons, then the links in sentence case. One column at 900px and below; on phones the phone number is about 190px into the footer (it was about 600px). Every footer link is at least 44px tall. Keep `.phx-hours tbody tr` with the day as the first cell: the hero reads today's hours from it. The old layout's comparison page is `out/preview/footer-options.html` (not in git). Known limit: an email much longer than the current one would not fit on one line on a 320px phone.
- **Email on one line:** `nowrap` keeps the address unbroken.
- **Links:** Home, Menus, Christmas, What's on, Gallery, Vouchers (GiftPro, new tab), Contact, **Work with us**, **Privacy policy**. The current page's link gets `aria-current`.
- **Buttons:** Book a table, and Gift vouchers (GiftPro).

**Menus** (homepage "Our menus": this is option 1, the live one. Option 2, a menu reader, is saved on branch `menus-option-2`; see "Menus redesign, option 2" below.)
- **Food:** main, sandwiches, steak, puddings, kids. **Drinks:** cocktails, wine, gin. **Christmas:** festive, Christmas Day, Boxing Day.
- **Card labels** use option D: **Cormorant Garamond 600 capitals**. One long word such as SANDWICHES gets `.phx-long`, with tighter spacing on phones.
- **Christmas menus** use the claret theme (`.phx-panel--xmas`, option B).
- **Fold-away sections** on phones (760px and below). On desktop the fold buttons are disabled.
- **Sandwich Menu and Steak Night** were added 13 Dec, typed **exactly as printed** on the PDFs.
  - **Prices:** Steak Night's 10oz rump is £29.50; the main menu's is £25.50.
  - **Wording:** "Pigs in Blanket" is kept as printed.
  - **Card headings:** the Sandwich card says "Something lighter" (serving times unknown); the Steak Night card says "Every Thursday".
- **What's on, Thursday:** "A 32oz tomahawk to share with a bottle of wine for £85, or steaks from £26, all served with chunky chips, onion rings & dressed salad." It's followed by a "See the menu →" link (`data-open="steak"`) that opens the Steak Night panel.

**Pages**
- **Privacy Policy:** built from Surrey's policy with the Phoenix and Black Peppercorn details, the new email, 2026, and an effective date of 2 December 2026. Wikipedia and Google Analytics are linked. It's indexable and set as the WordPress privacy page.
- **Work With Us:** Surrey's wording copied with the pub name changed.
  - The CV button is `mailto:thephoenixinnhw@gmail.com?subject=CV – Working at The Phoenix Inn`.
  - Yoast title: "Work With Us - The Phoenix Inn Hartley Wintney". The Yoast description is set.
- **Book a Table:** removed the floating "Book a table" button site-wide.

---

## 4. Final code and CSS (key parts)

### 4.1 Site header (was pattern 2248; since 16 Dec the theme's Header part, built by build.py under `#phx-hd`). Older copy below, for reference
```html
<!-- wp:html -->
<!--
  THE PHOENIX INN · site header (shared by Home, Book a Table, Privacy Policy and Work With Us)
  Edit it here and every page changes. Afterwards, purge the cache: LiteSpeed Cache > Purge All (top bar).
  The menu button is opened and closed by a short script on each page: keep the class names phx-burger and phx-nav.
-->
<style>
/* header */
/* a solid dark bar that stays put: no see-through blur, and its own layer so it doesn't shake while scrolling on phones */
#phx .phx-top{position:sticky;top:var(--wp-admin--admin-bar--height,0px);z-index:50;background:var(--deep);color:#f4ebd3;border-bottom:1px solid rgba(220,195,150,.24);-webkit-transform:translateZ(0);transform:translateZ(0)}
#phx .phx-top>.phx-wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px}
#phx .phx-brand{display:flex;align-items:center;gap:12px;color:#f4ebd3}
#phx .phx-brand .phx-logo{width:24px;height:51px;color:var(--ember);flex:none}
#phx .phx-brand b{display:block;font:600 19px/1 "Playfair Display",Georgia,serif;letter-spacing:.18em;white-space:nowrap}
#phx .phx-brand small{display:block;font:500 10px/1 var(--sans);letter-spacing:.26em;text-transform:uppercase;color:var(--gold);margin-top:7px;white-space:nowrap}
#phx .phx-top-r{display:flex;align-items:center;gap:10px}
#phx .phx-top .phx-btn{min-height:42px;padding:0 20px;white-space:nowrap}
#phx .phx-burger{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-width:44px;height:44px;padding:0 18px 0 16px;border-radius:999px;border:1.5px solid rgba(244,235,211,.32);color:#f4ebd3;transition:background .2s,border-color .2s}
#phx .phx-burger:hover{background:rgba(244,235,211,.08);border-color:rgba(244,235,211,.55)}
#phx .phx-burger span{position:relative;display:block;width:18px;height:1.5px;background:currentColor;box-shadow:0 -6px 0 currentColor,0 6px 0 currentColor}
#phx .phx-burger em{font:500 12px/1 var(--sans);font-style:normal;letter-spacing:.16em;text-transform:uppercase}
#phx .phx-burger[aria-expanded=true] span{box-shadow:none;transform:rotate(45deg)}
#phx .phx-burger[aria-expanded=true] span::after{content:"";position:absolute;left:0;top:0;width:18px;height:1.5px;background:currentColor;transform:rotate(90deg)}
#phx .phx-nav{border-top:1px solid rgba(220,195,150,.18);background:var(--deep)}
#phx .phx-nav[hidden]{display:none}
#phx .phx-nav ul{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px 24px;padding:20px 0 26px}
#phx .phx-nav a{display:flex;align-items:center;min-height:52px;font:500 clamp(24px,2.4vw,30px)/1.1 var(--serif);color:#f4ebd3;border-bottom:1px solid rgba(244,235,211,.14)}
#phx .phx-nav a:hover{color:var(--gold)}
@media (max-width:760px){
  #phx .phx-brand small{display:none}
  #phx .phx-nav ul{grid-template-columns:repeat(2,minmax(0,1fr));gap:0 20px;padding:10px 0 18px}
  #phx .phx-nav a{font-size:23px}
  #phx .phx-brand b{font-size:14.5px;letter-spacing:.12em}
  #phx .phx-top>.phx-wrap{min-height:64px;gap:8px}
  #phx .phx-top-r{gap:8px}
  #phx .phx-top .phx-btn{min-height:40px;padding:0 13px;font-size:11.5px;letter-spacing:.11em}
  #phx .phx-burger{width:40px;min-width:40px;height:40px;padding:0}
  #phx .phx-burger em{display:none}
}
@media (max-width:520px){
  #phx .phx-brand .phx-logo{display:none}
}
@media (max-width:600px){
  #phx .phx-top{top:0}
}
@media (max-width:389px){
  #phx .phx-brand b{font-size:13.5px;letter-spacing:.1em}
  #phx .phx-top .phx-btn{padding:0 12px}
}
@media (max-width:359px){
  #phx .phx-brand b{font-size:13px;letter-spacing:.09em}
  #phx .phx-top .phx-btn{padding:0 11px;font-size:11px;letter-spacing:.08em}
}
</style>
<header class="phx-top">
  <div class="phx-wrap">
    <a class="phx-brand" href="/" aria-label="The Phoenix Inn, home page">
      <i class="phx-logo" aria-hidden="true"></i>
      <span><b>THE PHOENIX INN</b><small>Pub &amp; dining &middot; Hartley Wintney</small></span>
    </a>
    <div class="phx-top-r">
      <a class="phx-btn phx-btn--ember" href="/reservations/">Book a table</a>
      <button class="phx-burger" type="button" aria-expanded="false" aria-controls="phx-nav" aria-label="Open the site menu"><span></span><em>Menu</em></button>
    </div>
  </div>
  <nav class="phx-nav" id="phx-nav" hidden aria-label="Site">
    <ul class="phx-wrap">
      <li><a href="/#phx-menus">Our menus</a></li>
      <li><a href="/#phx-christmas">Christmas</a></li>
      <li><a href="/#phx-whatson">What&rsquo;s on</a></li>
      <li><a href="/#phx-about">About the pub</a></li>
      <li><a href="/#phx-gallery">Gallery</a></li>
      <li><a href="https://thephoenixinn-inbuild-ksjdfh.giftpro.co.uk/vouchers/treat-someone-to-a-treat/" target="_blank" rel="noopener">Gift vouchers</a></li>
      <li><a href="#phx-find">Find us</a></li>
      <li><a href="/reservations/">Book a table</a></li>
    </ul>
  </nav>
</header>
<!-- /wp:html -->
```

Header link fixes in the page scripts. These sit after the burger and nav handlers in each page's script.
```js
// homepage (src/template.html): keep the shared header's links on this page
root.querySelectorAll('.phx-top a[href^="/#"]').forEach(a => a.setAttribute('href', a.getAttribute('href').slice(1)));
root.querySelectorAll('.phx-top a[href="/"]').forEach(a => a.setAttribute('href', '#phx'));

// Book a Table (src/book.html): Book a table jumps to the form, Find us to the directions
root.querySelectorAll('.phx-top a[href="/reservations/"]').forEach(a => a.setAttribute('href', '#phx-book'));
root.querySelectorAll('.phx-top a[href="#phx-find"]').forEach(a => a.setAttribute('href', '#phx-directions'));
```
**From 16 Dec (in the source; live once pushed):** the Menu button's script lives at the bottom of the header itself, so it's in the pattern, and the pages no longer carry their own copy. It also closes on Escape or a tap outside, and its label switches between "Open" and "Close the site menu". It's written without a `<`, which WordPress would garble. The section above shows the pattern as it was on 15 Dec; `out/wordpress/phoenix-header-pattern.html` is the current one.

### 4.2 Footer (shared by all 4 pages)
The CSS below is the old 4-column footer (replaced on the live site on 17 Dec). The new one is in `src/template.html`, starting `/* footer, shared by all 4 pages`; `build.py` copies it into the other pages from that comment.
```css
#phx .phx-foottop{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.8fr) minmax(0,1fr) minmax(0,1.45fr);gap:40px 32px;padding-bottom:56px}
/* keep the email address on one line */
#phx .phx-footcol a[href^="mailto:"]{white-space:nowrap;overflow-wrap:normal;word-break:normal}
@media (max-width:1100px){ #phx .phx-foottop{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:760px){  #phx .phx-foottop{grid-template-columns:minmax(0,1fr);gap:34px;padding-bottom:40px} }
```

### 4.3 Menu card labels (homepage)
```css
#phx .phx-plate b{display:block;font:600 clamp(19px,2vw,24px)/1.15 var(--serif);letter-spacing:.18em;text-transform:uppercase;text-align:center;padding-left:.18em}
/* inside the ≤600px block */
  #phx .phx-plate b{font-size:clamp(16px,4.6vw,18px)}
  #phx .phx-plate b.phx-long{letter-spacing:.06em;padding-left:.06em}
/* inside the ≤359px block */
  #phx .phx-plate b{font-size:16px;letter-spacing:.12em;padding-left:.12em}
  #phx .phx-plate b.phx-long{font-size:14.5px;letter-spacing:.06em;padding-left:.06em}
```
`build.py` adds `class="phx-long"` when a card label is one word of 10 or more letters. The `PLATE` labels are "The Menu", "Sandwiches", "Steak Night", "Puddings", "Little Ones" and so on.

### 4.4 What's on: Steak Night link
```html
<article class="phx-day"><small>Thursday</small><h3>Steak Night</h3><p>A 32oz tomahawk to share with a bottle of wine for <strong>&pound;85</strong>, or steaks from <strong>&pound;26</strong>, all served with chunky chips, onion rings &amp; dressed salad.</p><a class="phx-daylink" href="#phx-menu-steak" data-open="steak">See the menu &rarr;</a></article>
```
```css
#phx .phx-daylink{display:inline-block;margin-top:14px;font-size:15px;font-weight:500;letter-spacing:.04em;color:var(--gold);border-bottom:1px solid rgba(220,195,150,.5)}
#phx .phx-daylink:hover{color:#fff}
```

### 4.5 New menu entries (`src/menus.py`, in the food group after `main`)
- **`sandwiches`:** "Sandwich Menu", heading "Something lighter", PDF `Phoenix-Inn-Sandwich-Menu.pdf`.
  - **Intro:** "All sandwiches are served on thick sliced white or crusty sourdough roll."
  - **The steak sandwich:** 28-Day Aged Sirloin Steak Sandwich 15.50.
  - **Sandwiches:**
    - Ale Battered Fish Finger 11.25
    - Classic Smoked Salmon 12.95
    - The Phoenix BLT 10.25
    - Matured Westcombe Cheddar 8.75
    - Pigs in Blanket 11.95
    - Proper Chip Butty 7.95
  - **Add-ons** (2 columns):
    - Bowl of Soup 4.95
    - Skin-on Fries 4.95
    - Sweet Potato Fries 5.25
    - Free-range Fried Hen's Egg 1.75
    - Mixed Leaf Market Salad 4.95
  - **Footer:** the allergy line.
- **`steak`:** "Steak Night", heading "Every Thursday", PDF `Phoenix_Inn_Steak_Night_Final_A5.pdf`.
  - **To share:** 32oz Tomahawk 85.00, with the note "Perfect for two, with a bottle of wine (can be upgraded to another wine)".
  - **Steaks:** Flat Iron 26.00, 8oz Sirloin 30.00, 10oz Rump 29.50.
  - **Sides & sauces:** opens with the note "All steaks are served with crispy chunky chips, battered onion rings & dressed house salad".
    - Free-range Hen's Egg 1.75
    - Grilled King Prawns 5.00
    - Add Sauces 3.50 (red wine & truffle jus · garlic & herb butter · stilton cream sauce · classic peppercorn)

---

### 4.6 Changes made 16 Dec (live since the 17 Dec push)
- **Build:** `build.py` tidied (one `relink`, one `page()` builder, `read`/`write`/`fill` helpers). It now writes UTF-8 with `\n` line endings, so it runs correctly on Windows; before, it wrote CRLF and the wrong encoding there. The tidy-up alone reproduced all 9 output files byte for byte.
- **Booking bar (homepage):** starts loading as soon as the page has been read instead of after every image, and its space is held while it loads (50px wide desktop, 108px at 1260px and below, 203px at 600px and below) with a quiet "Loading the booking form…" line. The Book a Table page also starts its form early.
- **Menus have their own address:** opening one sets `/#phx-menu-<id>` (e.g. `#phx-menu-steak`, `#phx-menu-festive`), a link with that address opens it, and Back closes it. Switching from one menu to another replaces the address rather than adding Back steps.
- **Fonts:** Bodoni Moda is no longer loaded anywhere. The Book a Table phone number is now Cormorant Garamond 600 with lining figures. The homepage no longer loads italic Cormorant; the other pages still do, because their title bands use it.
- **Menu button:** see §4.1.
- **Hero redesigned (17 Dec):** Nihal chose a new layout for Phoenix rather than the Four Horseshoes-style centred logo on a photo (the arched "PHOENIX INN" lockup is gone). It is now a split hero: deep plum panel on the left with the phoenix mark (gold), "The / Phoenix / Inn" as a visible h1 in Playfair Display 600 with "Pub & dining on Phoenix Green, Hartley Wintney" as part of the h1, today's opening hours, and the buttons; the façade photo (DSC_0110b) fills the right half, cropped at `object-position:19% 50%` so the painted sign shows whole. Below 960px the photo sits on top and the panel below; below 600px the mark is hidden, the name is one line and the hero's Book a table is hidden (the header has it), leaving View our menus full width. Entrance on load (once): the photo is uncovered from the right and settles, the mark rises, the name wipes up line by line, then the rest fades up; switched off under reduced motion. The booking card still overlaps the hero's lower edge by 88px.
- **Today's hours in the hero:** "Open today 12 noon – 10.30pm / Kitchen 12 noon – 9pm", linking to the footer table. A small script reads today's row from the footer hours table (`HOURS` in `build.py`) using UK time (Europe/London), so hours still only live in one place. Without the script it says "Opening hours / See this week's times". Special days (Christmas, New Year) are not handled; it always shows the normal weekly hours.
- **Hero filled out from the Figma design (17 Dec):** the user disliked the empty plum space, so it was designed in Figma first ("The Phoenix Inn – Homepage hero", https://www.figma.com/design/a73IPq2cpy14Khvtc7Q9VT, desktop 1440 and phone 390 frames) and then built. Under the gold rule the hero now has two columns: today's hours ("Open today / 12 noon – 10.30pm") and today's event ("Today: / Fine Wine Wednesdays", linking to What's on). The event is read from the What's on cards (`.phx-week .phx-day`: the `small` weekday and the `h3` name), so editing What's on updates the hero too. On days with no event (Tue, Sat) it shows the next one ("Tomorrow: Sunday Roasts"). "Today:" rather than "Tonight:" because roasts are daytime. The event column stays hidden without the script. The phoenix pattern is tiled faintly over the plum (`.phx-hero::before`, opacity .07). The two columns sit side by side down to about 340px of content width, then stack (320px phones).
- **New header designed in Figma, liked, built 17 Dec, live 18 Dec (see the changes below):** same Figma file, below the hero frames. A light "inn sign" header: slim plum strip (today's hours, phone, Gift vouchers, Find us) over a cream bar with links either side of the centred phoenix lockup and Book a table on the right; on scroll the strip goes and the bar shrinks to 72px. Phones: hours strip, menu button / centred name / Book, full-screen plum menu. The user said they like it. Building it means changing the synced header pattern 2248 (all four new pages), giving the non-home pages the hours from `build.py`, and a Purge All.
- **Christmas section redesigned (17 Dec, local only):** now a full-width claret band with gold stars (same look as the Christmas menu panels). Intro and buttons (Book your Christmas table, Call 01252 842484) on the left; two overlapping photos on the right: the laid Christmas table (`2025/04/Rest-table.jpeg`, via Photon `?w=`) and the tree by the front door. Below, one card per offer (Festive Menu, Christmas Day, Boxing Day) with dates, price, who/when, one real dish from that menu and a link that opens that menu (`data-open`); Christmas Day has a gold border and a "Champagne on arrival" tag. Deposit small print kept. The old `.phx-xmas`, `.phx-photo` and `.phx-prices` styles were removed. Started in Figma, but the Figma Starter plan's MCP call limit stopped it, so it was built straight in code. On phones (600px and under) the band is kept short (about 1,350px at 390px, down from about 1,840px): shorter photos, and each card shows only the date, name, price and menu link (the who/when line and the dish are hidden). So the facts that matter stay in the visible lines: "not Sundays" is in the Festive Menu date, and the under-10 prices are in the price line.
- **"Our menus" redesigned: option 3, the printed menu (17 Dec, local only):** one paper menu sheet with a list of all 11 menus across the top (Food, Drinks, Christmas) that sticks under the site header; choosing a menu fades it in (120ms out, 200ms in) and brings you to the top of the sheet. Christmas menus turn the sheet claret with gold. On phones (760px and under) the sheet runs edge to edge, the list is three tabs (Food, Drinks, Christmas) with one line of that group's menus under them (picked over a wrapping list that was too tall; tried in `out/preview/menus-option-3-phone-list.html`, not kept in git), and each course folds away (first open, a count of dishes on the rest). The menu names in the list are the `short` key in `menus.py`. Three options were made: **option 1** is the old card layout that is live now, kept as `out/options/menus-option-1-homepage-block.html` (paste it back into Home 2088 to undo) and `out/options/menus-option-1-preview.html`; **option 2** ("menu reader") is on the local branch `menus-option-2`; **option 3** is this one, on `main`. Checks: `qa/shot_menus_c.mjs` (screenshots at 390 and 1280, motion, keyboard, reduced motion). The Figma Starter plan's MCP limit was hit again, so the phone list options were compared in the browser instead.
- **Menus redesign, option 2: menu reader (17 Dec, saved on git branch `menus-option-2`, not on `main`, not live).** Nihal is comparing options: option 1 = the current live cards, option 2 = this, option 3 = to come. the plate cards are gone. A menu is now always open: the Main Menu to start. On desktop the heading, intro, Food/Drinks/Christmas switch and a list of menus (label + name) sit on the left, and the open menu fills the right. Each menu now has a photo across its top (set in `MENU_PHOTO` in `build.py`; path plus which part of the photo to keep in view), darkened on the left so the title, intro, Download PDF and Book a table read over it; the Christmas menus get claret and gold stars over theirs. On tablets and phones (960px and under) the list becomes a row of buttons that stays under the site header while you read, and the courses still fold on phones. Kept: every menu and filter, each menu's own address (`#phx-menu-<id>`), Back, the What's on and Christmas links that open a menu, PDFs, wine/gin layouts. Changed: picking a tab opens that group's first menu; the close button only shows on tablets and phones (on desktop a menu is always open); Back with no menu in the address shows the Main Menu. Between 961 and 1180px wide, dishes go in one column beside the list. Photos: the 2020 menu photos (a-la-carte, steak-night and so on) are only 353px wide, so the 2025 photos and the garden were used instead (kids: garden; sandwiches: dining room; cocktails and gin: the bar). These are from before the new owners: **swap in the new owners' food photos when they have them.**
- **Booking bar "None Available" (17 Dec):** while ResDiary is still fetching times (about 3–4 seconds), its form reads "None Available". The form now stays hidden behind "Loading the booking form…" until its availability requests have all finished (jQuery `ajaxStop` after an `Availability…` request), or 10 seconds at most.
- The to-do list is in `site/TODO.md`.

## 5. Still to do / open questions

See also `site/TODO.md` (started 16 Dec).


**Waiting on Nihal or the pub**
1. **Sandwich menu serving times.** Once known, put them in the card heading (`eyebrow` in `menus.py`) instead of "Something lighter".
2. **Steak Night day.** Confirm it's still Thursday (card heading and What's on box).
3. **Rump price.** Confirm £29.50 on Steak Night versus £25.50 on the main menu.
4. **"Pigs in Blanket".** Keep it, or change to "Pigs in Blankets".
5. **Work With Us typo.** "…we will always be supported in this learning process" is copied from Surrey and probably should say "they". It's left as is.
6. **Header shaking on phones.** The fix went live 15 Dec. Nihal needs to re-test on his phone after a refresh. If it still shakes, get the phone model and browser.
7. **Gift voucher link.** The GiftPro URL is an **"inbuild" (development) store**. Swap in the live store URL when there is one:
   - `VOUCHER_URL` in `build.py`
   - nothing else: the build puts it in the theme's Header and Footer parts
8. **Privacy policy review.** Only items 1, 2 and 9 of the original change list were actioned. The rest of that list isn't recorded here, so re-review if needed.

**Worth checking**
- **Festive menu PDF.** Earlier, the festive menu's PDF link pointed at the Christmas Day PDF. `/2026/10/PHOENIX-FESTIVE-MENU-26.pdf` exists in the media library, so check and fix the link if it's still wrong.
- **Older pages** (event posts, `/festive/` page 1319 and the like) now get the new header and footer from the theme, but their own content is still the old styling. Decide whether to restyle or redirect them.
- **Optional:** feed the header's links from Appearance → Menus. This was "option 1" and wasn't done. It needs a small shortcode or function in the child theme.
- **Cosmetic:** the Steak Night PDF URL contains "Final_A5". Re-uploading under a cleaner name would mean updating the link in `menus.py`.
- **WordPress housekeeping** seen in the dashboard:
  - a failed auto-update notice
  - a Wordfence firewall rules warning
  - about 99 comments in moderation (likely spam)
  - Yoast notifications
  - 13 items flagged on Plugins
- **Before editing any page,** check its fingerprint in §1. If it differs, someone edited the page in WordPress: diff it first and don't overwrite their change.

### 17–18 Dec: new header, phone fixes (live since the 18 Dec push)
- **Header** = the Figma "inn sign" design, in the theme Header part. Plum strip (36px; 32px up to 1180px) scrolls away; desktop bar 96px slims to 72px on scroll, with a 24px margin added under the sticky Header part so the page doesn't jump (`theme-frame.css`). Up to 1180px: menu button / two-line name / Book, and a full-screen plum menu. Today's hours in the strip are read from the footer's `#phx-hours` table (the Footer part is on every page), with "Open every day from 12 noon" as the fallback text. Desktop links: Our menus, What's on, Christmas | About, Gallery, Book a table; the **Christmas** link should come out after the season.
- **Menus on phones:** every course starts closed (a menu with only one course keeps it open). Menus with 2+ footnotes fold them under "Allergy information and notes" (a `<details>`, closed on phones, open on desktop); the "S also served on Sundays" key stays visible.
- **Christmas photos on phones:** they now sit side by side as plain fixed-height images (no aspect-ratio box with absolutely-placed images), which every phone browser can show.
- Pushed 18 Dec: homepage (2088) and the Header part only (the footer and other pages didn't change), then Purge All. Live check at 1280 and 390 on all 4 pages: one header and footer, today's hours in the strip, slim bar on scroll, phone menu, courses closed, notes folded, Christmas photos loaded, no errors.
- 18 Dec, later: Gift vouchers in the phone menu now uses the same → as the other links (the ↗ showed as an emoji on phones). Header part only, then Purge All.

### 29 Dec: New Year banner (live since 29 Dec)
- The homepage Christmas section is replaced by a photo card, `#phx-newyear` ("Come celebrate the New Year with us", Book a table, Call). No hours, prices or menu are stated because none were given. **Delete the whole section after New Year** (and the `/* new year banner */` styles).
- The Christmas link is gone from the header, phone menu and footer. The Festive, Christmas Day and Boxing Day menus are still in "Our menus".
- Pushed 29 Dec: homepage (2088), Header part and Footer part, then Purge All. Live check at 1280 and 390 on all 4 pages: no errors. To take it down after New Year, push the homepage only, then Purge All.
