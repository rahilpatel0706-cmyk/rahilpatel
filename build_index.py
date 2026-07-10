#!/usr/bin/env python3
from build import page

# Runs once per page load, before the hero renders, so there's no flash
# of a sharp headline before the autofocus-intro blurs it.
PRE_BODY = '''
<script>
(function(){
  try{
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var played = sessionStorage.getItem('afIntroPlayed');
    if(!reduce && !played){
      document.body.classList.add('af-pending');
    }
  }catch(e){}
})();
</script>

<div class="af-intro" aria-hidden="true">
  <div class="af-bracket" style="top:22%;left:16%;"><svg viewBox="0 0 100 100"><path d="M10 30 L10 10 L30 10" stroke="currentColor" stroke-width="4" fill="none"/><path d="M70 10 L90 10 L90 30" stroke="currentColor" stroke-width="4" fill="none"/><path d="M90 70 L90 90 L70 90" stroke="currentColor" stroke-width="4" fill="none"/><path d="M30 90 L10 90 L10 70" stroke="currentColor" stroke-width="4" fill="none"/></svg></div>
  <div class="af-bracket" style="top:68%;left:74%;"><svg viewBox="0 0 100 100"><path d="M10 30 L10 10 L30 10" stroke="currentColor" stroke-width="4" fill="none"/><path d="M70 10 L90 10 L90 30" stroke="currentColor" stroke-width="4" fill="none"/><path d="M90 70 L90 90 L70 90" stroke="currentColor" stroke-width="4" fill="none"/><path d="M30 90 L10 90 L10 70" stroke="currentColor" stroke-width="4" fill="none"/></svg></div>
  <div class="af-bracket" style="top:38%;left:55%;"><svg viewBox="0 0 100 100"><path d="M10 30 L10 10 L30 10" stroke="currentColor" stroke-width="4" fill="none"/><path d="M70 10 L90 10 L90 30" stroke="currentColor" stroke-width="4" fill="none"/><path d="M90 70 L90 90 L70 90" stroke="currentColor" stroke-width="4" fill="none"/><path d="M30 90 L10 90 L10 70" stroke="currentColor" stroke-width="4" fill="none"/></svg></div>
  <div class="af-bracket" style="top:78%;left:28%;"><svg viewBox="0 0 100 100"><path d="M10 30 L10 10 L30 10" stroke="currentColor" stroke-width="4" fill="none"/><path d="M70 10 L90 10 L90 30" stroke="currentColor" stroke-width="4" fill="none"/><path d="M90 70 L90 90 L70 90" stroke="currentColor" stroke-width="4" fill="none"/><path d="M30 90 L10 90 L10 70" stroke="currentColor" stroke-width="4" fill="none"/></svg></div>
  <div class="af-bracket" style="top:14%;left:64%;"><svg viewBox="0 0 100 100"><path d="M10 30 L10 10 L30 10" stroke="currentColor" stroke-width="4" fill="none"/><path d="M70 10 L90 10 L90 30" stroke="currentColor" stroke-width="4" fill="none"/><path d="M90 70 L90 90 L70 90" stroke="currentColor" stroke-width="4" fill="none"/><path d="M30 90 L10 90 L10 70" stroke="currentColor" stroke-width="4" fill="none"/></svg></div>
  <div class="af-bracket af-bracket--lock" style="top:50%;left:50%;"><svg viewBox="0 0 100 100"><path d="M10 30 L10 10 L30 10" stroke="currentColor" stroke-width="4" fill="none"/><path d="M70 10 L90 10 L90 30" stroke="currentColor" stroke-width="4" fill="none"/><path d="M90 70 L90 90 L70 90" stroke="currentColor" stroke-width="4" fill="none"/><path d="M30 90 L10 90 L10 70" stroke="currentColor" stroke-width="4" fill="none"/></svg></div>
  <span class="af-skip">tap to skip</span>
</div>
'''

HERO_SECTION = '''
        <section class="hero">
          <p class="hero-eyebrow">Field Catalog — 2026</p>
          <h1 class="hero-focus-target">Small things,<br><em>slow mornings,</em><br>wetland light.</h1>
          <p>I shoot dragonflies, damselflies and birds close to home in Gujarat, and further out on trips through Assam and beyond. This is the catalog — the frames I kept.</p>
          <div class="hero-actions">
            <a href="gallery.html" class="btn btn-solid">View all work</a>
            <a href="trips.html" class="btn">Browse trips</a>
          </div>
        </section>
'''

body = HERO_SECTION + '''
        <p class="nav-label" style="margin-bottom:14px;">Recent selects</p>
        <div class="grid">

          <figure class="frame" data-collection="macro" data-species="Blue Dasher, wings open"
            data-camera="Canon EOS R7" data-lens="RF 100mm Macro" data-focal="100mm" data-aperture="f/5.6"
            data-shutter="1/1000s" data-iso="400" data-location="Thol Lake Bird Sanctuary, Gujarat" data-date="14 Feb 2026"
            data-exposure="58" data-contrast="52" data-highlights="34" data-shadows="60" data-whites="55" data-blacks="45" data-clarity="62" data-vibrance="70"
            data-caption="Caught this one warming up on a reed before the light got too harsh.">
            <div class="frame-art frame-art--dragonfly">
              <svg viewBox="0 0 100 100" fill="none" stroke="#54d9c4" stroke-width="1.4"><line x1="50" y1="15" x2="50" y2="88"/><ellipse cx="30" cy="35" rx="22" ry="7" transform="rotate(-20 30 35)"/><ellipse cx="70" cy="35" rx="22" ry="7" transform="rotate(20 70 35)"/><ellipse cx="32" cy="52" rx="20" ry="6" transform="rotate(-12 32 52)"/><ellipse cx="68" cy="52" rx="20" ry="6" transform="rotate(12 68 52)"/><circle cx="50" cy="12" r="5"/></svg>
            </div>
            <div class="frame-hover-info"><span>IMG_0192</span><span>f/5.6 · 1/1000</span></div>
            <div class="frame-meta"><span class="frame-code">DSC0192</span><span class="frame-species">Blue Dasher</span></div>
          </figure>

          <figure class="frame" data-collection="birds" data-species="Painted Stork"
            data-camera="Canon EOS R7" data-lens="RF 100-500mm" data-focal="420mm" data-aperture="f/7.1"
            data-shutter="1/2000s" data-iso="640" data-location="Thol Lake Bird Sanctuary, Gujarat" data-date="03 Jan 2026"
            data-exposure="50" data-contrast="46" data-highlights="28" data-shadows="58" data-whites="52" data-blacks="40" data-clarity="40" data-vibrance="55"
            data-caption="Winter crowd at Thol. This one kept its distance, so 420mm did the work.">
            <div class="frame-art frame-art--wetland">
              <svg viewBox="0 0 100 100" fill="none" stroke="#8fd6c4" stroke-width="1.6"><path d="M50 20 C 45 30, 40 40, 45 55 L 45 85"/><path d="M45 22 L 65 10"/><path d="M45 55 L 30 85"/><path d="M45 55 L 60 85"/><line x1="20" y1="90" x2="80" y2="90"/></svg>
            </div>
            <div class="frame-hover-info"><span>IMG_0810</span><span>f/7.1 · 1/2000</span></div>
            <div class="frame-meta"><span class="frame-code">DSC0810</span><span class="frame-species">Painted Stork</span></div>
          </figure>

          <figure class="frame" data-collection="birds" data-species="Great Hornbill"
            data-camera="Canon EOS R7" data-lens="RF 100-500mm" data-focal="500mm" data-aperture="f/6.3"
            data-shutter="1/1600s" data-iso="800" data-location="Kaziranga National Park, Assam" data-date="16 Mar 2026"
            data-exposure="62" data-contrast="55" data-highlights="35" data-shadows="50" data-whites="60" data-blacks="42" data-clarity="48" data-vibrance="58"
            data-caption="First hornbill of the trip. Spent twenty minutes just watching before I lifted the camera.">
            <div class="frame-art frame-art--raptor">
              <svg viewBox="0 0 100 100" fill="none" stroke="#e8a33d" stroke-width="1.6"><ellipse cx="50" cy="55" rx="24" ry="30"/><circle cx="50" cy="28" r="14"/><path d="M62 26 L74 30 L62 34 Z" fill="#e8a33d" stroke="none"/></svg>
            </div>
            <div class="frame-hover-info"><span>IMG_1140</span><span>f/6.3 · 1/1600</span></div>
            <div class="frame-meta"><span class="frame-code">DSC1140</span><span class="frame-species">Great Hornbill</span></div>
          </figure>

          <figure class="frame" data-collection="mammals" data-species="Royal Bengal Tiger"
            data-camera="Canon EOS R7" data-lens="RF 100-500mm" data-focal="480mm" data-aperture="f/6.3"
            data-shutter="1/1250s" data-iso="1000" data-location="Kaziranga National Park, Assam" data-date="18 Mar 2026"
            data-exposure="45" data-contrast="60" data-highlights="30" data-shadows="65" data-whites="50" data-blacks="55" data-clarity="58" data-vibrance="50"
            data-caption="A three-second window as it crossed the trail. No time to think, just shoot.">
            <div class="frame-art frame-art--mammal">
              <svg viewBox="0 0 100 100" fill="none" stroke="#e0a36b" stroke-width="1.4"><ellipse cx="50" cy="55" rx="34" ry="28"/><path d="M25 40 L15 20 M75 40 L85 20 M30 30 L35 50 M70 30 L65 50 M40 25 L42 55 M60 25 L58 55"/><circle cx="38" cy="55" r="2" fill="#e0a36b" stroke="none"/><circle cx="62" cy="55" r="2" fill="#e0a36b" stroke="none"/></svg>
            </div>
            <div class="frame-hover-info"><span>IMG_1290</span><span>f/6.3 · 1/1250</span></div>
            <div class="frame-meta"><span class="frame-code">DSC1290</span><span class="frame-species">Royal Bengal Tiger</span></div>
          </figure>

          <figure class="frame" data-collection="macro" data-species="Ruddy Marsh Skimmer"
            data-camera="Canon EOS R7" data-lens="RF 100mm Macro" data-focal="100mm" data-aperture="f/8"
            data-shutter="1/500s" data-iso="320" data-location="Thol Lake Bird Sanctuary, Gujarat" data-date="21 Sep 2025"
            data-exposure="55" data-contrast="48" data-highlights="32" data-shadows="56" data-whites="54" data-blacks="44" data-clarity="65" data-vibrance="72"
            data-caption="Compound eyes are the whole reason I got into macro. Still get a kick out of this shot.">
            <div class="frame-art frame-art--macro">
              <svg viewBox="0 0 100 100" fill="none" stroke="#54d9c4" stroke-width="1.2"><circle cx="50" cy="50" r="34"/><circle cx="50" cy="50" r="34" stroke-dasharray="2 4"/><circle cx="50" cy="50" r="10" fill="#54d9c4" stroke="none"/></svg>
            </div>
            <div class="frame-hover-info"><span>IMG_0455</span><span>f/8 · 1/500</span></div>
            <div class="frame-meta"><span class="frame-code">DSC0455</span><span class="frame-species">Ruddy Marsh Skimmer</span></div>
          </figure>

          <figure class="frame" data-collection="damselflies" data-species="Blue Bushdart"
            data-camera="Canon EOS R7" data-lens="RF 100mm Macro" data-focal="100mm" data-aperture="f/6.3"
            data-shutter="1/800s" data-iso="500" data-location="Home patch, Ahmedabad" data-date="29 Aug 2025"
            data-exposure="60" data-contrast="50" data-highlights="30" data-shadows="55" data-whites="58" data-blacks="46" data-clarity="55" data-vibrance="66"
            data-caption="Fifteen minutes from home. You don't always need to travel far.">
            <div class="frame-art frame-art--damselfly">
              <svg viewBox="0 0 100 100" fill="none" stroke="#54d9c4" stroke-width="1.2"><line x1="50" y1="10" x2="50" y2="90"/><ellipse cx="46" cy="30" rx="4" ry="20" transform="rotate(5 46 30)"/><ellipse cx="54" cy="30" rx="4" ry="20" transform="rotate(-5 54 30)"/><circle cx="50" cy="8" r="4"/></svg>
            </div>
            <div class="frame-hover-info"><span>IMG_0067</span><span>f/6.3 · 1/800</span></div>
            <div class="frame-meta"><span class="frame-code">DSC0067</span><span class="frame-species">Blue Bushdart</span></div>
          </figure>

        </div>
'''

if __name__ == '__main__':
    page('index.html', 'Rahil — Wildlife &amp; Macro Photography',
         'Wildlife and macro photography portfolio — dragonflies, birds, and field notes from trips across India.',
         'Library <b>/</b> <b>All Photographs</b>', 'home', body, pre_body=PRE_BODY)
    print("done")
