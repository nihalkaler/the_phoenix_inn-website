# The Phoenix Inn website: to do

Started 16 Dec 2026. Things that are waiting on Nihal or the pub are in `notes.md` §5.

## Next

- [ ] **Push the 16 Dec changes to WordPress.** All five files in `out/wordpress/` changed: the four pages and the header pattern 2248. Check each page's fingerprint first (`notes.md` §1). Push the pages and the header pattern together: the Menu button's script has moved from the pages into the pattern, so a half-done push leaves the button working twice (opens and shuts at once) or not at all. Then run LiteSpeed **Purge All**, and check on the live site that the booking bar loads early without the page jumping.

## Later

- [ ] **Restaurant details for Google (structured data).** Add a small hidden JSON-LD block to the homepage with the name, address, phone, opening hours, menu link and booking link, so the pub shows up properly in Google results and Maps. Yoast doesn't add this on its own.
- [ ] **Make everyday content easier to edit.** Opening hours (`HOURS` in `src/build.py`), What's on (in `src/template.html`) and the Christmas prices are typed into the code. At least move them to one clearly marked spot at the top of `build.py` with an edit note. Moving them into normal WordPress blocks would be a bigger job.

## Reminder for Nihal (WordPress admin, not code)

- [ ] **Switch off the old theme's leftovers.** They're hidden on the new pages but still downloaded:
  - the emoji script (`wp-emoji-release.min.js`)
  - jQuery Migrate
  - the Jetpack testimonials, which also put 3 extra hidden `h1` headings on the homepage

## Suggested on 16 Dec, not decided yet

- [ ] The Festive menu's "Download PDF" opens the Christmas Day PDF. `/2026/10/PHOENIX-FESTIVE-MENU-26.pdf` is in the media library; check it's current, then point the link at it.
- [ ] Hide the Christmas section, tab, menus and links by themselves after a set date (e.g. 27 Dec).
- [ ] Bigger tap targets on phones (phone, email, "Get directions", "See the menu", footer links are 20–25px tall).
- [ ] Grey out the gallery arrows at the start and end.
- [ ] The gallery's Instagram button opens in the same tab; the footer's opens a new one. Pick one.
- [ ] Food / Drinks / Christmas tabs: either make them plain buttons or build them as proper tabs (see the 16 Dec chat).
