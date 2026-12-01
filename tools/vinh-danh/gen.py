"""Build the 950 Nét chữ honour section into 2026.html and en/2026.html.
Usage: python3 gen.py REPO_DIR   (re-run after adding images to img/950/<code>.webp)"""
import json, os, sys, html
repo = sys.argv[1]
works = json.load(open(os.path.join(os.path.dirname(__file__), 'works.json'), encoding='utf-8'))
BOARDS = [('Calligraphy', 'calligraphy', 'Calligraphy', 'Calligraphy'),
          ('Thư pháp', 'thu-phap', 'Thư pháp', 'Thư pháp (East Asian calligraphy)'),
          ('Chữ đẹp', 'chu-dep', 'Chữ đẹp', 'Chữ đẹp (handwriting)')]
T = {
 'vi': dict(id='vinh-danh', anchor='#chuong-trinh">', prefix='', h='Vinh danh', intro='95 tác phẩm tiêu biểu của cuộc thi “950 Nét chữ”, được Ban giám khảo lựa chọn để vinh danh và trưng bày tại Vietnam Pen Show 2026.',
            tba='Tên tác giả đang cập nhật', works='tác phẩm', soon='Ảnh đang cập nhật', open='Xem ảnh lớn: '),
 'en': dict(id='honour-roll', anchor='#programme">', prefix='../', h='Honour roll', intro='95 outstanding works from the “950 Nét chữ” contest, chosen by the jury to be honoured and exhibited at Vietnam Pen Show 2026.',
            tba='Author name to be confirmed', works='works', soon='Image coming soon', open='View larger: '),
}
CSS = """
/* 950 Nét chữ honour roll */
.honour-nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px 24px; font-size: 13px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; }
.honour-nav a { text-decoration: none; padding-block: 10px; }
.honour-group { width: 100%; display: flex; flex-direction: column; gap: 20px; text-align: left; scroll-margin-top: 110px; }
.honour-group h3 { font-family: var(--f-display); font-weight: 400; font-size: clamp(26px, 3vw, 34px); border-bottom: 1px solid var(--ink); padding-bottom: 10px; display: flex; justify-content: space-between; align-items: baseline; gap: 12px; }
.honour-group h3 span { font-family: var(--f-body); font-size: 14px; color: var(--muted); }
.works { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 24px 20px; }
.work { display: flex; flex-direction: column; gap: 10px; min-width: 0; }
.work .ph { aspect-ratio: 3 / 4; background: var(--tint); border: 1px solid var(--rule-soft); display: flex; align-items: center; justify-content: center; overflow: hidden; color: var(--muted); font-size: 12px; text-align: center; padding: 8px; }
.work a.ph { padding: 0; background: var(--paper-2); }
.work .ph img { display: block; width: 100%; height: 100%; object-fit: contain; }
.work .t { font-family: var(--f-display); font-size: 18px; line-height: 1.3; overflow-wrap: anywhere; }
.work .a { font-size: 14px; color: var(--muted); }
.work .a i { font-style: italic; }
.work:not(:has(.ph)) { border-top: 1px solid var(--rule-soft); padding-top: 12px; gap: 6px; }
.work .c { font-size: 11px; font-weight: 600; letter-spacing: 0.1em; color: var(--muted); }
@media (max-width: 520px) { .works { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px 14px; } .work .t { font-size: 16px; } }
"""
def section(lang):
    t = T[lang]; e = html.escape
    out = [f'  <section id="{t["id"]}" class="wrap section stack center" style="gap: 40px">  <!-- honour:start -->',
           f'    <p class="script">{t["h"]}</p>',
           f'    <p class="body-lg" style="margin-top: -16px">{e(t["intro"])}</p>',
           '    <nav class="honour-nav" aria-label="' + t['h'] + '">' +
           ''.join(f'<a href="#vd-{slug}">{e(vi if lang=="vi" else en)}</a>' for vi_name, slug, vi, en in BOARDS) + '</nav>']
    for board, slug, vi, en in BOARDS:
        items = sorted([w for w in works if w['board'] == board], key=lambda w: w['code'])
        out.append(f'    <div class="honour-group" id="vd-{slug}">')
        out.append(f'      <h3>{e(vi if lang=="vi" else en)}<span>{len(items)} {t["works"]}</span></h3>')
        out.append('      <ol class="works">')
        for w in items:
            img = f'img/950/{w["code"]}.webp'; full = f'img/950/{w["code"]}-lg.webp'
            author = e(w['author']) if w['author'] else f'<i>{t["tba"]}</i>'
            if os.path.exists(os.path.join(repo, img)):
                href = full if os.path.exists(os.path.join(repo, full)) else img
                ph = (f'<a class="ph" href="{t["prefix"]}{href}" aria-label="{e(t["open"] + w["title"])}">'
                      f'<img src="{t["prefix"]}{img}" alt="{e(w["title"])}, {e(w["author"] or "")}" loading="lazy"></a>')
            else:
                ph = ''
            out.append(f'        <li class="work">{ph}<span class="c">{w["code"]}</span><span class="t">{e(w["title"])}</span><span class="a">{author}</span></li>')
        out.append('      </ol>')
        out.append('    </div>')
    out.append('  </section>  <!-- honour:end -->')
    return '\n'.join(out) + '\n'

for lang, path, navtxt in [('vi', '2026.html', 'Vinh danh'), ('en', 'en/2026.html', 'Honour roll')]:
    p = os.path.join(repo, path); s = open(p, encoding='utf-8').read()
    sec = section(lang)
    if '<!-- honour:start -->' in s:
        a = s.index(f'  <section id="{T[lang]["id"]}"'); b = s.index('<!-- honour:end -->') + len('<!-- honour:end -->\n')
        s = s[:a] + sec + s[b:]
    else:
        # insert after the red 950 Nét chữ band
        i = s.index('<section class="red-band">'); j = s.index('</section>', i) + len('</section>\n')
        s = s[:j] + '\n' + sec + s[j:]
        s = s.replace(':root { padding-top: env(safe-area-inset-top', CSS.strip('\n') + '\n\n:root { padding-top: env(safe-area-inset-top', 1)
        anchor = T[lang]['anchor']
        k = s.index(anchor, s.index('<nav class="nav"')); k = s.index('</a>', k) + 4
        s = s[:k] + f'\n      <a href="#{T[lang]["id"]}">{navtxt}</a>' + s[k:]
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
