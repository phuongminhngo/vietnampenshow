/* Hiệu ứng chuyển động cho toàn site (đi kèm fx.css). Tắt hết khi người xem bật "giảm chuyển động". */
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) return;
  var root = document.documentElement;
  var fine = matchMedia('(pointer: fine)').matches;

  /* 1. Thanh tiến trình đọc */
  var bar = document.createElement('div');
  bar.className = 'fx-progress'; bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  var ticking = false;
  function progress() {
    var h = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, scrollY / h) : 0) + ')';
    ticking = false;
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(progress); } }, { passive: true });
  progress();

  /* 2 + 3. Hiện dần khi cuộn tới, chữ Ballet được viết ra */
  if ('IntersectionObserver' in window) {
    root.classList.add('fx');
    var groups = ['.cells > *', '.editions > .edition', '.news > a', '.brands:not(.marquee) > .brand', '.topics > a', '.rows > li',
      '.duo > *', '.history > a', '.facts > div', '.partners > *', '.figs > figure'];
    var singles = ['.lede', '.sub', '.body-lg', '.pillars', '.photo', '.pair', '.when', '.countdown', '.map', '.faq details', '.addr', '.day h3', '.day .q', '.btns'];
    /* Chữ Ballet: tách thành từng từ, rồi một ngòi bút máy viết lần lượt từng từ, từng dòng */
    function splitWords(node) {
      Array.from(node.childNodes).forEach(function (c) {
        if (c.nodeType === 3) {
          var frag = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            var w = document.createElement('span'); w.className = 'fx-w'; w.textContent = part; frag.appendChild(w);
          });
          node.replaceChild(frag, c);
        } else if (c.nodeType === 1 && c.tagName !== 'BR') splitWords(c);
      });
    }
    function write(el) {
      if (el.classList.contains('fx-in')) return;
      el.classList.add('fx-in');
      (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function () {
        var words = Array.from(el.querySelectorAll('.fx-w'));
        if (!words.length) return;
        var fs = parseFloat(getComputedStyle(el).fontSize) || 60;
        var speed = fs * 6.5, lift = 150, t = 0, frames = [], box = el.getBoundingClientRect();
        var nib = document.createElement('span'); nib.className = 'fx-nib'; nib.setAttribute('aria-hidden', 'true');
        el.appendChild(nib);
        words.forEach(function (w, i) {
          var r = w.getBoundingClientRect(), x0 = r.left - box.left, x1 = r.right - box.left, y = r.top - box.top + r.height * 0.72;
          var dur = Math.max(260, (r.width / speed) * 1000);
          if (i) t += lift;
          w.animate([{ clipPath: 'inset(-40% 100% -40% -10%)' }, { clipPath: 'inset(-40% -14% -40% -10%)' }],
            { duration: dur, delay: t, easing: 'cubic-bezier(.35,.1,.65,.9)', fill: 'backwards' })
            .onfinish = function () { w.classList.add('fx-done'); };
          /* đường đi của ngòi: nhấp nhô lên xuống như đang tạo từng nét chữ */
          var steps = Math.max(3, Math.round(r.width / (fs * 0.28)));
          for (var k = 0; k <= steps; k++) {
            var f = k / steps, bob = (k % 2 ? -1 : 1) * r.height * (k === 0 || k === steps ? 0 : 0.16);
            frames.push({ at: t + dur * f, x: x0 + (x1 - x0) * f, y: y + bob, o: 1 });
          }
          t += dur;
        });
        var total = t + 350, last = frames[frames.length - 1];
        frames.unshift({ at: 0, x: frames[0].x - fs * 0.3, y: frames[0].y - fs * 0.35, o: 0 });
        frames.push({ at: total, x: last.x + fs * 0.4, y: last.y - fs * 0.5, o: 0 });
        nib.animate(frames.map(function (f) {
          return { offset: f.at / total, opacity: f.o, transform: 'translate(' + f.x.toFixed(1) + 'px,' + f.y.toFixed(1) + 'px)' };
        }), { duration: total, easing: 'linear', fill: 'both' }).onfinish = function () { nib.remove(); };
      });
    }
    var writeIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { write(e.target); writeIO.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.3 });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('fx-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    function watch(el, delay) {
      if (el.closest('.hero') || el.closest('[hidden]') || el.classList.contains('fx-reveal')) return;
      el.classList.add('fx-reveal');
      if (delay) el.style.setProperty('--fx-d', delay + 's');
      io.observe(el);
    }
    groups.forEach(function (sel) {
      var seen = new Map();
      document.querySelectorAll(sel).forEach(function (el) {
        var n = seen.get(el.parentNode) || 0; seen.set(el.parentNode, n + 1);
        watch(el, Math.min(n, 8) * 0.08);
      });
    });
    singles.forEach(function (sel) { document.querySelectorAll(sel).forEach(function (el) { watch(el, 0.1); }); });
    document.querySelectorAll('.script').forEach(function (el) {
      if (el.closest('[hidden]')) return;
      splitWords(el);
      el.classList.add('fx-write');
      if (el.closest('.hero') || el.closest('.tc-foot')) { setTimeout(function () { write(el); }, 900); return; }
      writeIO.observe(el);
    });
    /* Một lưới thẻ mở ra sau (mùa, chủ đề) thì cho hiện ngay */
    document.addEventListener('click', function () {
      setTimeout(function () { document.querySelectorAll('.fx-reveal:not(.fx-in)').forEach(function (el) { if (!el.closest('[hidden]') && el.getBoundingClientRect().top < innerHeight) el.classList.add('fx-in'); }); }, 50);
    });
  }

  /* 4. Tiêu đề hero: từng chữ cái hiện lên */
  var h1 = document.querySelector('.hero h1');
  if (h1 && !h1.children.length) {
    var text = h1.textContent; h1.setAttribute('aria-label', text); h1.textContent = '';
    Array.from(text).forEach(function (c, i) {
      var s = document.createElement('span');
      s.setAttribute('aria-hidden', 'true');
      if (c === ' ') { s.className = 'fx-sp'; } else { s.className = 'fx-ch'; s.textContent = c; s.style.setProperty('--i', i); }
      h1.appendChild(s);
    });
  }

  /* 10. Menu: đánh dấu mục đang xem */
  var links = Array.from(document.querySelectorAll('.nav a[href^="#"]'));
  if (links.length && 'IntersectionObserver' in window) {
    var secIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) { a.classList.toggle('fx-here', a.getAttribute('href') === '#' + e.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    links.forEach(function (a) { var s = document.getElementById(a.getAttribute('href').slice(1)); if (s) secIO.observe(s); });
  }

  if (!fine) return;

  /* 5. Giọt mực loang khi bấm */
  document.addEventListener('pointerdown', function (e) {
    if (e.button !== 0 || e.target.closest('input, textarea, select, iframe')) return;
    var d = document.createElement('span');
    d.className = 'fx-ink' + (e.target.closest('a, button, [role="button"], summary') ? ' red' : '');
    d.style.left = e.clientX + 'px'; d.style.top = e.clientY + 'px';
    document.body.appendChild(d);
    setTimeout(function () { d.remove(); }, 950);
  });

  /* 6. Vệt mực mờ theo ngòi bút máy (đầu ngòi của con trỏ nằm ở góc trên trái) */
  var cv = document.createElement('canvas'); cv.className = 'fx-trail'; cv.setAttribute('aria-hidden', 'true');
  document.body.appendChild(cv);
  var ctx = cv.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1), pts = [], running = false;
  function size() { cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
  size(); addEventListener('resize', size);
  addEventListener('pointermove', function (e) {
    if (e.pointerType !== 'mouse') return;
    pts.push({ x: e.clientX + 3, y: e.clientY + 3, t: performance.now() });
    if (!running) { running = true; requestAnimationFrame(draw); }
  }, { passive: true });
  addEventListener('scroll', function () { pts = []; }, { passive: true });
  function draw(now) {
    var life = 520;
    while (pts.length && now - pts[0].t > life) pts.shift();
    ctx.clearRect(0, 0, innerWidth, innerHeight);
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (var i = 1; i < pts.length; i++) {
      var a = pts[i - 1], b = pts[i], k = 1 - (now - b.t) / life;
      var speed = Math.hypot(b.x - a.x, b.y - a.y);
      ctx.strokeStyle = 'rgba(35,24,21,' + (0.32 * k) + ')';
      ctx.lineWidth = Math.max(0.6, 2.4 - speed * 0.05) * k + 0.4;   // nét chậm thì đậm, nét nhanh thì thanh, như mực từ ngòi
      ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
    }
    if (pts.length) requestAnimationFrame(draw); else { running = false; ctx.clearRect(0, 0, innerWidth, innerHeight); }
  }
})();
