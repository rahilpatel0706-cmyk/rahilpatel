#!/usr/bin/env python3
"""
Generates the static site pages by combining a shared shell
(sidebar nav, topbar, footer, develop-modal) with per-page canvas
content. Re-run after editing the CONTENT dict or SHELL below.
"""
import os

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
{pre_body}
<button class="sidebar-toggle" aria-label="Open menu">☰</button>

<div class="app">

  <aside class="sidebar">
    <div class="brand">
      <span class="brand-mark">rahil patel<span>.</span></span>
    </div>
    <div class="brand-sub" style="margin:-14px 0 22px;">Wildlife &amp; Macro</div>

    <nav class="nav-group">
      <p class="nav-label">Library</p>
      <ul class="nav-list">
        <li><a href="index.html" class="{a_home}"><span class="nav-dot"></span>Home</a></li>
        <li><a href="gallery.html" class="{a_gallery}"><span class="nav-dot"></span>All Work</a></li>
      </ul>
    </nav>

    <nav class="nav-group">
      <p class="nav-label">Collections</p>
      <ul class="nav-list">
        <li><a href="trips.html" class="{a_trips}"><span class="nav-dot"></span>Trips<span class="nav-count">04</span></a></li>
      </ul>
    </nav>

    <nav class="nav-group">
      <p class="nav-label">Info</p>
      <ul class="nav-list">
        <li><a href="about.html" class="{a_about}"><span class="nav-dot"></span>About</a></li>
        <li><a href="journal.html" class="{a_journal}"><span class="nav-dot"></span>Journal</a></li>
      </ul>
    </nav>

    <div class="sidebar-footer">
      <span>AHMEDABAD, IN</span>
      <a href="https://instagram.com/rahil.patell" target="_blank" rel="noopener">INSTAGRAM ↗</a>
    </div>
  </aside>

  <div class="main">
    <div class="topbar">
      <span class="crumbs">{crumbs}</span>
      <div class="topbar-right">
        <span class="rec-dot"></span>
        <span class="rec-label">CATALOG SYNCED</span>
      </div>
    </div>

    <div class="canvas">
      <div class="canvas-narrow">
"""

FOOT = """
      </div>
    </div>

    <footer class="site-footer">
      <span>© 2026 Rahil Patel - built with a Lightroom habit</span>
      <span><a href="about.html">About</a> · <a href="journal.html">Journal</a> · <a href="mailto:rahilpatel7600@gmail.com">Email</a></span>
    </footer>
  </div>
</div>

<div class="develop-overlay">
  <div class="develop">
    <div class="develop-image">
      <button class="develop-close" aria-label="Close">✕</button>
      <div class="develop-image-art"></div>
      <div class="develop-caption"><p></p></div>
    </div>
    <div class="develop-panel develop-panel--single">
      <div>
        <p class="develop-section-label">Metadata</p>
        <dl class="exif-grid">
          <dt>Species</dt><dd data-f="species">—</dd>
          <dt>Camera</dt><dd data-f="camera">—</dd>
          <dt>Lens</dt><dd data-f="lens">—</dd>
          <dt>Focal length</dt><dd data-f="focal">—</dd>
          <dt>Aperture</dt><dd data-f="aperture">—</dd>
          <dt>Shutter</dt><dd data-f="shutter">—</dd>
          <dt>ISO</dt><dd data-f="iso">—</dd>
        </dl>
        <p style="font-family:var(--font-mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);margin-top:14px;">Location</p>
        <p style="font-family:var(--font-mono);font-size:12px;color:var(--ink-dim);margin-top:3px;" data-f="location">—</p>
      </div>
    </div>
  </div>
</div>

<script src="js/main.js"></script>
</body>
</html>
"""

def page(filename, title, description, crumbs, active, body, pre_body=''):
    a = {k: '' for k in ['a_home','a_gallery','a_trips','a_about','a_journal']}
    a['a_' + active] = 'active'
    html = HEAD.format(title=title, description=description, crumbs=crumbs, pre_body=pre_body, **a) + body + FOOT
    with open(filename, 'w') as f:
        f.write(html)
    print('wrote', filename)

if __name__ == '__main__':
    print("Import CONTENT modules to build pages — see build_pages.py")
