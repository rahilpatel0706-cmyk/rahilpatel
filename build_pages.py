#!/usr/bin/env python3
from build import page

ICONS = {
  'dragonfly': ('frame-art--dragonfly', '<svg viewBox="0 0 100 100" fill="none" stroke="#54d9c4" stroke-width="1.4"><line x1="50" y1="15" x2="50" y2="88"/><ellipse cx="30" cy="35" rx="22" ry="7" transform="rotate(-20 30 35)"/><ellipse cx="70" cy="35" rx="22" ry="7" transform="rotate(20 70 35)"/><ellipse cx="32" cy="52" rx="20" ry="6" transform="rotate(-12 32 52)"/><ellipse cx="68" cy="52" rx="20" ry="6" transform="rotate(12 68 52)"/><circle cx="50" cy="12" r="5"/></svg>'),
  'damselfly': ('frame-art--damselfly', '<svg viewBox="0 0 100 100" fill="none" stroke="#54d9c4" stroke-width="1.2"><line x1="50" y1="10" x2="50" y2="90"/><ellipse cx="46" cy="30" rx="4" ry="20" transform="rotate(5 46 30)"/><ellipse cx="54" cy="30" rx="4" ry="20" transform="rotate(-5 54 30)"/><circle cx="50" cy="8" r="4"/></svg>'),
  'bird': ('frame-art--bird', '<svg viewBox="0 0 100 100" fill="none" stroke="#e8a33d" stroke-width="2"><path d="M10 55 Q35 20 50 45 Q65 20 90 55"/><path d="M50 45 L50 75"/></svg>'),
  'wetland': ('frame-art--wetland', '<svg viewBox="0 0 100 100" fill="none" stroke="#8fd6c4" stroke-width="1.6"><path d="M50 20 C 45 30, 40 40, 45 55 L 45 85"/><path d="M45 22 L 65 10"/><path d="M45 55 L 30 85"/><path d="M45 55 L 60 85"/><line x1="20" y1="90" x2="80" y2="90"/></svg>'),
  'raptor': ('frame-art--raptor', '<svg viewBox="0 0 100 100" fill="none" stroke="#e8a33d" stroke-width="1.6"><ellipse cx="50" cy="55" rx="24" ry="30"/><circle cx="50" cy="28" r="14"/><path d="M62 26 L74 30 L62 34 Z" fill="#e8a33d" stroke="none"/></svg>'),
  'mammal': ('frame-art--mammal', '<svg viewBox="0 0 100 100" fill="none" stroke="#e0a36b" stroke-width="1.4"><ellipse cx="50" cy="55" rx="34" ry="28"/><path d="M25 40 L15 20 M75 40 L85 20 M30 30 L35 50 M70 30 L65 50 M40 25 L42 55 M60 25 L58 55"/><circle cx="38" cy="55" r="2" fill="#e0a36b" stroke="none"/><circle cx="62" cy="55" r="2" fill="#e0a36b" stroke="none"/></svg>'),
  'rhino': ('frame-art--mammal', '<svg viewBox="0 0 100 100" fill="none" stroke="#e0a36b" stroke-width="1.5"><path d="M15 65 Q20 40 45 40 L70 40 Q85 40 85 55 L85 70 L20 70 Z"/><path d="M15 65 L5 55 L15 58 Z"/><line x1="35" y1="70" x2="35" y2="82"/><line x1="65" y1="70" x2="65" y2="82"/></svg>'),
  'macro': ('frame-art--macro', '<svg viewBox="0 0 100 100" fill="none" stroke="#54d9c4" stroke-width="1.2"><circle cx="50" cy="50" r="34"/><circle cx="50" cy="50" r="34" stroke-dasharray="2 4"/><circle cx="50" cy="50" r="10" fill="#54d9c4" stroke="none"/></svg>'),
  'forest': ('frame-art--forest', '<svg viewBox="0 0 100 100" fill="none" stroke="#7bbf8a" stroke-width="1.4"><path d="M20 80 L35 40 L50 80 Z"/><path d="M45 85 L60 30 L75 85 Z"/><path d="M65 85 L80 50 L92 85 Z"/></svg>'),
}

def frame(collection, species, icon, code, camera, lens, focal, aperture, shutter, iso, location, date, sliders, caption):
    art_class, svg = ICONS[icon]
    s = sliders
    return f'''
          <figure class="frame" data-collection="{collection}" data-species="{species}"
            data-camera="{camera}" data-lens="{lens}" data-focal="{focal}" data-aperture="{aperture}"
            data-shutter="{shutter}" data-iso="{iso}" data-location="{location}" data-date="{date}"
            data-exposure="{s[0]}" data-contrast="{s[1]}" data-highlights="{s[2]}" data-shadows="{s[3]}" data-whites="{s[4]}" data-blacks="{s[5]}" data-clarity="{s[6]}" data-vibrance="{s[7]}"
            data-caption="{caption}">
            <div class="frame-art {art_class}">{svg}</div>
            <div class="frame-hover-info"><span>{code}</span><span>{aperture} · {shutter}</span></div>
            <div class="frame-meta"><span class="frame-code">{code}</span><span class="frame-species">{species}</span></div>
          </figure>'''

R7 = 'Canon EOS R7'
MACRO_LENS = 'RF 100mm Macro'
TELE_LENS = 'RF 100-500mm'

# =====================================================================
# GALLERY
# =====================================================================
gallery_frames = [
  frame('dragonflies','Blue Dasher','dragonfly','DSC0192',R7,MACRO_LENS,'100mm','f/5.6','1/1000s','400','Thol Lake Bird Sanctuary, Gujarat','14 Feb 2026',(58,52,34,60,55,45,62,70),'Caught this one warming up on a reed before the light got too harsh.'),
  frame('dragonflies','Wandering Glider','dragonfly','DSC0233',R7,MACRO_LENS,'100mm','f/6.3','1/800s','320','Velavadar National Park, Gujarat','02 Aug 2025',(54,50,30,58,52,42,60,68),'These migrate in huge numbers after the first rains — worth the mud.'),
  frame('dragonflies','Ruddy Marsh Skimmer','dragonfly','DSC0455',R7,MACRO_LENS,'100mm','f/8','1/500s','320','Thol Lake Bird Sanctuary, Gujarat','21 Sep 2025',(55,48,32,56,54,44,65,72),'Compound eyes are the whole reason I got into macro. Still get a kick out of this shot.'),
  frame('dragonflies','Common Clubtail','dragonfly','DSC0510',R7,MACRO_LENS,'100mm','f/7.1','1/640s','400','Western Ghats, near Pune','11 Jul 2025',(50,46,28,55,50,40,58,64),'Perched mid-stream on a wet rock, right where the field guide said it would be.'),
  frame('damselflies','Blue Bushdart','damselfly','DSC0067',R7,MACRO_LENS,'100mm','f/6.3','1/800s','500','Home patch, Ahmedabad','29 Aug 2025',(60,50,30,55,58,46,55,66),"Fifteen minutes from home. You don't always need to travel far."),
  frame('damselflies','Pygmy Dartlet','damselfly','DSC0098',R7,MACRO_LENS,'100mm','f/7.1','1/640s','640','Western Ghats, near Pune','12 Jul 2025',(56,49,29,57,56,44,60,63),'One of the smallest odonates I have photographed — a real patience test.'),
  frame('birds','Painted Stork','wetland','DSC0810',R7,TELE_LENS,'420mm','f/7.1','1/2000s','640','Thol Lake Bird Sanctuary, Gujarat','03 Jan 2026',(50,46,28,58,52,40,40,55),'Winter crowd at Thol. This one kept its distance, so 420mm did the work.'),
  frame('birds','Great Hornbill','raptor','DSC1140',R7,TELE_LENS,'500mm','f/6.3','1/1600s','800','Kaziranga National Park, Assam','16 Mar 2026',(62,55,35,50,60,42,48,58),'First hornbill of the trip. Spent twenty minutes just watching before I lifted the camera.'),
  frame('birds','Indian Roller','bird','DSC0640',R7,TELE_LENS,'400mm','f/5.6','1/2500s','500','Velavadar National Park, Gujarat','02 Aug 2025',(58,50,30,52,55,40,45,60),'Common bird, uncommon light — that turquoise only shows up properly at golden hour.'),
  frame('birds','Sarus Crane','wetland','DSC0902',R7,TELE_LENS,'380mm','f/8','1/1600s','500','Thol Lake Bird Sanctuary, Gujarat','04 Jan 2026',(52,48,30,55,54,42,42,52),"Gujarat's state bird, and it never gets old seeing a pair together."),
  frame('mammals','Royal Bengal Tiger','mammal','DSC1290',R7,TELE_LENS,'480mm','f/6.3','1/1250s','1000','Kaziranga National Park, Assam','18 Mar 2026',(45,60,30,65,50,55,58,50),'A three-second window as it crossed the trail. No time to think, just shoot.'),
  frame('mammals','Indian One-Horned Rhinoceros','rhino','DSC1305',R7,TELE_LENS,'350mm','f/7.1','1/1000s','640','Kaziranga National Park, Assam','17 Mar 2026',(48,55,32,60,52,50,55,48),'Kaziranga is basically built around this animal, and it still stops you in your tracks.'),
  frame('macro','Damselfly, compound eye detail','macro','DSC0470',R7,MACRO_LENS,'100mm','f/9','1/320s','320','Thol Lake Bird Sanctuary, Gujarat','22 Sep 2025',(53,47,30,54,52,42,68,60),'Got closer than I probably should have. It let me.'),
  frame('wetlands','Thol Lake, first light','forest','DSC0002',R7,TELE_LENS,'24mm','f/9','1/125s','200','Thol Lake Bird Sanctuary, Gujarat','03 Jan 2026',(50,52,40,45,48,38,50,45),'Before the crowds, before the noise. My favourite hour to be there.'),
]

gallery_chips = ['all','birds','mammals','macro','dragonflies','damselflies','wetlands','landscape','street']
chipbar_html = '<div class="chipbar">' + ''.join(
    f'<button class="chip{" is-active" if c=="all" else ""}" data-filter="{c}">{c.capitalize() if c!="all" else "All"}</button>'
    for c in gallery_chips
) + '</div>'

gallery_body = f'''
        <section class="hero" style="padding-bottom:26px;">
          <p class="hero-eyebrow">All Photographs</p>
          <h1 style="font-size:clamp(28px,4vw,42px);">The full catalog.</h1>
          <p>Everything I've kept from the field — filter by collection, or click a frame to see how it was shot.</p>
        </section>
        {chipbar_html}
        <div class="grid">{''.join(gallery_frames)}
        </div>
'''

page('gallery.html', 'All Work — Rahil', 'Full wildlife and macro photography catalog, filterable by collection.',
     'Library <b>/</b> <b>All Photographs</b>', 'gallery', gallery_body)

# =====================================================================
# TRIPS INDEX
# =====================================================================
trips_body = '''
        <section class="hero" style="padding-bottom:26px;">
          <p class="hero-eyebrow">Collections</p>
          <h1 style="font-size:clamp(28px,4vw,42px);">Trips.</h1>
          <p>Each trip is its own small catalog — where I went, what I was chasing, and what actually showed up.</p>
        </section>

        <div class="trip-cards">

          <a class="trip-card" href="trip-kaziranga.html">
            <div class="trip-card-top"><span class="trip-card-year">MAR 2026</span></div>
            <h3>Kaziranga National Park</h3>
            <p>Assam · rhinos, a tiger crossing, and more hornbills than I could keep up with.</p>
            <div class="trip-card-foot"><span>6 selects</span><span>View trip →</span></div>
          </a>

          <a class="trip-card" href="trip-thol.html">
            <div class="trip-card-top"><span class="trip-card-year">WINTER 25/26</span></div>
            <h3>Thol Lake Bird Sanctuary</h3>
            <p>Gujarat · the local patch — storks, cranes, and dragonflies through most of the year.</p>
            <div class="trip-card-foot"><span>6 selects</span><span>View trip →</span></div>
          </a>

          <a class="trip-card" href="trip-velavadar.html">
            <div class="trip-card-top"><span class="trip-card-year">AUG 2025</span></div>
            <h3>Velavadar National Park</h3>
            <p>Gujarat · blackbuck grassland, migrating dragonflies after the first rains.</p>
            <div class="trip-card-foot"><span>4 selects</span><span>View trip →</span></div>
          </a>

          <a class="trip-card" href="trip-westernghats.html">
            <div class="trip-card-top"><span class="trip-card-year">JUL 2025</span></div>
            <h3>Western Ghats, near Pune</h3>
            <p>Maharashtra · monsoon odonates, streamside clubtails, a lot of mud.</p>
            <div class="trip-card-foot"><span>4 selects</span><span>View trip →</span></div>
          </a>

        </div>
'''
page('trips.html', 'Trips — Rahil', 'Trip-by-trip photography collections.',
     'Library <b>/</b> <b>Collections</b> <b>/</b> <b>Trips</b>', 'trips', trips_body)

# =====================================================================
# TRIP PAGES
# =====================================================================
def trip_page(filename, title, place, dates, count, note, frames_html):
    body = f'''
        <div class="trip-header">
          <p class="hero-eyebrow">Collection</p>
          <h1 style="font-family:var(--font-display);font-weight:600;font-size:clamp(28px,4vw,42px);margin:0 0 10px;">{title}</h1>
          <p style="color:var(--ink-dim);max-width:600px;margin:0;">{note}</p>
          <div class="trip-meta-row">
            <span><b>Location</b>{place}</span>
            <span><b>Dates</b>{dates}</span>
            <span><b>Frames kept</b>{count}</span>
          </div>
        </div>
        <div class="grid">{frames_html}
        </div>
        <p style="margin-top:32px;"><a href="trips.html" class="btn">← Back to trips</a></p>
'''
    page(filename, f'{title} — Rahil', f'Photographs from {title}, {place}.',
         f'Library <b>/</b> Collections <b>/</b> <b>{title}</b>', 'trips', body)

kaziranga_frames = ''.join([
  frame('birds','Great Hornbill','raptor','DSC1140',R7,TELE_LENS,'500mm','f/6.3','1/1600s','800','Kaziranga National Park, Assam','16 Mar 2026',(62,55,35,50,60,42,48,58),'First hornbill of the trip. Spent twenty minutes just watching before I lifted the camera.'),
  frame('mammals','Royal Bengal Tiger','mammal','DSC1290',R7,TELE_LENS,'480mm','f/6.3','1/1250s','1000','Kaziranga National Park, Assam','18 Mar 2026',(45,60,30,65,50,55,58,50),'A three-second window as it crossed the trail. No time to think, just shoot.'),
  frame('mammals','Indian One-Horned Rhinoceros','rhino','DSC1305',R7,TELE_LENS,'350mm','f/7.1','1/1000s','640','Kaziranga National Park, Assam','17 Mar 2026',(48,55,32,60,52,50,55,48),'Kaziranga is basically built around this animal, and it still stops you in your tracks.'),
  frame('birds','Swamp Francolin','bird','DSC1180',R7,TELE_LENS,'420mm','f/6.3','1/1000s','640','Kaziranga National Park, Assam','16 Mar 2026',(55,50,30,55,54,45,50,55),'Skittish and low in the grass — took three mornings to get this clean a look.'),
  frame('mammals','Wild Water Buffalo','mammal','DSC1210',R7,TELE_LENS,'300mm','f/8','1/800s','500','Kaziranga National Park, Assam','17 Mar 2026',(50,52,32,58,50,48,50,45),'Massive animal, completely unbothered by the jeep.'),
  frame('wetlands','Kaziranga grassland, evening','forest','DSC1002',R7,TELE_LENS,'35mm','f/9','1/250s','250','Kaziranga National Park, Assam','16 Mar 2026',(48,50,38,48,46,40,48,42),'The light here in the last hour is unlike anywhere else I have shot.'),
])
trip_page('trip-kaziranga.html', 'Kaziranga National Park', 'Assam, India', '16–19 Mar 2026', '6',
          'Three days in the jeep, mostly at first light. This trip was less about a shot list and more about seeing how much shows up if you just sit still.',
          kaziranga_frames)

thol_frames = ''.join([
  frame('birds','Painted Stork','wetland','DSC0810',R7,TELE_LENS,'420mm','f/7.1','1/2000s','640','Thol Lake Bird Sanctuary, Gujarat','03 Jan 2026',(50,46,28,58,52,40,40,55),'Winter crowd at Thol. This one kept its distance, so 420mm did the work.'),
  frame('birds','Sarus Crane','wetland','DSC0902',R7,TELE_LENS,'380mm','f/8','1/1600s','500','Thol Lake Bird Sanctuary, Gujarat','04 Jan 2026',(52,48,30,55,54,42,42,52),"Gujarat's state bird, and it never gets old seeing a pair together."),
  frame('dragonflies','Blue Dasher','dragonfly','DSC0192',R7,MACRO_LENS,'100mm','f/5.6','1/1000s','400','Thol Lake Bird Sanctuary, Gujarat','14 Feb 2026',(58,52,34,60,55,45,62,70),'Caught this one warming up on a reed before the light got too harsh.'),
  frame('dragonflies','Ruddy Marsh Skimmer','dragonfly','DSC0455',R7,MACRO_LENS,'100mm','f/8','1/500s','320','Thol Lake Bird Sanctuary, Gujarat','21 Sep 2025',(55,48,32,56,54,44,65,72),'Compound eyes are the whole reason I got into macro. Still get a kick out of this shot.'),
  frame('macro','Damselfly, compound eye detail','macro','DSC0470',R7,MACRO_LENS,'100mm','f/9','1/320s','320','Thol Lake Bird Sanctuary, Gujarat','22 Sep 2025',(53,47,30,54,52,42,68,60),'Got closer than I probably should have. It let me.'),
  frame('wetlands','Thol Lake, first light','forest','DSC0002',R7,TELE_LENS,'24mm','f/9','1/125s','200','Thol Lake Bird Sanctuary, Gujarat','03 Jan 2026',(50,52,40,45,48,38,50,45),'Before the crowds, before the noise. My favourite hour to be there.'),
])
trip_page('trip-thol.html', 'Thol Lake Bird Sanctuary', 'Gujarat, India', 'Ongoing — year-round local patch', '6',
          'Not really a "trip" so much as a habit — close enough to visit often, and it changes completely between seasons.',
          thol_frames)

velavadar_frames = ''.join([
  frame('dragonflies','Wandering Glider','dragonfly','DSC0233',R7,MACRO_LENS,'100mm','f/6.3','1/800s','320','Velavadar National Park, Gujarat','02 Aug 2025',(54,50,30,58,52,42,60,68),'These migrate in huge numbers after the first rains — worth the mud.'),
  frame('birds','Indian Roller','bird','DSC0640',R7,TELE_LENS,'400mm','f/5.6','1/2500s','500','Velavadar National Park, Gujarat','02 Aug 2025',(58,50,30,52,55,40,45,60),'Common bird, uncommon light — that turquoise only shows up properly at golden hour.'),
  frame('mammals','Blackbuck','mammal','DSC0680',R7,TELE_LENS,'350mm','f/6.3','1/1600s','500','Velavadar National Park, Gujarat','02 Aug 2025',(52,54,32,55,52,46,52,48),'Velavadar is basically one enormous blackbuck lek. Worth going just for this.'),
  frame('wetlands','Velavadar grassland','forest','DSC0700',R7,TELE_LENS,'28mm','f/9','1/200s','200','Velavadar National Park, Gujarat','02 Aug 2025',(48,50,38,48,46,40,48,42),'Flattest, most open landscape I shoot in — completely different discipline to macro.'),
])
trip_page('trip-velavadar.html', 'Velavadar National Park', 'Gujarat, India', '02 Aug 2025', '4',
          "A day trip built around blackbuck and the post-monsoon dragonfly migration — didn't expect the Roller to steal the show.",
          velavadar_frames)

westernghats_frames = ''.join([
  frame('dragonflies','Common Clubtail','dragonfly','DSC0510',R7,MACRO_LENS,'100mm','f/7.1','1/640s','400','Western Ghats, near Pune','11 Jul 2025',(50,46,28,55,50,40,58,64),'Perched mid-stream on a wet rock, right where the field guide said it would be.'),
  frame('damselflies','Pygmy Dartlet','damselfly','DSC0098',R7,MACRO_LENS,'100mm','f/7.1','1/640s','640','Western Ghats, near Pune','12 Jul 2025',(56,49,29,57,56,44,60,63),'One of the smallest odonates I have photographed — a real patience test.'),
  frame('wetlands','Monsoon stream, Western Ghats','forest','DSC0130',R7,TELE_LENS,'24mm','f/10','1/60s','200','Western Ghats, near Pune','11 Jul 2025',(46,48,42,44,44,38,45,40),'Everything is green and everything is wet. Gear cleanup takes longer than the shoot.'),
  frame('macro','Damselfly on fern','macro','DSC0145',R7,MACRO_LENS,'100mm','f/8','1/400s','320','Western Ghats, near Pune','12 Jul 2025',(54,48,30,54,52,42,64,62),'Monsoon macro is a different sport — everything moves, including the ground you are standing on.'),
])
trip_page('trip-westernghats.html', 'Western Ghats, near Pune', 'Maharashtra, India', '11–12 Jul 2025', '4',
          'A monsoon weekend chasing streamside odonates. Slower, muddier, and more rewarding than most of my dry-season trips.',
          westernghats_frames)

print("done")
