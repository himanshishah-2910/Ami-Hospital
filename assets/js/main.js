(() => {
const $ = s => document.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches, bundle = document.body.hasAttribute('data-bundle');

// language
function lang(l, save) {
  root.lang = l; $('#l-en').setAttribute('aria-pressed', l === 'en'); $('#l-gu').setAttribute('aria-pressed', l === 'gu');
  const f = $('#find'); if (f) f.placeholder = f.dataset[l];
  if (save) try { localStorage.setItem('ami-lang', l); } catch (e) {}
}
$('#l-en').onclick = () => lang('en', 1); $('#l-gu').onclick = () => lang('gu', 1); lang(root.lang === 'gu' ? 'gu' : 'en');

// menu
const menu = $('#menu'), burger = $('#burger');
const bar = $('header');
const shut = () => { bar.classList.remove('open'); burger.setAttribute('aria-expanded', false); };
burger.onclick = () => burger.setAttribute('aria-expanded', bar.classList.toggle('open'));
menu.addEventListener('click', e => e.target.closest('a') && shut());
addEventListener('keydown', e => e.key === 'Escape' && shut());

// the glass bar turns white once the navy top has scrolled away
const solid = () => bar.classList.toggle('solid', scrollY > 60);
addEventListener('scroll', solid, { passive: true }); solid();

// names that open their details: services by doctor, and questions
const touch = matchMedia('(hover:none)').matches;
const panel = document.createElement('div'); panel.className = 'ans'; panel.setAttribute('aria-live', 'polite');
let open = null;
function close() { if (!open) return; open.firstChild.setAttribute('aria-expanded', false); open = null; panel.remove(); }
function details(nm) {
  const was = open === nm, text = nm.lastChild.innerHTML, show = nm.closest('.pick') && nm.closest('.pick').querySelector('.show');
  if (show && innerWidth > 900) { // beside the photo there is a fixed place for details
    nm.closest('.pick').querySelectorAll('.nm>button').forEach(b => b.setAttribute('aria-expanded', b === nm.firstChild));
    if (show.dataset.k !== nm.firstChild.textContent) { show.dataset.k = nm.firstChild.textContent; show.innerHTML = text; show.classList.remove('go'); void show.offsetWidth; show.classList.add('go'); }
    return;
  }
  close(); if (was) return;
  const row = [...nm.parentNode.querySelectorAll('.nm:not([hidden])')].filter(x => Math.abs(x.offsetTop - nm.offsetTop) < 8).pop(); // opens under its own row
  panel.innerHTML = text; row.after(panel); panel.classList.remove('go'); void panel.offsetWidth; panel.classList.add('go');
  open = nm; nm.firstChild.setAttribute('aria-expanded', true); panel.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
}
$$('.nm').forEach(nm => {
  const b = nm.firstChild; let wait;
  b.onclick = () => details(nm);
  if (nm.closest('.pick') && !touch) { b.onmouseenter = () => { if (innerWidth > 900) wait = setTimeout(() => details(nm), 90); }; b.onmouseleave = () => clearTimeout(wait); }
});
let w = innerWidth; addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; close(); } }); // phones resize when the address bar hides

// question filter and search
const words = $('#find'), none = $('#none');
const center = b => { const r = b.parentNode; r.scrollTo({ left: b.offsetLeft - r.offsetLeft - (r.clientWidth - b.offsetWidth) / 2, behavior: calm ? 'auto' : 'smooth' }); };
function filter(v) {
  const q = words.value.trim().toLowerCase(); let n = 0; close();
  $$('.chips button').forEach(b => { const on = b.dataset.v === v; b.setAttribute('aria-pressed', on); if (on) center(b); });
  $$('[data-faq]').forEach(r => { r.hidden = !((v === 'all' || r.dataset.faq === v) && (!q || r.textContent.toLowerCase().includes(q))); n += !r.hidden; });
  none.hidden = n > 0;
}
$$('.chips button').forEach(b => b.onclick = () => filter(b.dataset.v));
if (words) words.oninput = () => filter('all');

// the one-file preview shows one page at a time; links such as services.html#ortho scroll to their section
function go(first) {
  if (!bundle) return;
  let [page, sub = ''] = decodeURIComponent(location.hash.slice(1)).split('-'); if (!document.getElementById('pg-' + page)) page = 'index';
  $$('.page').forEach(p => p.hidden = p.id !== 'pg-' + page);
  $$('#menu a').forEach(a => a.hash === '#' + page ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const el = sub && document.getElementById(sub);
  if (el) el.scrollIntoView({ behavior: 'instant' }); else if (!first) scrollTo({ top: 0, behavior: 'instant' });
}
addEventListener('hashchange', () => go()); go(true);

// "OPD open now", in hospital time
function status() {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kolkata', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, x.value]));
  const m = +p.hour * 60 + +p.minute;
  $$('.now').forEach(n => n.hidden = p.weekday === 'Sun' || !JSON.parse(n.dataset.opd).some(([a, b]) => m >= a && m < b));
}
status(); setInterval(status, 60000);

// review strips
const real = (window.AMI_REVIEWS || []).filter(r => r && r.text);
$$('.lanes').forEach(box => {
  const L = $$('.lane>div', box);
  if (real.length >= 6) L.forEach((d, i) => d.replaceChildren(...real.filter((_, k) => k % 2 === i).map(r => {
    const c = document.createElement('div'), s = Math.max(1, Math.min(5, r.stars | 0)); c.className = 'rv';
    const add = (t, x, k) => { const e = document.createElement(t); e.textContent = x; if (k) e.className = k; c.append(e); };
    add('span', '★'.repeat(s) + '☆'.repeat(5 - s), 'stars'); add('p', r.text); add('small', [r.name, r.dept, 'Google'].filter(Boolean).join(', ')); return c;
  })));
  L.forEach(d => {
    const own = [...d.children], copies = 2 * Math.ceil(1800 / (own.length * 300));
    d.style.setProperty('--sec', own.length * copies / 2 * 7 + 's');
    if (!calm) for (let i = 1; i < copies; i++) own.forEach(c => { const k = c.cloneNode(true); k.setAttribute('aria-hidden', true); k.tabIndex = -1; d.append(k); });
  });
});

// moving lines: run by themselves, stop under a finger or the mouse, can be pulled, then run on
if (!calm) $$('.run,.lane').forEach(box => {
  const row = box.firstElementChild, dir = box.classList.contains('back') ? -1 : 1;
  let half = 0, x = 0, v = 0, held = false, over = false, from = null, moved = false, rest = 0, last = 0, raf = 0;
  box.classList.add('pull');
  new ResizeObserver(() => { half = row.offsetWidth / 2; }).observe(row);
  const step = now => {
    const dt = Math.min(50, now - (last || now)); last = now;
    if (!held) {
      if (Math.abs(v) > .02) { x += v * dt; v *= Math.pow(.996, dt); } // glides on after a pull
      else if (!over && now > rest && !box.matches(':focus-within')) x += dir * .034 * dt;
    }
    if (half) { x = (x % half + half) % half; row.style.transform = `translate3d(${-x}px,0,0)`; }
    raf = requestAnimationFrame(step);
  };
  new IntersectionObserver(([e]) => { cancelAnimationFrame(raf); last = 0; if (e.isIntersecting) raf = requestAnimationFrame(step); }).observe(box);
  box.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') over = true; });
  box.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') over = false; });
  box.addEventListener('pointerdown', e => { if (e.button) return; held = true; moved = false; v = 0; from = { p: e.clientX, x, at: e.clientX, t: e.timeStamp }; });
  addEventListener('pointermove', e => {
    if (!held) return; const d = e.clientX - from.p;
    if (!moved && Math.abs(d) > 6) { moved = true; try { box.setPointerCapture(e.pointerId); } catch (_) {} }
    if (moved) { x = from.x - d; const dt = e.timeStamp - from.t; if (dt > 0) v = Math.max(-2, Math.min(2, (from.at - e.clientX) / dt)); from.at = e.clientX; from.t = e.timeStamp; }
  });
  const free = e => { if (!held) return; held = false; rest = performance.now() + 900; if (!moved || e.type === 'pointercancel' || e.timeStamp - from.t > 80) v = 0; };
  addEventListener('pointerup', free); addEventListener('pointercancel', free);
  box.addEventListener('click', e => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
  box.addEventListener('dragstart', e => e.preventDefault());
});

// photo viewer
const v = $('#view'), ph = $$('.ph'); let at = 0;
if (v && ph.length) {
  const show = i => { at = (i + ph.length) % ph.length; const m = ph[at].querySelector('img'), t = v.querySelector('img'); t.src = m.src; t.alt = m.alt; v.querySelector('p').textContent = ph[at].querySelector('[lang=' + root.lang + ']').textContent; };
  ph.forEach((b, i) => b.onclick = () => { show(i); v.showModal(); });
  v.onclick = e => { const b = e.target.closest('button'); if (e.target === v || (b && b.dataset.d === '0')) v.close(); else if (b) show(at + +b.dataset.d); };
  v.onkeydown = e => { if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); };
}

// welcome message, once per visitor
const hi = $('#hi');
if (hi && hi.showModal) {
  let met = false; try { met = localStorage.getItem('ami-hi'); } catch (e) {}
  const bye = () => { hi.close(); try { localStorage.setItem('ami-hi', 1); } catch (e) {} };
  hi.onclick = e => { if (e.target === hi || e.target.closest('a,button')) bye(); }; hi.oncancel = bye;
  if (!met && document.body.dataset.page === 'index') setTimeout(() => { if (!document.querySelector('dialog[open]')) hi.showModal(); }, 3500);
}

if (calm || !('IntersectionObserver' in window)) return;
// quiet slide when a block enters, going down or coming back up
const slide = new IntersectionObserver(es => es.forEach(x => { const c = x.target.classList; if (x.isIntersecting) c.add('on'); else { c.remove('on'); x.target.style.setProperty('--s', x.boundingClientRect.top < 0 ? -1 : 1); } }));
const wide = innerWidth > 700;
const set = (q, f) => $$(q).forEach((el, i) => { const p = f(i); for (const k in p) el.style.setProperty('--' + k, p[k]); const r = el.getBoundingClientRect(); if (r.height && r.top < innerHeight) el.classList.add('on'); el.classList.add('mv'); slide.observe(el); });
set('.hd', () => ({}));
set('.cards>li,.depts a,.reach>a', i => ({ y: '26px', d: wide ? i % 4 * .06 + 's' : '0s' }));
set('.prof aside', () => ({ x: '-28px' })); set('.role-in', () => ({ x: '28px' }));
set('.ph', i => ({ x: i % 2 ? '24px' : '-24px' }));
set('.two>*', i => ({ x: i % 2 ? '28px' : '-28px' }));

// mouse, ported from aimcos.in: dot, trailing glass ring, soft light, click pulse, buttons that lean in
if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
  const el = $('.cursor'), to = { x: 0, y: 0 }, parts = [['.cursor-dot', .45], ['.cursor-ring', .16], ['.cursor-glow', .07]].map(([q, k]) => ({ n: $(q), k, x: 0, y: 0 }));
  let run = 0, shown = false, mag = null; el.classList.add('is-on');
  const step = () => { let far = 0; parts.forEach(p => { p.x += (to.x - p.x) * p.k; p.y += (to.y - p.y) * p.k; far += Math.abs(to.x - p.x) + Math.abs(to.y - p.y); p.n.style.translate = `${p.x}px ${p.y}px`; }); run = far > .3 ? requestAnimationFrame(step) : 0; };
  const free = () => { if (mag) { mag.style.transition = 'translate .7s cubic-bezier(.16,1,.3,1),background .3s'; mag.style.translate = '0 0'; } mag = null; };
  addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse') return; to.x = e.clientX; to.y = e.clientY;
    if (!shown) { shown = true; parts.forEach(p => { p.x = to.x; p.y = to.y; }); el.classList.add('is-visible'); }
    const t = e.target instanceof Element ? e.target : null, hit = t && t.closest('a,button,summary,input');
    const state = hit ? (hit.matches('input') ? 'field' : 'link') : ''; if (el.dataset.state !== state) el.dataset.state = state;
    const m = t && t.closest('.btn,.float'); if (m !== mag) free();
    if (m) { mag = m; const b = m.getBoundingClientRect(), o = (m.style.translate || '0 0').split(' ').map(parseFloat); m.style.transition = 'translate .25s ease-out,background .3s'; m.style.translate = `${(e.clientX - (b.left - o[0] + b.width / 2)) * .14}px ${(e.clientY - (b.top - (o[1] || 0) + b.height / 2)) * .2}px`; }
    if (!run) run = requestAnimationFrame(step);
  }, { passive: true });
  addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; const p = document.createElement('span'); p.className = 'cursor-pulse'; p.style.left = e.clientX + 'px'; p.style.top = e.clientY + 'px'; p.onanimationend = () => p.remove(); el.append(p); });
  root.addEventListener('mouseleave', () => { el.classList.remove('is-visible'); free(); }); root.addEventListener('mouseenter', () => shown && el.classList.add('is-visible'));
}
})();
