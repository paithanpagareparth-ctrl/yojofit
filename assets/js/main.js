/* YojoFit — interactions */
(function () {
  var doc = document.documentElement;
  doc.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header shadow, progress bar, back-to-top
  var hdr = document.querySelector('.hdr');
  var bar = document.querySelector('.progress');
  var top = document.querySelector('.to-top');
  var ticking = false;
  function onScroll() {
    var y = window.scrollY;
    if (hdr) hdr.classList.toggle('scrolled', y > 20);
    if (top) top.classList.toggle('show', y > 700);
    if (bar) {
      var h = document.body.scrollHeight - window.innerHeight;
      bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(y / h, 1) : 0) + ')';
    }
    ticking = false;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { requestAnimationFrame(onScroll); ticking = true; }
  }, { passive: true });
  onScroll();
  if (top) top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  if (btn) {
    btn.addEventListener('click', function () {
      var open = document.body.classList.toggle('menu-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () {
        document.body.classList.remove('menu-open');
        btn.setAttribute('aria-expanded', 'false');
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { document.body.classList.remove('menu-open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Scroll reveal with stagger inside groups
  document.querySelectorAll('[data-stagger]').forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) {
      if (!c.hasAttribute('data-reveal')) c.setAttribute('data-reveal', '');
      c.style.setProperty('--d', (i * 0.09).toFixed(2) + 's');
    });
  });
  // Clipped images can't be seen by IntersectionObserver, so watch their parent instead
  document.querySelectorAll('.img-reveal').forEach(function (f) {
    if (!f.closest('[data-reveal]') && f.parentElement) f.parentElement.setAttribute('data-reveal-host', '');
  });
  var targets = document.querySelectorAll('[data-reveal], [data-reveal-host]');
  if ('IntersectionObserver' in window && !reduce) {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); en.target.querySelectorAll('.img-reveal').forEach(function (i) { i.classList.add('in'); }); revealObs.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    targets.forEach(function (t) { revealObs.observe(t); });
  } else {
    targets.forEach(function (t) { t.classList.add('in'); });
    document.querySelectorAll('.img-reveal').forEach(function (i) { i.classList.add('in'); });
  }

  // Gentle parallax on elements marked data-parallax
  var par = document.querySelectorAll('[data-parallax]');
  if (par.length && !reduce) {
    var pTick = false;
    function para() {
      par.forEach(function (el) {
        var r = el.getBoundingClientRect();
        var s = parseFloat(el.getAttribute('data-parallax')) || 0.08;
        var off = (r.top + r.height / 2 - window.innerHeight / 2) * -s;
        el.style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
      });
      pTick = false;
    }
    window.addEventListener('scroll', function () { if (!pTick) { requestAnimationFrame(para); pTick = true; } }, { passive: true });
    para();
  }

  // Only one FAQ open at a time within a group
  document.querySelectorAll('.faq').forEach(function (f) {
    f.addEventListener('toggle', function (e) {
      if (e.target.open) f.querySelectorAll('details').forEach(function (d) { if (d !== e.target) d.open = false; });
    }, true);
  });

  // Soft page transition for internal links
  if (!reduce) {
    document.querySelectorAll('a[href$=".html"], a[href$=".html#"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank') return;
        var href = a.getAttribute('href');
        if (!href || href.indexOf('http') === 0) return;
        e.preventDefault();
        document.body.classList.add('leaving');
        setTimeout(function () { window.location.href = href; }, 260);
      });
    });
    window.addEventListener('pageshow', function () { document.body.classList.remove('leaving'); });
  }

  // Enquiry form: prepares a WhatsApp / email message (no server needed)
  var form = document.getElementById('enquiry');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (n) { var el = form.elements[n]; return el ? el.value.trim() : ''; };
      if (!v('name') || !v('phone')) {
        var first = !v('name') ? form.elements.name : form.elements.phone;
        first.focus();
        return;
      }
      var msg = 'Hello Shilpi ma\'am, I would like to book a consultation with YojoFit.\n\n' +
        'Name: ' + v('name') + '\nPhone: ' + v('phone') +
        (v('email') ? '\nEmail: ' + v('email') : '') +
        '\nSupport with: ' + v('topic') +
        (v('mode') ? '\nPreferred mode: ' + v('mode') : '') +
        (v('message') ? '\n\nMessage: ' + v('message') : '');
      var wa = 'https://wa.me/' + form.getAttribute('data-wa') + '?text=' + encodeURIComponent(msg);
      var mail = 'mailto:' + form.getAttribute('data-mail') + '?subject=' + encodeURIComponent('YojoFit consultation enquiry — ' + v('name')) + '&body=' + encodeURIComponent(msg);
      var box = document.getElementById('sent');
      box.querySelector('.wa').href = wa;
      box.querySelector('.ml').href = mail;
      box.classList.add('show');
      box.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'nearest' });
      var w = null;
      try { w = window.open(wa, '_blank'); } catch (err) {}
      if (!w) { try { window.top.location.href = wa; } catch (err2) { window.location.href = wa; } }
    });
  }

  // Video case studies: custom play button, one video at a time
  var vids = document.querySelectorAll('.vbox video');
  vids.forEach(function (v) {
    var box = v.parentElement, b = box.querySelector('.vplay');
    if (b) b.addEventListener('click', function () { v.play(); });
    v.addEventListener('play', function () {
      box.classList.add('playing');
      vids.forEach(function (o) { if (o !== v) o.pause(); });
    });
    v.addEventListener('pause', function () { box.classList.remove('playing'); });
    v.addEventListener('ended', function () { box.classList.remove('playing'); });
  });

  // Year in footer
  var yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();
})();
