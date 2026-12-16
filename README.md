# The Phoenix Inn website

Source for the new pages on [phoenixinnhw.co.uk](https://www.phoenixinnhw.co.uk), the website of The Phoenix Inn, a pub and restaurant on Phoenix Green, Hartley Wintney. The pub is run by Black Peppercorn Pubs and is styled to match its sister pubs, The Four Horseshoes and The Surrey Cricketers.

The site itself stays on **WordPress**. This repo doesn't host anything: it holds the templates and the build script that produce the HTML pasted into WordPress, plus local previews of each page.

## What's built here

| Page | Address on the site | WordPress item |
|---|---|---|
| Homepage | `/` | page 2088 |
| Book a table (ResDiary form) | `/reservations/` | page 2116 |
| Privacy policy | `/privacy-policy/` | page 2156 |
| Work with us | `/work-with-us/` | page 2214 |
| Site header (shared by all four) | Appearance → Patterns → "Site header" | synced pattern 2248 |

Each page is one **Custom HTML block** (`<!-- wp:html -->`) of self-contained HTML, CSS and a little plain JavaScript, wrapped in `<div id="phx">`. All the CSS is scoped under `#phx`, so it can't break the WordPress theme. The header is the one shared piece: each page drops in the synced pattern with `<!-- wp:block {"ref":2248} /-->`, so editing the pattern changes every page at once.

No frameworks, no build tools beyond one Python script, and no JavaScript libraries apart from the ones ResDiary's booking widget loads.

## Folders

```
src/                 the source: edit these
  template.html      the homepage, and the source of the shared styles, header and footer
  menus.py           every menu, typed from the pub's PDFs (food, drinks, Christmas)
  build.py           builds every page and the header pattern
  book.html          Book a table page
  privacy.html       Privacy policy page
  work.html          Work with us page
out/
  wordpress/         what gets pasted into WordPress (built: don't edit by hand)
  preview/           standalone local previews of each page (built)
  upload/            logo, pattern, leaf sprig and site icon PNGs, as uploaded to the media library
  notes.md           a copy of the working notes: site facts, decisions, history
  options/           earlier designs kept for reference (menus-option-1: the old menu cards, ready to paste back)
qa/                  Playwright screenshot and measurement scripts used while building the pages
assets/              phoenix-art.svg (an empty placeholder; no template uses it)
TODO.md              what's still to do
```

## Building

You need **Python 3.12 or newer** (`build.py` uses nested quotes in f-strings, which older versions reject). Nothing else to install.

```
python src/build.py
```

This rewrites everything in `out/wordpress/` and `out/preview/`. The build is deterministic and writes UTF-8 with `\n` line endings on every system, so if a rebuild changes a file you didn't mean to change, stop and find out why. `.gitattributes` keeps git from touching line endings, because the WordPress pages are checked byte for byte (see below).

To look at the previews, serve the folder rather than opening the files directly, so the booking widget's scripts can load:

```
python -m http.server 8765 --directory out/preview
```

Then open http://localhost:8765. The logo, background pattern and photos point at the live site's `/wp-content/uploads/`, so the masked logo and pattern are blank locally. Off the real domain, ResDiary also shows only a "Reserve now" button instead of the full form. Both are expected.

## Changing things

- **Menus:** edit `src/menus.py`. Type dishes and prices exactly as they appear on the pub's printed PDFs. Each menu's PDF file name is in its `pdf` field.
- **Opening hours:** `HOURS` in `src/build.py`.
- **Gallery photos:** `GALLERY` in `src/build.py` (path in the media library, then alt text).
- **Gift voucher link:** `VOUCHER_URL` in `src/build.py`. It's currently GiftPro's "inbuild" store; swap in the live store when there is one.
- **Homepage sections** (Christmas, What's on, About, the footer): `src/template.html`.
- **Header:** the header markup, its CSS and the Menu button's script are in `src/template.html`. `build.py` lifts them out into `out/wordpress/phoenix-header-pattern.html`.

Brand: headings in **Cormorant Garamond 600**, text in **Jost**, the pub name in **Playfair Display 600**, menus in **Cinzel** and **Old Standard TT**. The colours are the `--` variables at the top of `template.html`: cream `#fcfaf0`, ink `#4a3a40`, deep plum `#2c2127`, ember `#ce4720`, gold `#dcc396`.

## Putting changes on the live site

Building doesn't change the live site. Each page has to be updated in WordPress.

1. **Check first.** Compare the live page's fingerprint with the one in `out/notes.md` §1. If it's different, someone has edited the page in WordPress: keep their change and rebuild on top of it.
2. **Update the page.** Either paste the matching file from `out/wordpress/` into the page's **Code** tab (the pages use the Classic Editor: never switch to Visual), or update it through the REST API as described in `out/notes.md` §2.
3. **If the header pattern changed**, update pattern 2248, then run **LiteSpeed Cache → Purge All** in the admin bar.
4. Check the page on a phone and on a desktop.

## QA scripts

The `qa/` scripts take Playwright screenshots and measurements at different screen widths. They were written in an earlier build environment and still have its paths (`/home/claude/phoenix/…`) hard-coded, so update those before running them here. `qa/package.json` installs the fonts they use (`npm install` in `qa/`), and they need Playwright for Python (`pip install playwright`, then `playwright install chromium`).

## More detail

`out/notes.md` has the full history: site facts, page fingerprints, how pages are pushed, every design decision and the open questions.
