/* Little Petra Bedouin Camp — interactions and scroll motion */
(() => {
  const root = document.documentElement;
  const rtl = root.dir === 'rtl';
  const isAr = root.lang === 'ar';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasGsap = !!(window.gsap && window.ScrollTrigger);
  const motion = !reduce && hasGsap;
  if (motion) root.classList.add('motion');

  /* ---------- Preloader (first visit of the session only) ---------- */
  const pre = document.querySelector('.preloader');
  let preDelay = 0;
  if (pre) {
    let seen = false;
    try { seen = sessionStorage.getItem('lp-seen') === '1'; sessionStorage.setItem('lp-seen', '1'); } catch (e) {}
    if (seen || reduce) { pre.remove(); }
    else {
      preDelay = 1.9;
      const dots = pre.querySelectorAll('.dots circle');
      dots.forEach((d, i) => { d.style.animationDelay = (0.5 + Math.random() * 1.1).toFixed(2) + 's'; });
      setTimeout(() => { pre.classList.add('is-done'); setTimeout(() => pre.remove(), 1000); }, 2100);
    }
  }

  /* ---------- Nav ---------- */
  const nav = document.querySelector('.nav');
  const progress = document.querySelector('.progress');
  let lastY = 0;
  const onScroll = (y) => {
    if (nav) {
      nav.classList.toggle('is-solid', y > 60);
      nav.classList.toggle('is-hidden', y > 500 && y > lastY && !root.classList.contains('menu-open'));
    }
    if (progress) {
      const max = document.documentElement.scrollHeight - innerHeight;
      progress.style.transform = `scaleX(${max > 0 ? Math.min(1, y / max) : 0})`;
    }
    lastY = y;
  };
  addEventListener('scroll', () => onScroll(scrollY), { passive: true });
  onScroll(scrollY);

  const burger = document.querySelector('.burger');
  if (burger) burger.addEventListener('click', () => {
    const open = root.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
    if (window.__lenis) open ? window.__lenis.stop() : window.__lenis.start();
  });
  addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && root.classList.contains('menu-open')) burger.click();
  });

  /* ---------- Page transitions ---------- */
  if (!reduce) {
    document.addEventListener('click', (e) => {
      const a = e.target.closest('a');
      if (!a || a.target || e.metaKey || e.ctrlKey || e.shiftKey || a.hasAttribute('download')) return;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin || url.pathname === location.pathname || !/\.html$|\/$/.test(url.pathname)) return;
      e.preventDefault();
      root.classList.add('is-leaving');
      setTimeout(() => { location.href = a.href; }, 420);
    });
    addEventListener('pageshow', () => root.classList.remove('is-leaving'));
  }

  /* ---------- Starfield ---------- */
  function starfield(canvas) {
    const ctx = canvas.getContext('2d');
    let w, h, stars = [], raf, visible = true;
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const resize = () => {
      w = canvas.clientWidth; h = canvas.clientHeight;
      canvas.width = w * dpr; canvas.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.round((w * h) / (innerWidth < 700 ? 9000 : 6000));
      stars = Array.from({ length: n }, () => ({
        x: Math.random() * w, y: Math.random() * h * 0.6, r: Math.random() * 1.1 + 0.2,
        p: Math.random() * Math.PI * 2, s: 0.4 + Math.random() * 1.4, g: Math.random() < 0.12
      }));
    };
    const draw = (t) => {
      ctx.clearRect(0, 0, w, h);
      for (const s of stars) {
        const a = 0.35 + 0.65 * Math.abs(Math.sin(s.p + t * 0.001 * s.s));
        ctx.globalAlpha = a * (1 - s.y / (h * 0.75));
        ctx.fillStyle = s.g ? '#E3C17F' : '#F6F0E4';
        ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.283); ctx.fill();
      }
      if (visible && !reduce) raf = requestAnimationFrame(draw);
    };
    resize(); addEventListener('resize', resize);
    new IntersectionObserver(([en]) => {
      visible = en.isIntersecting;
      cancelAnimationFrame(raf);
      if (visible) raf = requestAnimationFrame(draw);
    }).observe(canvas);
    draw(0);
  }
  document.querySelectorAll('canvas.stars').forEach(starfield);

  /* ---------- Counters ---------- */
  const counters = document.querySelectorAll('[data-count]');
  const runCount = (el) => {
    const end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    const suffix = el.dataset.suffix || '';
    if (reduce) { el.textContent = end.toFixed(dec) + suffix; return; }
    const t0 = performance.now(), dur = 1800;
    const step = (t) => {
      const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
      el.textContent = (end * e).toFixed(dec) + suffix;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if (counters.length) {
    const io = new IntersectionObserver((ens) => ens.forEach((en) => {
      if (en.isIntersecting) { runCount(en.target); io.unobserve(en.target); }
    }), { threshold: 0.5 });
    counters.forEach((c) => io.observe(c));
  }

  /* ---------- Gallery: filters + lightbox ---------- */
  const masonry = document.querySelector('.masonry');
  if (masonry) {
    const items = [...masonry.querySelectorAll('a')];
    document.querySelectorAll('.filters button').forEach((b) => b.addEventListener('click', () => {
      document.querySelectorAll('.filters button').forEach((x) => x.setAttribute('aria-pressed', x === b));
      const f = b.dataset.filter;
      items.forEach((it) => it.classList.toggle('is-hidden', f !== 'all' && !it.dataset.cat.split(' ').includes(f)));
      if (hasGsap) ScrollTrigger.refresh();
    }));
    const lb = document.querySelector('.lightbox'), lbImg = lb.querySelector('img'), lbCap = lb.querySelector('p');
    let idx = 0;
    const visibleItems = () => items.filter((i) => !i.classList.contains('is-hidden'));
    const show = (i) => {
      const v = visibleItems(); idx = (i + v.length) % v.length;
      lbImg.src = v[idx].href; lbImg.alt = v[idx].querySelector('img').alt; lbCap.textContent = v[idx].dataset.caption || '';
    };
    items.forEach((it) => it.addEventListener('click', (e) => {
      e.preventDefault(); show(visibleItems().indexOf(it)); lb.classList.add('is-open');
      window.__lenis && window.__lenis.stop(); lb.querySelector('.lb-close').focus();
    }));
    const close = () => { lb.classList.remove('is-open'); window.__lenis && window.__lenis.start(); };
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', () => show(idx + (rtl ? 1 : -1)));
    lb.querySelector('.lb-next').addEventListener('click', () => show(idx + (rtl ? -1 : 1)));
    lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
    addEventListener('keydown', (e) => {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowRight') show(idx + 1);
      if (e.key === 'ArrowLeft') show(idx - 1);
    });
  }

  /* ---------- Booking form ---------- */
  const form = document.querySelector('#booking-form');
  if (form) {
    const $ = (n) => form.querySelector(`[name="${n}"]`);
    const arrive = $('Arrival date'), depart = $('Departure date');
    const today = new Date(); today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
    const iso = (d) => d.toISOString().slice(0, 10);
    arrive.min = iso(today);
    const sync = () => {
      if (arrive.value) {
        const next = new Date(arrive.value); next.setDate(next.getDate() + 1);
        depart.min = iso(next);
        if (depart.value && depart.value <= arrive.value) depart.value = iso(next);
      }
      summary();
    };
    form.querySelectorAll('.stepper').forEach((s) => {
      const input = s.querySelector('input');
      s.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => {
        const v = (parseInt(input.value, 10) || 0) + parseInt(b.dataset.step, 10);
        input.value = Math.max(parseInt(input.min, 10) || 0, Math.min(parseInt(input.max, 10) || 20, v));
        summary();
      }));
    });
    const params = new URLSearchParams(location.search);
    if (params.get('tent')) { const t = $('Tent type'); [...t.options].forEach((o) => { if (o.dataset.key === params.get('tent')) t.value = o.value; }); }

    const sum = document.querySelector('.book-summary');
    function summary() {
      if (!sum) return;
      const nights = arrive.value && depart.value ? Math.round((new Date(depart.value) - new Date(arrive.value)) / 864e5) : 0;
      const t = $('Tent type'); const opt = t.options[t.selectedIndex];
      sum.querySelector('[data-s="tent"]').textContent = t.value ? opt.textContent : '—';
      sum.querySelector('[data-s="nights"]').textContent = nights > 0 ? nights : '—';
      sum.querySelector('[data-s="guests"]').textContent = `${$('Adults').value || 0} + ${$('Children').value || 0}`;
      const price = opt && opt.dataset.price ? parseFloat(opt.dataset.price) : 0;
      sum.querySelector('[data-s="from"]').textContent = price && nights > 0 ? `$${(price * nights).toLocaleString('en-US')}` : '—';
    }
    form.addEventListener('input', sync); form.addEventListener('change', sync); sync();

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (depart.value && arrive.value && depart.value <= arrive.value) {
        depart.setCustomValidity(isAr ? 'يجب أن يكون تاريخ المغادرة بعد تاريخ الوصول' : 'Departure must be after arrival');
      } else depart.setCustomValidity('');
      if (!form.reportValidity()) return;
      const btn = form.querySelector('[type="submit"]'); btn.disabled = true;
      const label = btn.querySelector('span'); const old = label.textContent;
      label.textContent = isAr ? 'جارٍ الإرسال…' : 'Sending…';
      const data = Object.fromEntries(new FormData(form).entries());
      ['Bedouin dinner', 'Airport transfer', 'Tours'].forEach((k) => { data[k] = form.querySelector(`[name="${k}"]`).checked ? 'Yes' : 'No'; });
      try {
        const res = await fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
          method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data)
        });
        const json = await res.json().catch(() => ({}));
        if (!res.ok || json.success === 'false' || json.success === false) throw new Error(json.message || 'Error');
        form.closest('.book-card').classList.add('is-sent');
        window.scrollTo({ top: form.closest('.book-card').offsetTop - 120, behavior: 'smooth' });
      } catch (err) {
        btn.disabled = false; label.textContent = old;
        const box = form.querySelector('.form-error');
        box.hidden = false;
      }
    });
  }

  /* ---------- GSAP motion ---------- */
  if (!motion) return;
  gsap.registerPlugin(ScrollTrigger);
  // Mobile browsers resize the viewport when the address bar hides; don't recalculate pins for that.
  ScrollTrigger.config({ ignoreMobileResize: true });
  if (window.SplitText) gsap.registerPlugin(SplitText);

  // Smooth scrolling
  if (window.Lenis) {
    const lenis = new Lenis({ duration: 1.15, easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)), smoothWheel: true });
    window.__lenis = lenis;
    lenis.on('scroll', (e) => { ScrollTrigger.update(); onScroll(e.scroll); });
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href^="#"]').forEach((a) => a.addEventListener('click', (e) => {
      const t = document.querySelector(a.getAttribute('href')); if (t) { e.preventDefault(); lenis.scrollTo(t, { offset: -80 }); }
    }));
  }

  const start = preDelay;

  // Hero
  const hero = document.querySelector('.hero');
  if (hero) {
    const media = hero.querySelector('.hero__media');
    gsap.fromTo(media, { scale: 1.22 }, { scale: 1.04, duration: 2.6, delay: start * 0.6, ease: 'power3.out' });
    gsap.to(media, { yPercent: 18, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
    gsap.to(hero.querySelector('.hero__content'), { yPercent: -25, opacity: 0, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
    const title = hero.querySelector('[data-hero-title]');
    if (title && !window.SplitText) gsap.set(title, { visibility: 'visible' });
    if (title && window.SplitText) {
      const split = new SplitText(title, { type: isAr ? 'words,lines' : 'chars,words,lines', linesClass: 'line-mask', charsClass: 'char' });
      gsap.set(title, { visibility: 'visible' });
      gsap.from(isAr ? split.words : split.chars, { yPercent: 115, rotate: isAr ? 0 : 6, opacity: 0, duration: 1.3, stagger: isAr ? 0.09 : 0.035, delay: start + 0.15, ease: 'expo.out' });
    }
    gsap.to(hero.querySelectorAll('[data-hero-fade]'), { opacity: 1, y: 0, duration: 1.2, stagger: 0.15, delay: start + 0.7, ease: 'power3.out', startAt: { y: 24 } });
  }

  // Split headings: lines rise from a mask
  document.querySelectorAll('[data-split]').forEach((el) => {
    if (!window.SplitText) { gsap.set(el, { visibility: 'visible' }); return; }
    const split = new SplitText(el, { type: 'lines', linesClass: 'line-mask' });
    const inner = split.lines.map((l) => { const s = document.createElement('span'); s.style.display = 'block'; while (l.firstChild) s.appendChild(l.firstChild); l.appendChild(s); return s; });
    gsap.set(el, { visibility: 'visible' });
    gsap.from(inner, { yPercent: 110, duration: 1.2, stagger: 0.12, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 85%' } });
  });

  // Word-by-word scrubbed manifesto
  document.querySelectorAll('[data-scrub]').forEach((el) => {
    if (!window.SplitText) return;
    const split = new SplitText(el, { type: 'words', wordsClass: 'w' });
    gsap.fromTo(split.words, { opacity: 0.14 }, { opacity: 1, stagger: 0.1, ease: 'none', scrollTrigger: { trigger: el, start: 'top 80%', end: 'bottom 45%', scrub: true } });
  });

  // Simple reveals
  ScrollTrigger.batch('.reveal', {
    start: 'top 88%',
    onEnter: (els) => gsap.to(els, { opacity: 1, y: 0, duration: 1.1, stagger: 0.12, ease: 'power3.out', overwrite: true })
  });

  // Image wipes with inner zoom
  document.querySelectorAll('.img-reveal').forEach((el) => {
    const img = el.querySelector('img');
    const tl = gsap.timeline({ scrollTrigger: { trigger: el, start: 'top 85%' } });
    tl.to(el, { clipPath: 'inset(0% 0 0 0)', duration: 1.4, ease: 'expo.inOut' });
    if (img) tl.from(img, { scale: 1.35, duration: 1.8, ease: 'expo.out' }, 0.1);
  });

  // Parallax
  document.querySelectorAll('[data-parallax]').forEach((el) => {
    const amt = parseFloat(el.dataset.parallax) || 12;
    gsap.fromTo(el, { yPercent: -amt }, { yPercent: amt, ease: 'none', scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  // Day to night pinned scene
  const dn = document.querySelector('.daynight');
  if (dn) {
    const clock = dn.querySelector('.daynight__clock i');
    const tl = gsap.timeline({ scrollTrigger: { trigger: dn, start: 'top top', end: '+=180%', pin: true, scrub: 1, onUpdate: (s) => clock && clock.style.setProperty('--p', s.progress) } });
    tl.fromTo(dn.querySelector('.daynight__img--day img'), { scale: 1.15 }, { scale: 1, duration: 1, ease: 'none' }, 0)
      .to(dn.querySelector('.daynight__a'), { opacity: 0, y: -40, duration: 0.3 }, 0.3)
      .to(dn.querySelector('.daynight__img--night'), { opacity: 1, duration: 0.45, ease: 'none' }, 0.35)
      .fromTo(dn.querySelector('.daynight__img--night img'), { scale: 1.12 }, { scale: 1, duration: 0.65, ease: 'none' }, 0.35)
      .to(dn.querySelector('.stars'), { opacity: 1, duration: 0.3 }, 0.6)
      .fromTo(dn.querySelector('.daynight__b'), { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.3 }, 0.62);
  }

  // Horizontal scroll, pinned on every screen size
  const hs = document.querySelector('.hscroll');
  if (hs) {
    {
      {
        const track = hs.querySelector('.hscroll__track');
        // Size the photos from the space left under the heading so each one is fully visible while pinned.
        const fit = () => {
          const head = hs.querySelector('.hscroll__head');
          const texts = [...hs.querySelectorAll('.panel__text')].map((t) => t.offsetHeight);
          const cs = getComputedStyle(track);
          const pad = parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom);
          const stagger = innerWidth < 900 ? 0 : innerHeight * (innerHeight <= 780 ? 0.03 : 0.05);
          const room = innerHeight - head.offsetHeight - pad - Math.max(0, ...texts) - stagger - 8;
          hs.style.setProperty('--frame-h', Math.max(180, Math.min(650, room)) + 'px');
        };
        fit();
        ScrollTrigger.addEventListener('refreshInit', fit);
        const dist = () => track.scrollWidth - innerWidth;
        gsap.to(track, {
          x: () => (rtl ? dist() : -dist()), ease: 'none',
          scrollTrigger: { trigger: hs, start: 'top top', end: () => '+=' + dist(), pin: true, scrub: innerWidth < 900 ? 0.6 : 1, invalidateOnRefresh: true, anticipatePin: 1 }
        });
      }
    }
  }

  // CTA background drift
  document.querySelectorAll('.cta .bg').forEach((bg) => {
    gsap.fromTo(bg, { yPercent: -8 }, { yPercent: 8, ease: 'none', scrollTrigger: { trigger: bg.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  // Rate rows slide in
  gsap.utils.toArray('.rate').forEach((r, i) => {
    gsap.from(r, { opacity: 0, x: rtl ? -40 : 40, duration: 1, ease: 'power3.out', scrollTrigger: { trigger: r, start: 'top 90%' } });
  });

  addEventListener('load', () => ScrollTrigger.refresh());
})();
