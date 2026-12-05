"""Prototype home page: clean gallery look with drifting walls of the 95 works.
Run from repo root: python3 tools/thu-nghiem/build.py  ->  thu-nghiem.html"""
import json, html
from PIL import Image
e = html.escape
works = json.load(open('tools/vinh-danh/works.json', encoding='utf-8'))
BOARD = {'Thư pháp': 'Bảng A · Hán Nôm', 'Calligraphy': 'Bảng B · Thư pháp Quốc ngữ', 'Chữ đẹp': 'Bảng C · Nét chữ Trẻ'}
for w in works:
    w['size'] = Image.open(f'img/950/{w["code"]}.webp').size
by = {k: sorted([w for w in works if w['board'] == k], key=lambda w: w['code']) for k in BOARD}
idx = {w['code']: i for i, w in enumerate(works)}

def piece(w):
    iw, ih = w['size']
    return (f'<button type="button" class="pc" data-i="{idx[w["code"]]}"><span class="mt"><img src="/img/950/{w["code"]}.webp" width="{iw}" height="{ih}" alt="{e(w["title"])}" loading="lazy" draggable="false"></span>'
            f'<span class="lb"><b>{e(w["title"])}</b><i>{e(w["author"] or "Tác giả đang cập nhật")}</i></span></button>')

a = by['Thư pháp']
rows = [(a[0::2], 'l', 34), (by['Calligraphy'] + by['Chữ đẹp'], 'r', 26), (a[1::2], 'l', 30)]
walls = ''.join(f'<div class="row" data-dir="{d}" data-speed="{s}"><div class="trk">{"".join(piece(w) for w in ws)}</div></div>' for ws, d, s in rows)
data = json.dumps([{'c': w['code'], 't': w['title'], 'a': w['author'] or 'Tác giả đang cập nhật', 'b': BOARD[w['board']]} for w in works], ensure_ascii=False).replace('</', '<\\/')

def tile(name, href, img, extra=''):
    return f'<a class="tile" href="{href}"><img src="{img}" alt="" loading="lazy"{extra}><span>{name}</span></a>'
tiles = ''.join([
    tile('Hán Nôm', '/trien-lam-3d.html#a', '/img/950/950-054.webp'),
    tile('Thư pháp Quốc ngữ', '/trien-lam-3d.html#b', '/img/950/950-001.webp'),
    tile('Nét chữ Trẻ', '/trien-lam-3d.html#c', '/img/950/950-046.webp'),
    tile('Hồ Văn 3D', '/trien-lam-3d.html', '/img/vps-2026-van-mieu-1.jpg'),
    tile('Bộ sưu tập bút', '/the-gioi-but.html', '/img/vps-fb-2024-pens.jpg'),
    '<button type="button" class="tile" id="rand"><img src="/img/950/950-015.webp" alt=""><span>↻ Ngẫu nhiên</span></button>',
])

HTML = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Vietnam Pen Show 2026 · Bản thử trang chủ</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root {{ --bg: #FBF9F5; --ink: #1f1a17; --mut: #6f6760; --line: #E7E1D8; --red: #A8141C; --soft: #F3EEE6; --serif: 'Fraunces', Georgia, serif; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ scroll-behavior: smooth; }}
body {{ background: var(--bg); color: var(--ink); font-family: 'Be Vietnam Pro', system-ui, sans-serif; font-size: 15px; -webkit-font-smoothing: antialiased; overflow-x: hidden; }}
a {{ color: inherit; text-decoration: none; }} button {{ font: inherit; color: inherit; }}
img {{ display: block; }}
@media (pointer: fine) {{ html {{ cursor: url("/img/cursor/pen.svg") 3 29, auto; }} a, button {{ cursor: url("/img/cursor/pen-red.svg") 3 29, pointer !important; }} }}
:focus-visible {{ outline: 2px solid var(--red); outline-offset: 3px; }}
.nav {{ position: sticky; top: 0; z-index: 20; display: flex; align-items: center; gap: 30px; padding: 16px clamp(18px, 4vw, 48px); background: rgba(251,249,245,.92); backdrop-filter: blur(8px); border-bottom: 1px solid var(--line); }}
.logo {{ font-family: var(--serif); font-weight: 600; font-size: 21px; letter-spacing: -.01em; margin-right: auto; }} .logo span {{ color: var(--red); }}
.nav a.l {{ font-size: 14px; }}
@media (max-width: 700px) {{ .nav a.l {{ display: none; }} .nav a.l.k3 {{ display: inline; }} }}
.btn {{ display: inline-flex; align-items: center; gap: 8px; border-radius: 999px; padding: 13px 22px; font-weight: 500; font-size: 14.5px; border: 1px solid var(--line); background: #fff; white-space: nowrap; }}
.btn.r {{ background: var(--red); border-color: var(--red); color: #fff; }}
.k {{ font-size: 11.5px; font-weight: 600; letter-spacing: .16em; text-transform: uppercase; color: var(--red); }}

/* hero + drifting walls */
.hero {{ text-align: center; padding: 40px 20px 26px; }}
.hero h1 {{ font-family: var(--serif); font-weight: 500; font-size: clamp(36px, 5vw, 62px); line-height: 1.04; letter-spacing: -.02em; margin: 12px auto 14px; max-width: 900px; text-wrap: balance; }}
.hero h1 em {{ font-style: italic; color: var(--red); }}
.hero p {{ font-size: 17.5px; line-height: 1.55; color: #3b3430; max-width: 600px; margin: 0 auto; }}
.hero .bt {{ display: flex; gap: 12px; justify-content: center; flex-wrap: wrap; margin-top: 22px; }}
.walls {{ display: flex; flex-direction: column; gap: 14px; padding: 6px 0 24px; }}
.row {{ overflow: hidden; cursor: grab; touch-action: pan-y; -webkit-mask: linear-gradient(90deg, transparent, #000 5%, #000 95%, transparent); mask: linear-gradient(90deg, transparent, #000 5%, #000 95%, transparent); }}
.row.drag {{ cursor: grabbing; }} .row.drag .pc {{ pointer-events: none; }}
.trk {{ display: flex; align-items: flex-end; gap: 30px; width: max-content; will-change: transform; padding: 8px 0 4px; }}
.pc {{ flex: none; border: 0; background: none; padding: 0; display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center; cursor: zoom-in; }}
.mt {{ background: #fff; padding: 12px; box-shadow: 0 1px 0 var(--line), 0 18px 26px -20px rgba(40,25,15,.45); transition: transform .35s ease, box-shadow .35s ease; }}
.mt img {{ height: var(--h, 200px); width: auto; user-select: none; -webkit-user-drag: none; background: var(--soft); }}
.row:nth-child(2) {{ --h: 160px; }}
.lb {{ max-width: 230px; display: grid; gap: 1px; opacity: 0; transform: translateY(-4px); transition: opacity .25s, transform .25s; }}
.lb b {{ font-weight: 500; font-size: 13.5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }} .lb i {{ font-style: normal; color: var(--mut); font-size: 12.5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.pc:hover .mt, .pc:focus-visible .mt {{ transform: translateY(-8px); box-shadow: 0 1px 0 var(--line), 0 26px 30px -18px rgba(40,25,15,.5); }}
.pc:hover .lb, .pc:focus-visible .lb {{ opacity: 1; transform: none; }}
.wcap {{ text-align: center; color: var(--mut); font-size: 13px; }}
@media (max-width: 700px) {{ .mt img {{ height: 160px; }} .row:nth-child(2) .mt img {{ height: 130px; }} .trk {{ gap: 18px; }} .mt {{ padding: 8px; }} .lb {{ opacity: 1; transform: none; max-width: 170px; }} }}

.live {{ margin: 10px clamp(18px, 4vw, 48px) 0; border: 1px solid var(--line); border-radius: 14px; background: #fff; display: flex; align-items: center; gap: 16px; padding: 14px 20px; flex-wrap: wrap; }}
.live .dot {{ width: 10px; height: 10px; border-radius: 50%; background: var(--red); box-shadow: 0 0 0 5px rgba(168,20,28,.15); animation: pulse 2s infinite; }}
.live.off .dot {{ background: var(--mut); box-shadow: none; animation: none; }}
@keyframes pulse {{ 50% {{ box-shadow: 0 0 0 9px rgba(168,20,28,.05); }} }}
.live b {{ font-weight: 600; }} .live .t {{ color: var(--mut); }} .live a {{ margin-left: auto; color: var(--red); font-weight: 500; font-size: 14px; }}
.sec {{ padding: 64px clamp(18px, 4vw, 48px) 0; }}
.sh {{ display: flex; justify-content: space-between; align-items: end; gap: 16px; margin-bottom: 22px; }} .sh h2 {{ font-family: var(--serif); font-weight: 500; font-size: 36px; letter-spacing: -.01em; }} .sh p {{ color: var(--mut); margin-top: 4px; }} .sh a {{ font-weight: 500; color: var(--red); font-size: 14.5px; white-space: nowrap; }}
.tiles {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 14px; }}
.tile {{ position: relative; height: 210px; border-radius: 14px; overflow: hidden; background: var(--soft); border: 0; padding: 0; }} .tile img {{ width: 100%; height: 100%; object-fit: cover; transition: transform .5s ease; }} .tile:hover img {{ transform: scale(1.05); }}
.tile span {{ position: absolute; left: 50%; bottom: 12px; transform: translateX(-50%); background: #fff; border-radius: 999px; padding: 8px 14px; font-size: 13.5px; font-weight: 500; white-space: nowrap; box-shadow: 0 2px 6px rgba(0,0,0,.12); }}
@media (max-width: 900px) {{ .tiles {{ grid-template-columns: repeat(3, 1fr); }} }}
@media (max-width: 560px) {{ .tiles {{ grid-template-columns: repeat(2, 1fr); }} .tile {{ height: 160px; }} }}
.feat {{ display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }}
@media (max-width: 800px) {{ .feat {{ grid-template-columns: 1fr; }} }}
.fc .fi {{ height: 340px; border-radius: 14px; overflow: hidden; background: var(--soft); display: flex; align-items: center; justify-content: center; }} .fc .fi img {{ max-height: 100%; max-width: 100%; }}
.pill {{ display: inline-block; border-radius: 999px; padding: 5px 11px; font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; background: var(--red); color: #fff; margin-top: 14px; }}
.fc h3 {{ font-family: var(--serif); font-weight: 500; font-size: 28px; margin: 12px 0 2px; }} .fc .m {{ color: var(--mut); font-size: 14px; }} .fc p {{ margin-top: 10px; line-height: 1.6; color: #3b3430; }} .fc .go {{ display: inline-block; margin-top: 10px; color: var(--red); font-weight: 500; }}
.foot {{ margin-top: 70px; padding: 30px clamp(18px, 4vw, 48px); border-top: 1px solid var(--line); display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; color: var(--mut); font-size: 13.5px; }}
.note {{ background: var(--ink); color: #fff; text-align: center; font-size: 13px; padding: 8px 12px; }}

.box {{ position: fixed; inset: 0; z-index: 50; background: rgba(24,18,16,.94); color: #FAF6EE; display: grid; grid-template-rows: 1fr auto; padding: 56px 16px 22px; }}
.box[hidden] {{ display: none; }}
.box figure {{ min-height: 0; display: flex; align-items: center; justify-content: center; }}
.box img {{ max-width: min(100%, 1400px); max-height: 100%; object-fit: contain; background: #fff; padding: 10px; }}
.box .cap {{ text-align: center; padding-top: 16px; display: grid; gap: 4px; }} .box .cap b {{ font-family: var(--serif); font-style: italic; font-weight: 400; font-size: clamp(20px, 2.4vw, 26px); }} .box .cap span {{ font-size: 13px; letter-spacing: .08em; text-transform: uppercase; color: #D8D2C8; }}
.box > button {{ position: absolute; background: none; border: 0; color: #FAF6EE; min-width: 48px; min-height: 48px; font-size: 28px; }}
.box .x {{ top: 8px; right: 12px; }} .box .pv {{ left: 8px; top: 50%; }} .box .nx {{ right: 8px; top: 50%; }}
@media (prefers-reduced-motion: reduce) {{ .mt, .lb, .tile img {{ transition: none; }} .row {{ overflow-x: auto; }} }}
</style>
</head>
<body>
<div class="note">Bản thử trang chủ mới · chưa thay thế trang chính</div>
<nav class="nav"><a class="logo" href="/">Vietnam Pen Show <span>2026</span></a><a class="l" href="/2026.html#vinh-danh">Tác phẩm</a><a class="l" href="/2026.html#chuong-trinh">Chương trình</a><a class="l k3" href="/trien-lam-3d.html">Hồ Văn 3D</a><a class="l" href="/2026.html#thong-tin">Thông tin</a></nav>

<section class="hero"><div class="k">05 &amp; 06.12.2026 · Hồ Văn, Văn Miếu Quốc Tử Giám</div>
<h1>Ngày hội của <em>bút máy</em> và chữ viết</h1>
<p>Hai ngày sửa bút, pha mực, nghe chuyện sưu tầm, và 95 tác phẩm của cuộc thi “950 Nét chữ” đang treo quanh Hồ Văn.</p>
<div class="bt"><a class="btn r" href="#tac-pham">Xem 95 tác phẩm</a><a class="btn" href="/trien-lam-3d.html">Dạo Hồ Văn 3D</a></div></section>

<section class="walls" id="tac-pham" aria-label="95 tác phẩm 950 Nét chữ">{walls}</section>
<p class="wcap">Rê chuột để dừng, kéo để xem nhanh, bấm vào tác phẩm để phóng to.</p>

<div class="live" id="live"><span class="dot"></span><b id="lvh">Đang diễn ra</b><span class="t" id="lvt"></span><a href="/2026.html#chuong-trinh">Cả chương trình →</a></div>

<section class="sec"><div class="sh"><div><h2>Bắt đầu xem</h2><p>Sáu lối vào Pen Show năm nay.</p></div></div><div class="tiles">{tiles}</div></section>

<section class="sec"><div class="feat">
<div class="fc"><div class="fi"><img src="/img/950/950-029-lg.webp" alt="Quê hương, Hàn Minh Khôi" loading="lazy"></div><span class="pill">Giải Kim bút Khuê Quang</span><h3>Quê hương</h3><div class="m">Hàn Minh Khôi · Bảng B · Thư pháp Quốc ngữ</div>
<p>Anh chọn bố cục khó nhất: không kẻ dòng, không đường gióng tâm. “Chữ viết sẽ không đều như khi kẻ dòng, nhưng chắc chắn sẽ toát lên được cái thần.”</p><button type="button" class="go" data-open="950-029" style="border:0;background:none;padding:0">Xem tác phẩm →</button></div>
<div class="fc"><div class="fi"><img src="/img/vps-2026-van-mieu-1.jpg" alt="Hồ Văn" loading="lazy" style="width:100%;height:100%;max-width:none;object-fit:cover"></div><span class="pill" style="background:var(--ink)">Triển lãm trực tuyến</span><h3>Hồ Văn, lúc chiều muộn</h3><div class="m">95 tác phẩm quanh hồ · mở cửa mọi lúc</div>
<p>Kéo để bay quanh hồ, bấm “Vào xem” để dạo dọc lối đi và đứng trước từng tác phẩm.</p><a class="go" href="/trien-lam-3d.html">Vào triển lãm →</a></div></div></section>

<footer class="foot"><span>Vietnam Pen Show · Hồ Văn, 58 P. Quốc Tử Giám, Hà Nội</span><span>Vào cửa tự do · 08:30 đến 17:00</span></footer>

<div class="box" id="box" role="dialog" aria-modal="true" aria-label="Tác phẩm" hidden><button type="button" class="x" aria-label="Đóng">×</button><button type="button" class="pv" aria-label="Tác phẩm trước">‹</button><button type="button" class="nx" aria-label="Tác phẩm sau">›</button><figure><img alt=""></figure><div class="cap"><b></b><span></span></div></div>

<script id="works" type="application/json">{data}</script>
<script>
(function () {{
  var W = JSON.parse(document.getElementById('works').textContent);
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- drifting walls: each row loops forever, pauses on hover, can be dragged or swiped ----
  document.querySelectorAll('.row').forEach(function (row) {{
    var trk = row.querySelector('.trk');
    Array.prototype.slice.call(trk.children).forEach(function (el) {{ var c = el.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.tabIndex = -1; trk.appendChild(c); }});
    if (still) return;
    var dir = row.dataset.dir === 'r' ? 1 : -1, speed = +row.dataset.speed, x = 0, half = 0, hover = false, drag = null, vel = 0, last = performance.now();
    function measure() {{ half = trk.scrollWidth / 2; if (dir > 0 && x === 0) x = -half; }}
    measure(); addEventListener('load', measure); addEventListener('resize', measure);
    row.addEventListener('mouseenter', function () {{ hover = true; }});
    row.addEventListener('mouseleave', function () {{ hover = false; }});
    row.addEventListener('focusin', function () {{ hover = true; }});
    row.addEventListener('focusout', function () {{ hover = false; }});
    row.addEventListener('pointerdown', function (e) {{ drag = {{ x: e.clientX, y: e.clientY, sx: x, moved: 0, axis: null }}; vel = 0; }});
    addEventListener('pointermove', function (e) {{
      if (!drag) return; var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (!drag.axis && Math.abs(dx) + Math.abs(dy) > 6) drag.axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
      if (drag.axis !== 'x') return;
      drag.moved = Math.abs(dx); row.classList.add('drag'); vel = e.movementX || 0; x = drag.sx + dx;
    }});
    addEventListener('pointerup', function () {{ if (!drag) return; drag = null; setTimeout(function () {{ row.classList.remove('drag'); }}, 0); }});
    addEventListener('pointercancel', function () {{ drag = null; row.classList.remove('drag'); }});
    var seen = true;
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) {{ seen = en[0].isIntersecting; }}).observe(row);
    (function tick(now) {{
      var dt = Math.min(now - last, 50) / 1000; last = now;
      if (!drag && seen) {{
        if (Math.abs(vel) > .1) {{ x += vel; vel *= .92; }}
        else if (!hover) x += dir * speed * dt;
      }}
      if (half) {{ while (x <= -half) x += half; while (x > 0) x -= half; }}
      trk.style.transform = 'translate3d(' + x.toFixed(2) + 'px,0,0)';
      requestAnimationFrame(tick);
    }})(last);
  }});

  // ---- lightbox ----
  var box = document.getElementById('box'), img = box.querySelector('img'), cb = box.querySelector('.cap b'), cs = box.querySelector('.cap span'), cur = 0, opener = null;
  function show(i) {{ cur = (i + W.length) % W.length; var w = W[cur]; img.src = '/img/950/' + w.c + '-lg.webp'; img.alt = w.t; cb.textContent = w.t; cs.textContent = w.a + ' · ' + w.b; }}
  function open(i, from) {{ opener = from; show(i); box.hidden = false; document.body.style.overflow = 'hidden'; box.querySelector('.x').focus(); }}
  function close() {{ box.hidden = true; img.removeAttribute('src'); document.body.style.overflow = ''; if (opener) opener.focus(); }}
  document.querySelectorAll('.pc').forEach(function (p) {{ p.addEventListener('click', function () {{ if (!p.closest('.row').classList.contains('drag')) open(+p.dataset.i, p); }}); }});
  document.querySelectorAll('[data-open]').forEach(function (b) {{ b.addEventListener('click', function () {{ open(W.findIndex(function (w) {{ return w.c === b.dataset.open; }}), b); }}); }});
  document.getElementById('rand').addEventListener('click', function (e) {{ open(Math.floor(Math.random() * W.length), e.currentTarget); }});
  box.querySelector('.x').onclick = close; box.querySelector('.pv').onclick = function () {{ show(cur - 1); }}; box.querySelector('.nx').onclick = function () {{ show(cur + 1); }};
  box.addEventListener('click', function (e) {{ if (e.target === box || e.target.tagName === 'FIGURE') close(); }});
  addEventListener('keydown', function (e) {{ if (box.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); }});

  // ---- "đang diễn ra": follows Hà Nội time over the two days ----
  var P = {{
    '2026-12-05': [['08:30', '09:00', 'Đón tiếp đại biểu, khách mời'], ['09:00', '11:00', 'Lễ khai mạc, trao giải “950 Nét chữ”, nghi thức khai bút'], ['11:00', '13:30', 'Tham quan triển lãm và gian hàng'], ['13:30', '17:00', 'Pen Clinic, pha trộn mực, bút custom, International Pen Talk'], ['17:00', '20:00', 'Gặp gỡ cộng đồng bút']],
    '2026-12-06': [['08:30', '09:00', 'Đón tiếp đại biểu, khách mời'], ['09:00', '10:30', 'Talkshow về lịch sử, cấu tạo bút máy'], ['10:30', '13:30', 'Đấu giá'], ['13:30', '17:00', 'Pen Clinic, pha trộn mực, bút custom, International Pen Talk'], ['17:00', '20:00', 'Gặp gỡ cộng đồng bút']]
  }};
  var DAY = {{ '2026-12-05': 'Thứ Bảy 05.12', '2026-12-06': 'Chủ nhật 06.12' }};
  function upd() {{
    var f = new Intl.DateTimeFormat('en-CA', {{ timeZone: 'Asia/Ho_Chi_Minh', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }}).formatToParts(new Date());
    var g = {{}}; f.forEach(function (p) {{ g[p.type] = p.value; }});
    var d = g.year + '-' + g.month + '-' + g.day, t = g.hour + ':' + g.minute, live = document.getElementById('live'), h = document.getElementById('lvh'), s = document.getElementById('lvt');
    var list = P[d], now = list && list.filter(function (r) {{ return t >= r[0] && t < r[1]; }})[0];
    if (now) {{ live.classList.remove('off'); h.textContent = 'Đang diễn ra'; s.textContent = DAY[d] + ' · ' + now[0] + ' đến ' + now[1] + ' · ' + now[2]; return; }}
    live.classList.add('off');
    if (d < '2026-12-05' || (d === '2026-12-05' && t < '08:30')) {{ h.textContent = 'Sắp mở cửa'; s.textContent = 'Thứ Bảy 05.12 · 08:30 · Hồ Văn, 58 P. Quốc Tử Giám'; }}
    else if (d === '2026-12-05') {{ h.textContent = 'Hẹn gặp ngày mai'; s.textContent = 'Chủ nhật 06.12 · mở cửa 08:30'; }}
    else {{ h.textContent = 'Cảm ơn bạn đã đến'; s.textContent = '95 tác phẩm vẫn ở đây, và ở Hồ Văn 3D'; }}
  }}
  upd(); setInterval(upd, 30000);
}})();
</script>
</body>
</html>
'''
open('thu-nghiem.html', 'w', encoding='utf-8').write(HTML)
print('ok')
