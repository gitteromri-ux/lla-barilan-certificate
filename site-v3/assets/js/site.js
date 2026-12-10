(function () {
  'use strict';
  var C = window.CERT_CONFIG || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var saveData = !!(navigator.connection && navigator.connection.saveData);
  var small = window.matchMedia('(max-width: 860px)');
  var root = document.documentElement;

  /* ---------- nav ---------- */
  var toggle = $('.nav-toggle'), menu = $('#menu');
  function setMenu(open) {
    menu.hidden = !open; toggle.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  }
  toggle.addEventListener('click', function () { setMenu(menu.hidden); });
  $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });

  /* ---------- hero: four options, footage always visible ---------- */
  var heroEl = $('.hero'), hvids = $$('.hv video');
  var phone = window.matchMedia('(max-width: 760px)').matches;
  var qs = new URLSearchParams(location.search);
  if (qs.has('clean')) root.classList.add('no-review');
  function playV(v) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
  function activeVids() { return hvids.filter(function (v) { return v.closest('.hv-' + heroEl.getAttribute('data-hero')) && v.offsetParent !== null; }); }
  function setHero(name) {
    if (!$('.hv-' + name)) name = 'nadav';
    heroEl.setAttribute('data-hero', name);
    $$('.review-opts button').forEach(function (b) { b.classList.toggle('on', b.dataset.set === name); });
    hvids.forEach(function (v) { if (!v.closest('.hv-' + name) && !v.paused) v.pause(); });
    activeVids().forEach(function (v) {
      if (!v.getAttribute('src')) {
        var m = phone && v.dataset.hsrcM;
        if (m && v.dataset.posterM) v.poster = v.dataset.posterM;
        v.muted = true; v.src = m || v.dataset.hsrc;
      }
      if (!saveData) playV(v);
    });
    heroEl.dispatchEvent(new CustomEvent('herochange'));
  }
  /* REVIEW ONLY: the one page alternates between the options; removed before go-live */
  var ORDER = ['nadav', 'live', 'science', 'courses'], EVERY = 8000, rvTimer = null;
  var rvBar = $('.review'), rvPlay = $('.js-rplay'), rvState = $('.js-rstate');
  function nextHero() {
    var i = ORDER.indexOf(heroEl.getAttribute('data-hero'));
    heroEl.classList.add('swap'); setHero(ORDER[(i + 1) % ORDER.length]);
  }
  function setAuto(on) {
    clearInterval(rvTimer); rvTimer = on ? setInterval(nextHero, EVERY) : null;
    if (!rvBar) return;
    rvBar.classList.toggle('auto', on);
    rvPlay.textContent = on ? 'Pause' : 'Play'; rvPlay.setAttribute('aria-pressed', String(on));
    rvState.textContent = on ? '· changes every 8 s' : '· paused';
  }
  $$('.review-opts button').forEach(function (b) { b.addEventListener('click', function () { setAuto(false); heroEl.classList.add('swap'); setHero(b.dataset.set); }); });
  if (rvPlay) rvPlay.addEventListener('click', function () { var on = !rvTimer; if (on) nextHero(); setAuto(on); });
  setHero(qs.get('hero') || heroEl.getAttribute('data-hero'));
  setAuto(!qs.has('hero') && !qs.has('clean'));
  if (!saveData) {
    var tryPlay = function () { activeVids().forEach(playV); };
    document.addEventListener('visibilitychange', function () { if (!document.hidden) tryPlay(); });
    ['touchstart', 'click'].forEach(function (e) { window.addEventListener(e, tryPlay, { once: true, passive: true }); });
  }

  /* course named on screen, in step with the footage (one clip per course) */
  var COURSES = ['The Science of Longevity – What Actually Extends Life?', 'Food as Medicine – Nutrition for Lifelong Health', 'Habits That Shape Health – Behavior Change and Longevity', 'Sleep, Stress, and Healthy Aging', 'Purpose, Meaning, and Emotional Wellbeing', 'Social Connection and Longevity'];
  $$('.js-montage').forEach(function (v) {
    var box = v.closest('.hv'), last = -1;
    v.addEventListener('timeupdate', function () {
      var i = Math.max(0, Math.min(5, Math.floor((v.currentTime + 0.2) / 2.2)));
      if (i === last) return; last = i;
      $('.js-cno', box).textContent = 'Course ' + (i + 1);
      $('.js-ctitle', box).textContent = COURSES[i];
      $$('.tick-bars i', box).forEach(function (b, k) { b.classList.toggle('on', k <= i); });
    });
  });

  /* science model: six course nodes on three orbits around a living cell */
  var sci = $('#sci');
  if (sci) {
    var orbits = [
      { r: 52, inc: 68, rot: -20, n: [1], sp: 0.20 },
      { r: 74, inc: 62, rot: 16, n: [2, 3, 4], sp: -0.12 },
      { r: 95, inc: 70, rot: -7, n: [5, 6], sp: 0.08 }
    ];
    var back = $('.sci-back', sci), front = $('.sci-front', sci), box = $('.sci-nodes', sci), nodes = [];
    var bh = '<circle r="99.500"/>', fh = '';
    orbits.forEach(function (o, oi) {
      o.ry = o.r * Math.cos(o.inc * Math.PI / 180); o.phi = o.rot * Math.PI / 180;
      bh += '<path transform="rotate(' + o.rot + ')" d="M' + (-o.r) + ',0 A' + o.r + ',' + o.ry + ' 0 0 1 ' + o.r + ',0"/>';
      fh += '<path transform="rotate(' + o.rot + ')" d="M' + o.r + ',0 A' + o.r + ',' + o.ry + ' 0 0 1 ' + (-o.r) + ',0"/>';
      o.n.forEach(function (num, k) {
        var el = document.createElement('b'); el.textContent = num; box.appendChild(el);
        nodes.push({ el: el, o: o, a0: (k / o.n.length) * Math.PI * 2 + oi * 1.1 + 0.6 });
      });
    });
    back.innerHTML = bh; front.innerHTML = fh;
    var draw = function (t) {
      var size = sci.offsetWidth; if (!size) return;
      nodes.forEach(function (n) {
        var th = n.a0 + t * n.o.sp, d = Math.sin(th);
        var x = n.o.r * Math.cos(th), y = n.o.ry * d;
        var X = (x * Math.cos(n.o.phi) - y * Math.sin(n.o.phi)) * size / 200, Y = (x * Math.sin(n.o.phi) + y * Math.cos(n.o.phi)) * size / 200;
        n.el.style.transform = 'translate(' + X.toFixed(1) + 'px,' + Y.toFixed(1) + 'px) scale(' + (1 + 0.16 * d).toFixed(3) + ')';
        n.el.style.opacity = (0.62 + 0.19 * (d + 1)).toFixed(2);
        n.el.style.zIndex = d > 0 ? 4 : 1;
      });
    };
    var t0 = performance.now();
    var loop = function (now) {
      if (heroEl.getAttribute('data-hero') === 'science' && heroIn) draw((now - t0) / 1000);
      requestAnimationFrame(loop);
    };
    draw(0);
    if (reduce) { heroEl.addEventListener('herochange', function () { draw(0); }); window.addEventListener('resize', function () { draw(0); }); }
    else requestAnimationFrame(loop);
  }

  /* ---------- lazy course footage ---------- */
  var vids = $$('video[data-src]');
  if ('IntersectionObserver' in window && !saveData) {
    var vio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src) v.src = v.dataset.src;
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else if (!v.paused) v.pause();
      });
    }, { rootMargin: '200px 400px' });
    vids.forEach(function (v) { vio.observe(v); });
  }

  /* ---------- reveal ---------- */
  var rv = $$('.facts > div, .pricecard, .chips li, .ccard, .steps li, .courses-after, .acad-p, .fold-head, .lede, .who-list li, .glance, .model-legend li, .strand, .sequence, .outcomes-list li, .scope-line, .ledger div, .zoom, .portrait, .roles div, .inst-grid > div, .aphea, .cert-text p, .paths article, .adm-grid > div, .jcard, .faq-list details, .lead');
  rv.forEach(function (el) {
    el.classList.add('rv');
    var sibs = el.parentNode ? Array.prototype.indexOf.call(el.parentNode.children, el) : 0;
    el.style.setProperty('--d', Math.min(sibs, 7) * 0.06 + 's');
  });
  if ('IntersectionObserver' in window && !reduce) {
    var rio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); rio.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(function (el) { rio.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('in'); });

  /* ---------- nav active + floaters ---------- */
  var links = {}; $$('.nav-links a').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  var hero = $('.hero'), request = $('#request'), heroIn = true, reqIn = false;
  function floaters() { root.classList.toggle('show-float', !heroIn && !reqIn); }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { heroIn = es[0].isIntersecting; floaters(); }, { threshold: 0.25 }).observe(hero);
    new IntersectionObserver(function (es) { reqIn = es[0].isIntersecting; floaters(); }, { threshold: 0.12 }).observe(request);
    var sio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var a = links[e.target.id]; if (!a) return;
        if (e.isIntersecting) { $$('.nav-links a.on').forEach(function (x) { x.classList.remove('on'); }); a.classList.add('on'); }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    $$('main section[id]').forEach(function (s) { sio.observe(s); });
  }
  if (C.whatsapp) $$('#wa, .mbar-wa').forEach(function (a) { a.href = C.whatsapp; });

  /* ---------- model: layers separate on scroll, legend highlights plates ---------- */
  var stack = $('#stack'), plates = $$('.plate'), legend = $$('.model-legend li');
  function mark(n) {
    plates.forEach(function (p) { p.classList.toggle('on', p.dataset.stage === n); });
    legend.forEach(function (l) { l.classList.toggle('on', l.dataset.stage === n); });
  }
  legend.forEach(function (l) {
    l.addEventListener('mouseenter', function () { mark(l.dataset.stage); });
    l.addEventListener('mouseleave', function () { mark(null); });
    l.addEventListener('click', function () { mark(l.dataset.stage); });
  });
  var scene = $('.model-scene'), cyc = 0, hold = false;
  if (scene) {
  legend.forEach(function (l) { l.addEventListener('mouseenter', function () { hold = true; }); l.addEventListener('mouseleave', function () { hold = false; }); });
  if (!reduce) setInterval(function () {
    if (hold) return; var r = scene.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight) return;
    cyc = cyc % 4 + 1; mark(String(cyc));
  }, 2400); else mark('1');
  if (!reduce && window.matchMedia('(hover:hover)').matches) {
    scene.addEventListener('pointermove', function (e) {
      var r = scene.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      stack.style.setProperty('--rz', (-40 + x * 16) + 'deg');
      stack.style.setProperty('--rx', (63 - y * 10) + 'deg');
    });
    scene.addEventListener('pointerleave', function () { stack.style.removeProperty('--rz'); stack.style.removeProperty('--rx'); });
  }
  }

  /* ---------- courses ---------- */
  var track = $('#track'), cnum = $('#cnum'), cards = $$('.course'), countEl = $('.courses-count');
  function setCount(i) {
    i = Math.max(0, Math.min(cards.length - 1, i));
    var n = cards[i].dataset.n;
    if (n === 'S4') { countEl.innerHTML = '<b>Stage 4</b>'; }
    else { countEl.innerHTML = '<b id="cnum">' + n + '</b> / 06'; }
  }
  if (track) track.addEventListener('scroll', function () {
    var mid = track.scrollLeft + track.clientWidth / 2, best = 0, bd = 1e9;
    cards.forEach(function (c, i) { var d = Math.abs(c.offsetLeft + c.offsetWidth / 2 - mid); if (d < bd) { bd = d; best = i; } });
    setCount(best);
  }, { passive: true });

  /* ---------- drawer ---------- */
  var drawer = $('#drawer'), lastFocus = null;
  function openDrawer(card) {
    $('#drawer-stage').textContent = $('.stage-tag', card).textContent;
    var h = $('h3', card).cloneNode(true); var sm = $('small', h); var label = sm ? sm.textContent : ''; if (sm) sm.remove();
    $('#drawer-title').textContent = (label ? label + ': ' : '') + h.textContent;
    $('#drawer-meta').hidden = card.classList.contains('course-s4');
    $('#drawer-body').innerHTML = $('.desc', card).innerHTML;
    lastFocus = document.activeElement;
    drawer.hidden = false; drawer.offsetWidth; drawer.classList.add('open');
    $('.drawer-x').focus();
  }
  function closeDrawer() {
    drawer.classList.remove('open');
    setTimeout(function () { drawer.hidden = true; }, 480);
    if (lastFocus) lastFocus.focus();
  }
  $$('[data-open]').forEach(function (b) { b.addEventListener('click', function () { openDrawer(b.closest('.course')); }); });
  if (drawer) $$('[data-close]', drawer).forEach(function (b) { b.addEventListener('click', closeDrawer); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { if (drawer && !drawer.hidden) closeDrawer(); if (!menu.hidden) setMenu(false); } });

  /* ---------- certificate tilt ---------- */
  var cert = $('#cert'), cs = $('.cert-scene');
  if (!reduce && window.matchMedia('(hover:hover)').matches) {
    cs.addEventListener('pointermove', function (e) {
      var r = cs.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      cert.style.setProperty('--ry', (x * 22) + 'deg');
      cert.style.setProperty('--rx', (-y * 16) + 'deg');
      cert.style.setProperty('--mx', (20 + (x + 0.5) * 60) + '%');
    });
    cs.addEventListener('pointerleave', function () { ['--ry', '--rx', '--mx'].forEach(function (k) { cert.style.removeProperty(k); }); });
  }

  /* ---------- scroll-driven motion (GSAP) ---------- */
  function motion() {
    if (reduce || !window.gsap || !window.ScrollTrigger) { if (stack) stack.style.setProperty('--p', 1); return; }
    gsap.registerPlugin(ScrollTrigger);
    if (stack) { stack.style.setProperty('--p', 0);
    ScrollTrigger.create({
      trigger: '.model-scene', start: 'top 85%', end: 'center 45%', scrub: 0.5,
      onUpdate: function (s) { stack.style.setProperty('--p', s.progress.toFixed(3)); }
    }); }
    gsap.fromTo(cert, { '--mx': '0%' }, { '--mx': '100%', ease: 'none', scrollTrigger: { trigger: cs, start: 'top 90%', end: 'bottom 10%', scrub: 0.6 } });
    gsap.fromTo(cert, { '--ry': '-36deg', '--rx': '20deg' }, { '--ry': '-13deg', '--rx': '8deg', ease: 'none', scrollTrigger: { trigger: cs, start: 'top 95%', end: 'center 55%', scrub: 0.6 } });

    var mm = gsap.matchMedia();
    if (track) mm.add('(min-width: 861px)', function () {
      var sec = $('.courses'); sec.classList.add('pin');
      track.scrollLeft = 0;
      var dist = function () { return Math.max(0, track.scrollWidth - window.innerWidth); };
      var tw = gsap.to(track, {
        x: function () { return -dist(); }, ease: 'none',
        scrollTrigger: {
          trigger: '.courses-pin', pin: true, start: 'top top', end: function () { return '+=' + dist(); },
          scrub: 0.5, invalidateOnRefresh: true, anticipatePin: 1,
          onUpdate: function (s) { setCount(Math.round(s.progress * (cards.length - 1))); }
        }
      });
      return function () { sec.classList.remove('pin'); gsap.set(track, { clearProps: 'transform' }); tw.kill(); };
    });
    window.addEventListener('load', function () { ScrollTrigger.refresh(); });
  }
  motion();

  /* ---------- lead form: nothing is confirmed unless the CRM returns HTTP 200 ---------- */
  var form = $('#lead'), status = $('#form-status');
  var attr = {};
  try {
    var q = new URLSearchParams(location.search);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid', 'msclkid'].forEach(function (k) { if (q.get(k)) attr[k] = q.get(k); });
    attr.referrer = document.referrer || '';
    attr.landing = location.href;
  } catch (e) {}
  function say(msg, cls) { status.textContent = msg; status.className = 'form-status ' + (cls || ''); }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = true, first = null;
    $$('[required]', form).forEach(function (f) {
      var good = f.type === 'checkbox' ? f.checked : f.value.trim() !== '' && f.checkValidity();
      f.classList.toggle('bad', !good);
      if (!good) { ok = false; first = first || f; }
    });
    if (!ok) { say('Please complete the highlighted fields.', 'err'); first.focus(); return; }
    if (!C.crmEndpoint) {
      say('This form is not connected yet, so your details were not sent. Please contact us on WhatsApp.', 'err');
      return;
    }
    var data = { product_id: C.productId || '', page: location.href, attribution: attr };
    new FormData(form).forEach(function (v, k) { data[k] = v; });
    var btn = $('button[type=submit]', form); btn.disabled = true; say('Sending…');
    fetch(C.crmEndpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) {
        if (r.status !== 200) throw new Error('HTTP ' + r.status);
        form.reset(); say('Your request was received.', 'ok');
      })
      .catch(function () { say('Your request could not be sent. Please try again or contact us on WhatsApp.', 'err'); })
      .then(function () { btn.disabled = false; });
  });
})();
