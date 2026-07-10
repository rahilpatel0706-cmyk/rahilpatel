#!/usr/bin/env python3
"""
Bulk photo importer.

Workflow:
  1. Put your photo files in images/  (e.g. images/great-hornbill-01.jpg)
  2. Fill in photos.csv — one row per photo. Only 3 columns are required
     (filename, collection, species); location/caption/trip are optional.
  3. Run:  python3 import_photos.py
     This reads each photo's embedded EXIF (camera, lens, focal length,
     aperture, shutter speed, ISO) automatically — you never type those
     in unless you want to override them. It regenerates gallery.html,
     and creates/updates a page for each distinct "trip" value it finds
     in the sheet — trip names are free text, not a fixed list.

Nothing here needs editing to add photos — only photos.csv and the
images/ folder. Re-run this script any time you update either.
"""
import csv
import os
import re
from PIL import Image, ExifTags
from build import page
from build_index import PRE_BODY, HERO_SECTION

CSV_PATH = "photos.csv"
IMAGES_DIR = "images"
THUMB_DIR = os.path.join(IMAGES_DIR, "thumb")
FULL_DIR = os.path.join(IMAGES_DIR, "full")
THUMB_MAX = 640   # grid thumbnails — small and fast, this is what loads on page load
FULL_MAX = 1600   # loaded only when a photo is opened in the Develop view
VALID_COLLECTIONS = {"dragonflies", "damselflies", "birds", "mammals", "macro", "wetlands", "landscape", "street"}

def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")
    return s or "trip"

def make_web_versions(src_path, stem):
    """Generate a small thumb and a capped full-size WebP from the source
    photo. Returns (thumb_rel_path, full_rel_path). Skips work if both
    already exist and are newer than the source file."""
    os.makedirs(THUMB_DIR, exist_ok=True)
    os.makedirs(FULL_DIR, exist_ok=True)
    thumb_path = os.path.join(THUMB_DIR, stem + ".webp")
    full_path = os.path.join(FULL_DIR, stem + ".webp")

    src_mtime = os.path.getmtime(src_path)
    needs_thumb = not os.path.exists(thumb_path) or os.path.getmtime(thumb_path) < src_mtime
    needs_full = not os.path.exists(full_path) or os.path.getmtime(full_path) < src_mtime

    if needs_thumb or needs_full:
        im = Image.open(src_path).convert("RGB")
        w, h = im.size
        if needs_thumb:
            scale = THUMB_MAX / max(w, h)
            t = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS) if scale < 1 else im
            t.save(thumb_path, "WEBP", quality=72, method=6)
        if needs_full:
            scale = FULL_MAX / max(w, h)
            f = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS) if scale < 1 else im
            f.save(full_path, "WEBP", quality=82, method=6)

    return f"{THUMB_DIR}/{stem}.webp", f"{FULL_DIR}/{stem}.webp"

def _ratio_to_str(val):
    """Format an EXIF rational (aperture/shutter) as a clean string."""
    try:
        return float(val)
    except Exception:
        return None

def read_exif(path):
    out = {"camera": "", "lens": "", "focal": "", "aperture": "", "shutter": "", "iso": ""}
    try:
        img = Image.open(path)
        exif = img.getexif()
        if not exif:
            return out
        data = {ExifTags.TAGS.get(k, k): v for k, v in exif.items()}
        try:
            exif_ifd = exif.get_ifd(0x8769)
            data.update({ExifTags.TAGS.get(k, k): v for k, v in exif_ifd.items()})
        except Exception:
            pass

        if data.get("Model"):
            out["camera"] = str(data["Model"]).strip()
        if data.get("LensModel"):
            out["lens"] = str(data["LensModel"]).strip()
        if data.get("FocalLength"):
            f = _ratio_to_str(data["FocalLength"])
            if f: out["focal"] = f"{f:.0f}mm"
        if data.get("FNumber"):
            f = _ratio_to_str(data["FNumber"])
            if f: out["aperture"] = f"f/{f:g}"
        if data.get("ExposureTime"):
            f = _ratio_to_str(data["ExposureTime"])
            if f:
                out["shutter"] = f"1/{round(1/f)}s" if f < 1 else f"{f:g}s"
        iso = data.get("ISOSpeedRatings") or data.get("PhotographicSensitivity")
        if iso:
            out["iso"] = str(iso if not isinstance(iso, (list, tuple)) else iso[0])
    except Exception as e:
        print(f"  (no readable EXIF for {path}: {e})")
    return out

def merge_exif(row, auto_exif):
    """Manual columns in the CSV win over whatever was auto-extracted."""
    merged = dict(auto_exif)
    for key in ["camera", "lens", "focal", "aperture", "shutter", "iso"]:
        manual_val = (row.get(key) or "").strip()
        if manual_val:
            merged[key] = manual_val
    return merged

def make_frame_html(row, exif, thumb_src, full_src):
    collection = row["collection"].strip().lower()
    species = row.get("species", "").strip()
    caption = row.get("caption", "").strip()
    location = row.get("location", "").strip()
    filename = row["filename"].strip()

    return f'''
          <figure class="frame" data-collection="{collection}" data-species="{species}"
            data-camera="{exif['camera']}" data-lens="{exif['lens']}" data-focal="{exif['focal']}"
            data-aperture="{exif['aperture']}" data-shutter="{exif['shutter']}" data-iso="{exif['iso']}"
            data-location="{location}" data-caption="{caption}">
            <div class="frame-art"><img src="{thumb_src}" data-full="{full_src}" alt="{species}" loading="lazy" style="width:100%;height:100%;object-fit:contain;"></div>
            <div class="frame-meta"><span class="frame-code">{os.path.splitext(filename)[0]}</span><span class="frame-species">{species}</span></div>
          </figure>'''

def main():
    if not os.path.exists(CSV_PATH):
        print(f"No {CSV_PATH} found — nothing to import. See the template for the expected columns.")
        return

    rows = list(csv.DictReader(open(CSV_PATH, newline="", encoding="utf-8")))
    if not rows:
        print("photos.csv is empty — add some rows first.")
        return

    by_trip = {}       # slug -> {"title": ..., "frames": [...]}
    gallery_html = []
    featured_html = []
    skipped = []

    for row in rows:
        filename = (row.get("filename") or "").strip()
        collection = (row.get("collection") or "").strip().lower()
        if not filename or not collection:
            skipped.append((row, "missing filename or collection"))
            continue
        if collection not in VALID_COLLECTIONS:
            skipped.append((row, f"unknown collection '{collection}' (must be one of {sorted(VALID_COLLECTIONS)})"))
            continue
        img_path = os.path.join(IMAGES_DIR, filename)
        stem = os.path.splitext(filename)[0]
        thumb_path = os.path.join(THUMB_DIR, stem + ".webp")
        full_path = os.path.join(FULL_DIR, stem + ".webp")
        have_source = os.path.exists(img_path)
        have_web_versions = os.path.exists(thumb_path) and os.path.exists(full_path)

        if not have_source and not have_web_versions:
            skipped.append((row, f"image not found at {img_path} (and no previously-generated thumb/full to fall back on)"))
            continue

        auto_exif = read_exif(img_path) if have_source else {"camera": "", "lens": "", "focal": "", "aperture": "", "shutter": "", "iso": ""}
        exif = merge_exif(row, auto_exif)
        if have_source:
            thumb_src, full_src = make_web_versions(img_path, stem)
        else:
            thumb_src, full_src = f"{THUMB_DIR}/{stem}.webp", f"{FULL_DIR}/{stem}.webp"
        frame = make_frame_html(row, exif, thumb_src, full_src)
        gallery_html.append(frame)

        is_featured = (row.get("featured") or "").strip().lower() in ("yes", "true", "1", "y")
        if is_featured:
            featured_html.append(frame)

        trip_title = (row.get("trip") or "").strip()
        if trip_title:
            slug = slugify(trip_title)
            entry = by_trip.setdefault(slug, {"title": trip_title, "frames": []})
            entry["frames"].append(frame)

    print(f"Imported {len(gallery_html)} photo(s) into the gallery.")
    print(f"{len(featured_html)} marked as featured for the home page.")
    if skipped:
        print(f"\nSkipped {len(skipped)} row(s):")
        for row, reason in skipped:
            print(f"  - {row.get('filename','(no filename)')}: {reason}")

    # --- write gallery.html -------------------------------------------
    chips = ['all','birds','mammals','macro','dragonflies','damselflies','wetlands','landscape','street']
    chipbar_html = '<div class="chipbar">' + ''.join(
        f'<button class="chip{" is-active" if c=="all" else ""}" data-filter="{c}">{c.capitalize() if c!="all" else "All"}</button>'
        for c in chips
    ) + '</div>'

    body = f'''
        <section class="hero" style="padding-bottom:26px;">
          <p class="hero-eyebrow">All Photographs</p>
          <h1 style="font-size:clamp(28px,4vw,42px);">The full catalog.</h1>
          <p>Everything I've kept from the field — filter by collection, or click a frame to see how it was shot.</p>
        </section>
        {chipbar_html}
        <div class="grid">{''.join(gallery_html)}
        </div>
'''
    page('gallery.html', 'All Work — Rahil', 'Full wildlife and macro photography catalog, filterable by collection.',
         'Library <b>/</b> <b>All Photographs</b>', 'gallery', body)

    # --- write one page per distinct trip found in the sheet -----------
    trip_cards = []
    for slug, entry in sorted(by_trip.items(), key=lambda kv: -len(kv[1]["frames"])):
        title = entry["title"]
        frames = entry["frames"]
        filename = f"trip-{slug}.html"
        body = f'''
        <div class="trip-header">
          <p class="hero-eyebrow">Collection</p>
          <h1 style="font-family:var(--font-display);font-weight:600;font-size:clamp(28px,4vw,42px);margin:0 0 10px;">{title}</h1>
          <div class="trip-meta-row">
            <span><b>Frames kept</b>{len(frames)}</span>
          </div>
        </div>
        <div class="grid">{''.join(frames)}
        </div>
        <p style="margin-top:32px;"><a href="trips.html" class="btn">← Back to trips</a></p>
'''
        page(filename, f'{title} — Rahil', f'Photographs from {title}.',
             f'Library <b>/</b> Collections <b>/</b> <b>{title}</b>', 'trips', body)
        print(f"Wrote {filename} with {len(frames)} photo(s).")
        trip_cards.append((filename, title, len(frames)))

    # --- rebuild trips.html index from the same trip list ---------------
    if trip_cards:
        cards_html = ''.join(f'''
          <a class="trip-card" href="{fn}">
            <div class="trip-card-top"></div>
            <h3>{title}</h3>
            <div class="trip-card-foot"><span>{count} selects</span><span>View trip →</span></div>
          </a>''' for fn, title, count in trip_cards)
        trips_body = f'''
        <section class="hero" style="padding-bottom:26px;">
          <p class="hero-eyebrow">Collections</p>
          <h1 style="font-size:clamp(28px,4vw,42px);">Trips.</h1>
          <p>Each trip is its own small catalog — where I went, what I was chasing, and what actually showed up.</p>
        </section>
        <div class="trip-cards">{cards_html}
        </div>
'''
        page('trips.html', 'Trips — Rahil', 'Trip-by-trip photography collections.',
             'Library <b>/</b> <b>Collections</b> <b>/</b> <b>Trips</b>', 'trips', trips_body)
        print(f"Updated trips.html with {len(trip_cards)} trip(s).")

    # --- rebuild the home page from featured photos, if any ------------
    if featured_html:
        home_body = HERO_SECTION + f'''
        <p class="nav-label" style="margin-bottom:14px;">Recent selects</p>
        <div class="grid">{''.join(featured_html)}
        </div>
'''
        page('index.html', 'Rahil — Wildlife &amp; Macro Photography',
             'Wildlife and macro photography portfolio — dragonflies, birds, and field notes from trips across India.',
             'Library <b>/</b> <b>All Photographs</b>', 'home', home_body, pre_body=PRE_BODY)
        print(f"Updated index.html with {len(featured_html)} featured photo(s).")
    else:
        print("No photos marked 'featured' — index.html left as-is.")

if __name__ == '__main__':
    main()
