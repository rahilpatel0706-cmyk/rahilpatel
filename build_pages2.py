#!/usr/bin/env python3
from build import page

# =====================================================================
# ABOUT
# =====================================================================
about_body = '''
        <div class="about-layout">

          <aside class="id-card">
            <div class="id-photo">
              <svg viewBox="0 0 100 100" fill="none" stroke="#54d9c4" stroke-width="1.2"><circle cx="50" cy="50" r="34"/><circle cx="50" cy="50" r="34" stroke-dasharray="2 4"/><circle cx="50" cy="50" r="10" fill="#54d9c4" stroke="none"/></svg>
            </div>
            <p class="id-name">Rahil</p>
            <p class="id-role">Wildlife &amp; Macro Photographer</p>
            <ul class="id-list">
              <li><b>Based</b><span>Ahmedabad, Gujarat</span></li>
              <li><b>Shooting since</b><span>2019</span></li>
              <li><b>Camera</b><span>Canon EOS R7</span></li>
              <li><b>Go-to lens</b><span>RF 100mm Macro</span></li>
              <li><b>Also carries</b><span>RF 100-500mm</span></li>
              <li><b>Day job</b><span>Hitech Pumps &amp; Motors</span></li>
              <li><b>Logs sightings on</b><span>eBird</span></li>
            </ul>
          </aside>

          <div class="about-body">

            <section>
              <p class="hero-eyebrow">About</p>
              <h2>Hey, I'm Rahil.</h2>
              <p>Photography is the thing I do before most people are awake. Dragonflies and damselflies are my main obsession — there's something about the compound eyes and the wing detail up close that never gets old, even after the hundredth species. Birds come a close second, mostly logged on trips or at the lake near home.</p>
              <p>Most of this site is built the same way I build everything else: no fuss, no unnecessary steps, just enough to get the point across. Same goes for how I shoot — I'd rather wait twenty minutes for the right angle than force a shot.</p>
            </section>

            <section>
              <h2>What I actually shoot</h2>
              <p>Macro is home base — odonates specifically, though I'll stop for any insect that holds still long enough. Birding fills in the rest, whether that's a regular weekend at Thol Lake or a proper trip out to somewhere like Kaziranga. I keep every sighting logged on eBird, partly for the data and partly because I like having the record.</p>
              <div class="about-tags">
                <span>Odonata</span><span>Macro</span><span>Birding</span><span>eBird</span><span>Field notes</span>
              </div>
            </section>

            <section>
              <h2>The day job</h2>
              <p>By day I run the digital and systems side of Hitech Pumps &amp; Motors — a pump and motor dealership my family has run out of Ahmedabad since 1988. Different muscles entirely: website, social media, some homemade tools to keep the business running smoother. It's a good contrast to standing in a wetland at 6am with a macro lens.</p>
            </section>

            <section>
              <h2>Off camera</h2>
              <p>I follow F1 closely — Carlos Sainz Jr. has my loyalty regardless of what car he's driving. I also have a soft spot for a good pun and spend more time than I'd like to admit building small, no-frills apps for myself. If you're looking to book me for event coverage or want to talk credentials for a shoot, that's a conversation I'm always up for.</p>
              <div class="hero-actions" style="margin-top:8px;">
                <a href="mailto:you@example.com" class="btn btn-solid">Get in touch</a>
                <a href="journal.html" class="btn">Read the journal</a>
              </div>
            </section>

          </div>
        </div>
'''
page('about.html', 'About — Rahil', 'About Rahil — wildlife and macro photographer based in Ahmedabad, Gujarat.',
     'Library <b>/</b> <b>Info</b> <b>/</b> <b>About</b>', 'about', about_body)

# =====================================================================
# JOURNAL LIST
# =====================================================================
journal_body = '''
        <section class="hero" style="padding-bottom:26px;">
          <p class="hero-eyebrow">Journal</p>
          <h1 style="font-size:clamp(28px,4vw,42px);">Field notes.</h1>
          <p>Trip write-ups, gear notes, and the occasional rant about mosquitoes. Fewer photos, more talking.</p>
        </section>

        <div class="journal-list">

          <a class="journal-item" href="journal-post.html">
            <span class="journal-date">16 MAR 2026</span>
            <div>
              <h3>Kaziranga, three days in: what I'd do differently</h3>
              <p>Notes from the jeep — timing, patience, and the one lens swap I regretted.</p>
            </div>
            <span class="journal-arrow">READ →</span>
          </a>

          <a class="journal-item" href="journal-post.html">
            <span class="journal-date">02 FEB 2026</span>
            <div>
              <h3>Why I got hooked on dragonflies</h3>
              <p>It started as a way to kill time between bird sightings. It did not stay that way.</p>
            </div>
            <span class="journal-arrow">READ →</span>
          </a>

          <a class="journal-item" href="journal-post.html">
            <span class="journal-date">14 SEP 2025</span>
            <div>
              <h3>You don't need to travel far — my home patch, revisited</h3>
              <p>Fifteen minutes from my house, there's more odonate diversity than most people expect.</p>
            </div>
            <span class="journal-arrow">READ →</span>
          </a>

          <a class="journal-item" href="journal-post.html">
            <span class="journal-date">03 JUL 2025</span>
            <div>
              <h3>What's actually in my macro bag</h3>
              <p>A short, honest gear list — what earns its space and what I stopped carrying.</p>
            </div>
            <span class="journal-arrow">READ →</span>
          </a>

        </div>
'''
page('journal.html', 'Journal — Rahil', 'Field notes, trip write-ups, and gear thoughts.',
     'Library <b>/</b> <b>Info</b> <b>/</b> <b>Journal</b>', 'journal', journal_body)

# =====================================================================
# SAMPLE JOURNAL POST
# =====================================================================
post_body = '''
        <article>
          <header class="post-header">
            <span class="journal-date">16 MAR 2026</span>
            <h1>Kaziranga, three days in: what I'd do differently</h1>
          </header>
          <div class="post-body">
            <p>Three days at Kaziranga taught me more about patience than any macro session ever has. On the first morning I went in with a shot list — hornbill in flight, rhino in open grass, the usual highlight reel. By the second evening the list was gone, and the trip was better for it.</p>

            <h2>Mornings decide the trip</h2>
            <p>Every good frame from this trip happened before 8am. The light softens fast once the sun clears the tree line, and the animals that are active early tend to disappear into the grass by mid-morning. If I go back, I'm skipping the late slots entirely and doubling up on first light instead.</p>

            <blockquote>The tiger crossing lasted maybe three seconds. No time to think about settings — just point, shoot, hope the autofocus caught up.</blockquote>

            <h2>One lens swap I regretted</h2>
            <p>I packed the macro lens for evenings back at the lodge, thinking I'd find something small to shoot once the light got flat. I never did — Kaziranga is built for the telephoto, and the macro lens mostly stayed in the bag. Next trip it stays home, and I take a second body instead.</p>

            <h2>What actually worked</h2>
            <p>Sitting still worked. More than once, staying in one spot for twenty minutes brought in more sightings than moving to the next likely spot would have. The swamp francolin shot from this trip only happened because I stopped walking.</p>

            <p>Already thinking about the next trip back — this time in the monsoon, when the park looks completely different.</p>
          </div>
        </article>

        <p style="margin-top:40px;"><a href="journal.html" class="btn">← Back to journal</a></p>
'''
page('journal-post.html', 'Kaziranga, three days in — Rahil', 'A field note from a three-day trip to Kaziranga National Park.',
     'Library <b>/</b> Info <b>/</b> Journal <b>/</b> <b>Post</b>', 'journal', post_body)

print("done")
