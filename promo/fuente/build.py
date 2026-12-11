import base64, io, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FB = os.environ.get('FLAREBELT', '/home/user/FlareBelt')   # carpeta del repo FlareBelt (capturas, fuentes, logo)
OUT = os.path.join(HERE, '..', 'flarebelt-promo.html')

def b64(b): return base64.b64encode(b).decode()
def font(p): return 'data:font/ttf;base64,' + b64(open(p, 'rb').read())

def jpg(path, size=None, box=None, q=82):
    im = Image.open(path).convert('RGB')
    if box: im = im.crop(box)
    if size: im = im.resize(size, Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=q, optimize=True)
    return 'data:image/jpeg;base64,' + b64(buf.getvalue())

C = FB + '/design/capturas/'
imgs = {
    'ficha': jpg(C + 'fb-03-ficha.png', (1500, 844)),
    'filtros': jpg(C + 'fb-02c-grilla.png', (1500, 844)),
    'caps': jpg(C + 'fb-05b-capitulos.png', (1500, 844)),
    'rank': jpg(C + 'fb-06-rankings.png', (1500, 844)),
}
# pósters recortados de fb-06 (sin las insignias de arriba)
P = C + 'fb-06-rankings.png'
posters = [jpg(P, (200, 262), (x, 575, x + 257, 912), 85) for x in (158, 1029, 1320, 1611)]
logo = 'data:image/png;base64,' + b64(open(FB + '/design/marca/diafragma-destello.png', 'rb').read())

html = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
rep = {
    '%%MONT%%': font(FB + '/app/src/main/res/font/montserrat_800_italic.ttf'),
    '%%EXO4%%': font(FB + '/app/src/main/res/font/exo_400.ttf'),
    '%%EXO6%%': font(FB + '/app/src/main/res/font/exo_600.ttf'),
    '%%LOGO%%': logo,
    '%%FICHA%%': imgs['ficha'], '%%FILTROS%%': imgs['filtros'], '%%CAPS%%': imgs['caps'], '%%RANK%%': imgs['rank'],
    '%%P0%%': posters[0], '%%P1%%': posters[1], '%%P2%%': posters[2], '%%P3%%': posters[3],
}
for k, v in rep.items():
    assert k in html, k
    html = html.replace(k, v)
open(OUT, 'w', encoding='utf-8').write(html)
print(OUT, len(html) // 1024, 'KB')
