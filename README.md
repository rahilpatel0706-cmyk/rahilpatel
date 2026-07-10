# rahil. — wildlife & macro photography portfolio

A Lightroom-inspired portfolio: dark "Library" workspace, a filmstrip-style
grid, and a "Develop" module that opens when you click any photo — showing
EXIF-style metadata and decorative adjustment sliders next to the image.

## Pages

- `index.html` — Home / featured selects
- `gallery.html` — All work, filterable by collection (chips at top)
- `trips.html` — Trip index (Collections)
- `trip-kaziranga.html`, `trip-thol.html`, `trip-velavadar.html`,
  `trip-westernghats.html` — one page per trip, showing only that trip's photos
- `about.html` — About, styled as a metadata/ID card
- `journal.html` + `journal-post.html` — blog / field notes

## Image performance (thumb/full WebP)

Every photo gets converted to two WebP versions automatically when you run the import:
- `images/thumb/` — small (max 640px), used everywhere in the grid. This is the only
  thing that loads when someone opens the site — keeps the site fast.
- `images/full/` — larger (max 1600px), only loaded the moment someone actually clicks
  a photo open in the Develop view.

You don't do anything for this — it happens automatically in `import_photos.py`. Original
full-resolution files you drop in `images/` are the source; the site itself only ever
serves the smaller generated versions. If you want to save disk space later, the raw
originals in `images/` can be removed once thumb/full exist for them — re-running the
import will just reuse the already-generated versions instead of failing.

## Adding photos — the fast way (bulk import)

For adding photos in bulk (recommended once you have real shots to add):

1. Drop your photo files into the `images/` folder.
2. Open `photos.csv` in Excel, Google Sheets, or Numbers. One row per photo.
   Only three columns are required:
   - `filename` — must match the file in `images/` exactly (e.g. `great-hornbill-01.jpg`)
   - `collection` — one of: `dragonflies`, `damselflies`, `birds`, `mammals`, `macro`, `wetlands`
   - `species` — the name to show under the photo

   Optional columns:
   - `caption` — the short note shown in the Develop view
   - `location` — where it was shot
   - `featured` — put `yes` to also show this photo on the home page's "Recent selects"
     grid (leave blank otherwise). Feature as many or as few as you like — home page
     always shows whichever rows are marked `yes`.
   - `camera`, `lens`, `focal`, `aperture`, `shutter`, `iso` — fill these in
     yourself if you'd rather not rely on the photo's embedded EXIF, or if a particular
     file has no EXIF data (e.g. it went through WhatsApp/Instagram compression first).
     **Any of these you fill in by hand overrides the auto-read value** — leave a cell
     blank to let it read automatically from the file instead.
   - `trip` — any text you want (e.g. `Kaziranga`, `Central Park, NY`). A page gets
     created automatically for each distinct trip name found in the sheet — this isn't
     a fixed list, so new trip names just work.

3. Send me the filled `photos.csv` plus the photos (or just describe what changed) and I'll
   run the import and hand back the finished site.

Note: running the import regenerates `gallery.html`, any trip pages tagged in the `trip`
column, and `index.html` if any photos are marked `featured` — so `photos.csv` + `images/`
is the actual source of truth for these pages going forward, not the HTML files themselves.

## Adding one photo by hand (small edits only)

For a single quick swap, you can still hand-edit the HTML directly — see the "Replacing
the placeholder photos" note below. For anything more than a couple of photos, the CSV
route above is much faster.

## Replacing the placeholder photos (manual, one-off edits)

Every photo is currently a `<figure class="frame">` with an inline SVG
placeholder instead of a real image, so you can preview the whole site
before dropping your actual files in. To swap one in:

1. Add your photo to an `images/` folder (create it alongside `index.html`).
2. Inside the `<div class="frame-art ...">` in the HTML, replace the inline
   `<svg>...</svg>` with:
   ```html
   <img src="images/your-photo.jpg" alt="Species name" style="width:100%;height:100%;object-fit:cover;">
   ```
3. Keep the `data-*` attributes on the `<figure>` — those feed the Develop
   modal (camera, lens, settings, location, caption). Update the values to
   match your actual shot.

Since `gallery.html` and the trip pages are generated from Python
(`build.py` + `build_pages.py` + `build_pages2.py`), the easiest long-term
workflow is to edit the `frame(...)` calls in those scripts (species,
camera settings, captions, and the icon key) and re-run:

```
python3 build_pages.py
python3 build_pages2.py
```

Or just hand-edit the generated `.html` files directly — they're plain
HTML/CSS/JS, no build step required to view them.

## Adding a new trip

1. Copy one of the `trip_page(...)` calls at the bottom of `build_pages.py`.
2. Give it a new filename, title, place, dates, and its own list of
   `frame(...)` photos.
3. Add a matching `<a class="trip-card" href="...">` block to the `trips_body`
   string so it shows up on `trips.html`.
4. Re-run `python3 build_pages.py`.

## Adding a new journal / blog post

1. Duplicate `journal-post.html` and rename it (e.g. `journal-post-2.html`).
2. Edit the headline, date, and body text inside `<div class="post-body">`.
3. Add a new `<a class="journal-item" href="journal-post-2.html">` block to
   the `journal_body` string in `build_pages2.py`, then re-run it — or just
   hand-edit `journal.html` directly.

## Design notes

- Colors, type, and spacing all live in `css/style.css` under `:root`.
- The accent teal (`--teal`) and amber (`--amber`) are deliberately chosen to
  echo dragonfly-wing iridescence and warm plumage tones rather than a
  generic UI accent.
- Fonts: Space Grotesk (headings), Inter (body), IBM Plex Mono (metadata,
  labels — anywhere the site is quoting "camera data").
- The develop-modal sliders are decorative (styled from each photo's
  `data-exposure`, `data-contrast`, etc.), meant to evoke the Lightroom
  Develop module rather than actually edit anything.

## Deploying

This is a fully static site — no build step, no dependencies. Easiest paths:

- **GitHub Pages**: push this folder to a repo, enable Pages on the `main`
  branch, done.
- **Any static host** (Netlify, Vercel, Cloudflare Pages): drag-and-drop the
  folder or connect the repo.

## Things worth personalizing before you publish

- Instagram link and email address in the sidebar/footer (currently
  `@your.handle` and `you@example.com`) — search-replace across all files.
- "Shooting since 2019" on the About page — adjust to your actual start year.
- Trip dates/locations — currently plausible placeholders based on Kaziranga,
  Thol Lake, Velavadar, and the Western Ghats; adjust to your real trip log.
