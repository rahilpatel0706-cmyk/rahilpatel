// ============================================================
// Sidebar toggle (mobile)
// ============================================================
(function(){
  const toggle = document.querySelector('.sidebar-toggle');
  const sidebar = document.querySelector('.sidebar');
  if(!toggle || !sidebar) return;
  toggle.addEventListener('click', ()=>{
    sidebar.classList.toggle('is-open');
  });
  document.addEventListener('click', (e)=>{
    if(sidebar.classList.contains('is-open') && !sidebar.contains(e.target) && !toggle.contains(e.target)){
      sidebar.classList.remove('is-open');
    }
  });
})();

// ============================================================
// Collection chip filters (gallery / trip pages)
// ============================================================
(function(){
  const chipbar = document.querySelector('.chipbar');
  if(!chipbar) return;
  const chips = chipbar.querySelectorAll('.chip');
  const frames = document.querySelectorAll('.frame');
  chips.forEach(chip=>{
    chip.addEventListener('click', ()=>{
      chips.forEach(c=>c.classList.remove('is-active'));
      chip.classList.add('is-active');
      const filter = chip.dataset.filter;
      frames.forEach(f=>{
        const match = filter === 'all' || f.dataset.collection === filter;
        f.style.display = match ? '' : 'none';
      });
    });
  });
})();

// ============================================================
// Home intro — autofocus hunt-and-lock (index.html only).
// Plays once per browser session, skips instantly on click/key,
// and never runs if the visitor prefers reduced motion.
// ============================================================
(function(){
  if(!document.body.classList.contains('af-pending')) return;
  const overlay = document.querySelector('.af-intro');
  if(!overlay) return;

  const scatterBrackets = Array.from(overlay.querySelectorAll('.af-bracket:not(.af-bracket--lock)'));
  const lock = overlay.querySelector('.af-bracket--lock');
  const heroTarget = document.querySelector('.hero-focus-target');
  let done = false;
  const timers = [];

  function jitter(bracket){
    const top = parseFloat(bracket.style.top);
    const left = parseFloat(bracket.style.left);
    bracket.style.top = (top + (Math.random()*10 - 5)) + '%';
    bracket.style.left = (left + (Math.random()*10 - 5)) + '%';
  }

  function finish(){
    if(done) return;
    done = true;
    timers.forEach(clearTimeout);
    document.body.classList.remove('af-pending');
    document.body.classList.add('af-done');
    overlay.style.display = 'none';
    try{ sessionStorage.setItem('afIntroPlayed', '1'); }catch(e){}
  }

  // scattered AF points appear
  scatterBrackets.forEach((b, i)=>{
    timers.push(setTimeout(()=> b.classList.add('is-visible'), 60 * i));
  });

  // two quick "hunting" jumps, like a camera struggling to lock
  timers.push(setTimeout(()=> scatterBrackets.forEach(jitter), 260));
  timers.push(setTimeout(()=> scatterBrackets.forEach(jitter), 480));

  // converge onto the headline and lock
  timers.push(setTimeout(()=>{
    scatterBrackets.forEach(b=>{ b.classList.remove('is-visible'); b.classList.add('is-fading'); });
    if(heroTarget && lock){
      const rect = heroTarget.getBoundingClientRect();
      lock.style.left = (rect.left + rect.width / 2) + 'px';
      lock.style.top = (rect.top + rect.height / 2) + 'px';
      lock.style.width = Math.min(rect.width + 40, 340) + 'px';
      lock.style.height = (rect.height + 30) + 'px';
      lock.classList.add('is-lock');
    }
  }, 700));

  // flash confirm + sharpen the headline
  timers.push(setTimeout(()=>{
    if(lock) lock.classList.add('is-flash');
    document.body.classList.remove('af-pending');
  }, 950));

  timers.push(setTimeout(finish, 1450));

  overlay.addEventListener('click', finish);
  document.addEventListener('keydown', finish, { once:true });
})();

// ============================================================
// Develop module — click a frame to open the "develop" view
// with a real EXIF readout pulled from each photo's data
// attributes.
// ============================================================
(function(){
  const overlay = document.querySelector('.develop-overlay');
  if(!overlay) return;

  const els = {
    art: overlay.querySelector('.develop-image-art'),
    caption: overlay.querySelector('.develop-caption p'),
    camera: overlay.querySelector('[data-f="camera"]'),
    lens: overlay.querySelector('[data-f="lens"]'),
    focal: overlay.querySelector('[data-f="focal"]'),
    aperture: overlay.querySelector('[data-f="aperture"]'),
    shutter: overlay.querySelector('[data-f="shutter"]'),
    iso: overlay.querySelector('[data-f="iso"]'),
    location: overlay.querySelector('[data-f="location"]'),
    species: overlay.querySelector('[data-f="species"]'),
  };

  function openFrame(frame){
    const d = frame.dataset;
    const artSource = frame.querySelector('.frame-art');
    els.art.innerHTML = artSource ? artSource.innerHTML : '';
    els.art.className = 'develop-image-art ' + (artSource ? artSource.className.replace('frame-art','').trim() : '');

    // the grid only ever loads the small thumbnail — swap in the full-res
    // version now that the photo is actually being viewed large
    const modalImg = els.art.querySelector('img[data-full]');
    if(modalImg && modalImg.dataset.full){
      modalImg.src = modalImg.dataset.full;
    }

    els.caption.textContent = d.caption || '';
    els.camera.textContent = d.camera || '—';
    els.lens.textContent = d.lens || '—';
    els.focal.textContent = d.focal || '—';
    els.aperture.textContent = d.aperture || '—';
    els.shutter.textContent = d.shutter || '—';
    els.iso.textContent = d.iso || '—';
    els.location.textContent = d.location || '—';
    if(els.species) els.species.textContent = d.species || '—';

    overlay.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }

  document.querySelectorAll('.frame').forEach(frame=>{
    frame.addEventListener('click', ()=> openFrame(frame));
  });

  overlay.addEventListener('click', (e)=>{
    if(e.target === overlay) closeOverlay();
  });
  overlay.querySelector('.develop-close')?.addEventListener('click', closeOverlay);
  document.addEventListener('keydown', (e)=>{
    if(e.key === 'Escape') closeOverlay();
  });

  function closeOverlay(){
    overlay.classList.remove('is-open');
    document.body.style.overflow = '';
  }
})();

// ============================================================
// Site bird — trails the cursor for a while, then flies off to
// perch on a real UI landmark (logo, nav, status label). Click
// it while perched to send it off again. Runs on every page.
// ============================================================
(function(){
  const coarsePointer = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
  const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(coarsePointer || reduceMotion) return;

  const bird = document.createElement('div');
  bird.className = 'site-bird';
  bird.setAttribute('aria-hidden', 'true');
  bird.innerHTML = `<div class="site-bird-flip">
    <svg viewBox="0 0 100 60" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M15 34 L2 30"/>
      <path d="M15 36 L2 42"/>
      <ellipse cx="42" cy="32" rx="22" ry="12" fill="currentColor" fill-opacity="0.18"/>
      <circle cx="66" cy="24" r="9" fill="currentColor" fill-opacity="0.18"/>
      <path d="M74 22 L87 20"/>
      <circle cx="68" cy="22" r="1.4" fill="currentColor" stroke="none"/>
      <path class="bird-wing" d="M38 26 Q28 8 52 13 Q42 22 38 26 Z" fill="currentColor" fill-opacity="0.35"/>
    </svg>
  </div>`;
  document.body.appendChild(bird);

  let mouseX = window.innerWidth * 0.5;
  let mouseY = window.innerHeight * 0.35;
  let posX = mouseX, posY = mouseY;
  let mode = 'idle'; // 'follow' | 'toPerch' | 'perched'
  let followUntil = 0;
  let perchTarget = null;
  let raf = null;

  document.addEventListener('mousemove', (e)=>{
    mouseX = e.clientX;
    mouseY = e.clientY;
  });

  function getPerches(){
    const selectors = ['.brand-mark', '.sidebar-footer span', '.rec-label', '.nav-list a.active'];
    const found = [];
    selectors.forEach(sel=>{
      const el = document.querySelector(sel);
      if(!el) return;
      const r = el.getBoundingClientRect();
      if(r.width || r.height) found.push({ x: r.left + r.width / 2, y: r.top - 8 });
    });
    return found.length ? found : [{ x: 60, y: 60 }];
  }

  function place(x, y){
    bird.style.left = x + 'px';
    bird.style.top = y + 'px';
  }

  function updateFacing(dx){
    if(dx < -1) bird.classList.add('face-left');
    else if(dx > 1) bird.classList.remove('face-left');
  }

  function loop(){
    if(mode === 'follow'){
      posX += (mouseX - posX) * 0.07;
      posY += (mouseY - posY) * 0.07;
      updateFacing(mouseX - posX);
      place(posX, posY);
      if(Date.now() > followUntil){
        flyToPerch();
        return;
      }
      raf = requestAnimationFrame(loop);
    } else if(mode === 'toPerch'){
      posX += (perchTarget.x - posX) * 0.06;
      posY += (perchTarget.y - posY) * 0.06;
      updateFacing(perchTarget.x - posX);
      place(posX, posY);
      if(Math.hypot(perchTarget.x - posX, perchTarget.y - posY) < 4){
        settle();
        return;
      }
      raf = requestAnimationFrame(loop);
    }
  }

  function flyToPerch(){
    mode = 'toPerch';
    const perches = getPerches();
    perchTarget = perches[Math.floor(Math.random() * perches.length)];
    raf = requestAnimationFrame(loop);
  }

  function settle(){
    mode = 'perched';
    place(perchTarget.x, perchTarget.y);
    bird.classList.add('is-perched');
    if(raf) cancelAnimationFrame(raf);
  }

  function startFollow(){
    mode = 'follow';
    followUntil = Date.now() + 5000 + Math.random() * 5000; // 5–10s
    bird.classList.remove('is-perched');
    bird.classList.add('is-active');
    loop();
  }

  bird.addEventListener('click', ()=>{
    if(mode === 'perched') startFollow();
  });

  function begin(){ setTimeout(startFollow, 900); }

  if(document.body.classList.contains('af-pending')){
    const obs = new MutationObserver(()=>{
      if(!document.body.classList.contains('af-pending')){
        obs.disconnect();
        begin();
      }
    });
    obs.observe(document.body, { attributes:true, attributeFilter:['class'] });
  } else {
    begin();
  }
})();
