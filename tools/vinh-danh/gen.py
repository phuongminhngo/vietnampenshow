"""Build the 950 Nét chữ honour gallery into 2026.html and en/2026.html.
Usage: python3 tools/vinh-danh/gen.py REPO_DIR
Images: img/950/<code>.webp (thumb, ~600px) and img/950/<code>-lg.webp (large). Re-run after any change."""
import json, os, sys, html, re
from PIL import Image

repo = sys.argv[1]
works = json.load(open(os.path.join(os.path.dirname(__file__), 'works.json'), encoding='utf-8'))
e = html.escape

# Each wall is one drifting row; the large Thư pháp room is split into two rows running opposite ways.
ROOMS = [
    ('Thư pháp', 'han-nom', {'vi': 'Bảng A: Hán Nôm', 'en': 'Category A: Hán Nôm'},
     {'vi': 'Không giới hạn độ tuổi, dành cho thư pháp Hán Nôm.', 'en': 'Open to all ages, for Hán Nôm calligraphy.'}),
    ('Calligraphy', 'quoc-ngu', {'vi': 'Bảng B: Thư pháp Quốc ngữ', 'en': 'Category B: Quốc ngữ calligraphy'},
     {'vi': 'Không giới hạn độ tuổi, dành cho thư pháp chữ Quốc ngữ với các dụng cụ viết khác nhau.', 'en': 'Open to all ages, for calligraphy in the Vietnamese alphabet with any writing tool.'}),
    ('Chữ đẹp', 'net-chu-tre', {'vi': 'Bảng C: Nét chữ Trẻ', 'en': 'Category C: Young Hands'},
     {'vi': 'Dành cho người dưới 18 tuổi, tác phẩm Hán Nôm hoặc Quốc ngữ, ưu tiên tinh thần học tập và sáng tạo.', 'en': 'For writers under 18, in Hán Nôm or the Vietnamese alphabet, celebrating learning and creativity.'}),
]
T = {
    'vi': dict(id='vinh-danh', anchor='#chuong-trinh">', nav='Vinh danh', prefix='', h='Vinh danh',
               intro='95 tác phẩm tiêu biểu của cuộc thi “950 Nét chữ”, được Ban giám khảo chọn để vinh danh và trưng bày tại Vietnam Pen Show 2026.',
               hint='Kéo để xem, chạm vào một tác phẩm để phóng to.', tba='Tác giả đang cập nhật', works='tác phẩm',
               close='Đóng', prev='Tác phẩm trước', next='Tác phẩm sau', room='Phòng'),
    'en': dict(id='honour-roll', anchor='#programme">', nav='Honour roll', prefix='../', h='Honour roll',
               intro='95 outstanding works from the “950 Nét chữ” contest, chosen by the jury to be honoured and exhibited at Vietnam Pen Show 2026.',
               hint='Drag to browse, tap a work to see it larger.', tba='Author to be confirmed', works='works',
               close='Close', prev='Previous work', next='Next work', room='Room'),
}

CSS = """/* honour-css:start */
/* 950 Nét chữ honour gallery: each room is a gallery wall that drifts slowly; works hang in a white mat and thin frame with a museum label below */
.expo { background: var(--paper-2); border-top: 1px solid var(--ink); border-bottom: 1px solid var(--ink); overflow: hidden; }
.expo-head { padding-block: 96px 24px; }
.expo-hint { font-size: 13px; color: var(--muted); letter-spacing: 0.04em; }
.room { padding-block: 40px 8px; }
.room + .room { border-top: 1px solid var(--rule-soft); }
.room-head { display: flex; align-items: baseline; justify-content: space-between; gap: 8px 24px; flex-wrap: wrap; margin-bottom: 28px; }
.room-head .no { font-family: var(--f-display); font-style: italic; color: var(--muted); font-size: 18px; margin-right: 14px; }
.room-head h3 { font-family: var(--f-display); font-weight: 400; font-size: clamp(30px, 3.6vw, 42px); line-height: 1.1; }
.room-head p { font-size: 15px; font-weight: 300; color: var(--muted); }
.room-head .count { font-size: 13px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); white-space: nowrap; }
.wall { position: relative; overflow-x: auto; overflow-y: hidden; scrollbar-width: none; padding: 6px 0 34px; cursor: grab; touch-action: pan-x pan-y; }
.wall::-webkit-scrollbar { display: none; }
.wall.dragging { cursor: grabbing; }
.wall.dragging .piece { pointer-events: none; }
.wall-track { display: flex; align-items: flex-start; gap: 40px; width: max-content; padding-inline: var(--gutter-l) var(--gutter-r); }
.piece { flex: none; width: var(--w, 260px); display: flex; flex-direction: column; align-items: center; gap: 14px; font: inherit; color: inherit; background: none; border: 0; padding: 0; cursor: zoom-in; text-align: center; }
.piece .frame { box-sizing: border-box; width: 100%; height: calc(var(--w, 260px) * 1.25); overflow: hidden; display: flex; align-items: center; justify-content: center; background: #fff; padding: 18px; border: 1px solid var(--ink); box-shadow: 0 1px 0 var(--rule-soft), 0 14px 26px -16px rgba(35, 24, 21, 0.45); transition: transform .35s ease, box-shadow .35s ease; }
.piece img { display: block; min-width: 0; min-height: 0; max-width: 100%; max-height: 100%; width: auto; height: auto; object-fit: contain; user-select: none; -webkit-user-drag: none; }
.piece:hover .frame, .piece:focus-visible .frame { transform: translateY(-6px); box-shadow: 0 1px 0 var(--rule-soft), 0 22px 30px -16px rgba(35, 24, 21, 0.5); }
.piece:focus-visible { outline: none; }
.piece:focus-visible .frame { outline: 2px solid var(--red); outline-offset: 4px; }
.label { width: 100%; display: flex; flex-direction: column; gap: 4px; }
.label .t { font-family: var(--f-display); font-style: italic; font-size: 17px; line-height: 1.3; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.label .a { font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.label .a i { font-weight: 400; text-transform: none; letter-spacing: 0; }
.wall.small { --w: 220px; }
@media (max-width: 640px) { .wall { --w: 200px; } .wall.small { --w: 170px; } .wall-track { gap: 24px; } .piece .frame { padding: 12px; } }
@media (prefers-reduced-motion: reduce) { .piece .frame { transition: none; } }

.lightbox { position: fixed; inset: 0; z-index: 100; background: rgba(24, 17, 15, 0.94); color: var(--on-ink); display: grid; grid-template-rows: 1fr auto; padding: 56px 16px 20px; }
.lightbox[hidden] { display: none; }
.lightbox figure { margin: 0; min-height: 0; display: flex; align-items: center; justify-content: center; }
.lightbox img { max-width: min(100%, 1400px); max-height: 100%; object-fit: contain; background: #fff; padding: 10px; }
.lightbox .cap { text-align: center; padding-top: 16px; display: flex; flex-direction: column; gap: 4px; }
.lightbox .cap .t { font-family: var(--f-display); font-style: italic; font-size: clamp(20px, 2.4vw, 26px); }
.lightbox .cap .a { font-size: 13px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--on-ink-muted); }
.lightbox button { position: absolute; background: none; border: 0; color: var(--on-ink); font: inherit; cursor: pointer; min-width: 48px; min-height: 48px; font-size: 28px; line-height: 1; }
.lightbox button:hover { color: var(--on-ink-muted); }
.lightbox .x { top: 8px; right: 12px; }
.lightbox .pv { left: 8px; top: 50%; transform: translateY(-50%); }
.lightbox .nx { right: 8px; top: 50%; transform: translateY(-50%); }
/* honour-css:end */"""

JS = r"""<script>
// 950 Nét chữ gallery: walls drift slowly in a loop (paused on hover, focus, drag, or reduced motion); drag or swipe to browse; click a work for the lightbox
(function () {
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var walls = document.querySelectorAll('.wall');
  walls.forEach(function (wall) {
    var track = wall.querySelector('.wall-track');
    var originals = Array.prototype.slice.call(track.children);
    originals.forEach(function (el) { // a second copy makes the loop seamless
      var c = el.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.tabIndex = -1; c.dataset.clone = '1';
      track.appendChild(c);
    });
    var dir = wall.dataset.dir === 'right' ? -1 : 1, pos = 0, half = 0, paused = false, dragging = false, moved = 0;
    function measure() { half = track.scrollWidth / 2; }
    function start() { measure(); if (dir < 0) { pos = half; wall.scrollLeft = pos; } }
    if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
    window.addEventListener('resize', measure);
    var visible = true;
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }).observe(wall);
    var last = performance.now();
    function tick(now) {
      var dt = Math.min(now - last, 60); last = now;
      if (!still && !paused && !dragging && visible && half) {
        pos += dir * dt * 0.028;
        wall.scrollLeft = pos;
      } else { pos = wall.scrollLeft; }
      if (half) { if (pos >= half) { pos -= half; wall.scrollLeft = pos; } else if (pos <= 0 && dir < 0) { pos += half; wall.scrollLeft = pos; } }
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
    wall.addEventListener('mouseenter', function () { paused = true; });
    wall.addEventListener('mouseleave', function () { paused = false; });
    wall.addEventListener('focusin', function () { paused = true; });
    wall.addEventListener('focusout', function () { paused = false; });
    wall.addEventListener('touchstart', function () { paused = true; }, { passive: true });
    wall.addEventListener('touchend', function () { setTimeout(function () { paused = false; }, 2500); }, { passive: true });
    // mouse drag (touch uses native scrolling)
    var sx = 0, sl = 0;
    wall.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      dragging = true; moved = 0; sx = e.clientX; sl = wall.scrollLeft;
    });
    window.addEventListener('pointermove', function (e) {
      if (!dragging) return;
      moved = Math.max(moved, Math.abs(e.clientX - sx));
      if (moved > 5) wall.classList.add('dragging');
      wall.scrollLeft = sl - (e.clientX - sx);
      if (half) { if (wall.scrollLeft >= half) { sl -= half; } else if (wall.scrollLeft <= 0) { sl += half; } }
    });
    window.addEventListener('pointerup', function () {
      if (!dragging) return;
      dragging = false; pos = wall.scrollLeft;
      setTimeout(function () { wall.classList.remove('dragging'); }, 0);
    });
  });

  // Lightbox
  var box = document.getElementById('expo-lightbox');
  if (!box) return;
  document.body.appendChild(box); // above the sticky header
  var img = box.querySelector('img'), t = box.querySelector('.cap .t'), a = box.querySelector('.cap .a');
  var list = Array.prototype.slice.call(document.querySelectorAll('.piece:not([data-clone])'));
  var cur = 0, opener = null;
  function show(i) {
    cur = (i + list.length) % list.length;
    var p = list[cur];
    img.src = p.dataset.full; img.alt = p.dataset.title;
    t.textContent = p.dataset.title; a.textContent = p.dataset.author;
  }
  function open(i, from) { opener = from; show(i); box.hidden = false; document.body.style.overflow = 'hidden'; box.querySelector('.x').focus(); }
  function close() { box.hidden = true; img.removeAttribute('src'); document.body.style.overflow = ''; if (opener) opener.focus(); }
  document.querySelectorAll('.piece').forEach(function (p) {
    p.addEventListener('click', function () {
      var i = Number(p.dataset.i); open(i, p.dataset.clone ? list[i] : p);
    });
  });
  box.querySelector('.x').addEventListener('click', close);
  box.querySelector('.pv').addEventListener('click', function () { show(cur - 1); });
  box.querySelector('.nx').addEventListener('click', function () { show(cur + 1); });
  box.addEventListener('click', function (e) { if (e.target === box || e.target.tagName === 'FIGURE') close(); });
  document.addEventListener('keydown', function (e) {
    if (box.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(cur - 1);
    else if (e.key === 'ArrowRight') show(cur + 1);
  });
})();
</script>"""

ROMAN = ['I', 'II', 'III']

def section(lang):
    t = T[lang]
    out = [f'  <section id="{t["id"]}" class="expo">  <!-- honour:start -->',
           '    <div class="wrap narrow stack center expo-head">',
           f'      <p class="script">{t["h"]}</p>',
           f'      <p class="body-lg">{e(t["intro"])}</p>',
           f'      <p class="expo-hint">{e(t["hint"])}</p>',
           '    </div>']
    idx = 0
    for n, (board, slug, name, blurb) in enumerate(ROOMS):
        items = sorted([w for w in works if w['board'] == board], key=lambda w: w['code'])
        out.append(f'    <div class="room" id="vd-{slug}">')
        out.append(f'      <div class="wrap room-head"><div><h3>{e(name[lang])}</h3><p>{e(blurb[lang])}</p></div>'
                   '</div>')
        rows = [items[0::2], items[1::2]] if len(items) > 30 else [items]
        for r, row in enumerate(rows):
            cls = 'wall small' if len(rows) > 1 else 'wall'
            out.append(f'      <div class="{cls}" data-dir="{"right" if r % 2 else "left"}" role="region" aria-label="{e(name[lang])}{" " + str(r + 1) if len(rows) > 1 else ""}"><div class="wall-track">')
            for w in row:
                thumb = f'img/950/{w["code"]}.webp'; full = f'img/950/{w["code"]}-lg.webp'
                if not os.path.exists(os.path.join(repo, full)): full = thumb
                iw, ih = Image.open(os.path.join(repo, thumb)).size
                author = e(w['author']) if w['author'] else f'<i>{t["tba"]}</i>'
                da = e(w['author'] or t['tba'])
                out.append(f'        <button type="button" class="piece" data-i="{idx}" data-full="{t["prefix"]}{full}" data-title="{e(w["title"])}" data-author="{da}">'
                           f'<span class="frame"><img src="{t["prefix"]}{thumb}" alt="{e(w["title"])}" width="{iw}" height="{ih}" loading="lazy" draggable="false"></span>'
                           f'<span class="label" title="{e(w["title"])}"><span class="t">{e(w["title"])}</span><span class="a">{author}</span></span></button>')
                idx += 1
            out.append('      </div></div>')
        out.append('    </div>')
    out.append(f'    <div class="lightbox" id="expo-lightbox" role="dialog" aria-modal="true" aria-label="{e(t["h"])}" hidden>'
               f'<button type="button" class="x" aria-label="{t["close"]}">×</button>'
               f'<button type="button" class="pv" aria-label="{t["prev"]}">‹</button>'
               f'<button type="button" class="nx" aria-label="{t["next"]}">›</button>'
               '<figure><img alt=""></figure><div class="cap"><span class="t"></span><span class="a"></span></div></div>')
    out.append('    <div style="height: 72px"></div>')
    out.append(JS)
    out.append('  </section>  <!-- honour:end -->')
    return '\n'.join(out) + '\n'

for lang, path in [('vi', '2026.html'), ('en', 'en/2026.html')]:
    p = os.path.join(repo, path); s = open(p, encoding='utf-8').read()
    t = T[lang]
    # CSS: replace the marked block, or the first-version block, or insert
    if '/* honour-css:start */' in s:
        s = re.sub(r'/\* honour-css:start \*/.*?/\* honour-css:end \*/', lambda m: CSS, s, flags=re.S)
    elif '/* 950 Nét chữ honour roll */' in s:
        a = s.index('/* 950 Nét chữ honour roll */'); b = s.index('\n\n:root { padding-top', a)
        s = s[:a] + CSS + s[b:]
    else:
        s = s.replace(':root { padding-top: env(safe-area-inset-top', CSS + '\n\n:root { padding-top: env(safe-area-inset-top', 1)
    sec = section(lang)
    if '<!-- honour:start -->' in s:
        a = s.index(f'  <section id="{t["id"]}"'); b = s.index('<!-- honour:end -->') + len('<!-- honour:end -->\n')
        s = s[:a] + sec + s[b:]
    else:
        i = s.index('<section class="red-band">'); j = s.index('</section>', i) + len('</section>\n')
        s = s[:j] + '\n' + sec + s[j:]
        k = s.index(t['anchor'], s.index('<nav class="nav"')); k = s.index('</a>', k) + 4
        s = s[:k] + f'\n      <a href="#{t["id"]}">{t["nav"]}</a>' + s[k:]
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
