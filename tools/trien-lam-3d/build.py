"""Build trien-lam-3d.html from template.html + tools/vinh-danh/works.json. Run from repo root."""
import json
from PIL import Image
w = json.load(open('tools/vinh-danh/works.json', encoding='utf-8'))
order = {'Thư pháp': 0, 'Calligraphy': 1, 'Chữ đẹp': 2}
out = []
for o in sorted(w, key=lambda o: (order[o['board']], o['code'])):
    im = Image.open(f'img/950/{o["code"]}.webp')
    out.append({'c': o['code'], 'b': order[o['board']], 't': o['title'], 'a': o['author'] or '', 'w': im.size[0], 'h': im.size[1]})
data = json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
s = open('tools/trien-lam-3d/template.html', encoding='utf-8').read().replace('__WORKS__', data)
open('trien-lam-3d.html', 'w', encoding='utf-8').write(s)
print('ok', len(out))
