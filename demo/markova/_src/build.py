# Сборка картинок мини-приложения Анны Марковой: исходники с embroiderycourse.ru (скачаны в /tmp/markova-src)
# -> webp в ../i, список галереи -> ../gallery.js
import glob, json, os
from PIL import Image, ImageOps

SRC = '/tmp/markova-src'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.makedirs(f'{OUT}/i/g', exist_ok=True)


def find(name):
    for d in ('img', 'img157'):
        f = glob.glob(f'{SRC}/{d}/{name}.*')
        if f:
            return f[0]
    return None


def save(src, dst, w, q=78, crop=None, box=None):
    im = ImageOps.exif_transpose(Image.open(src))
    if box:
        im = im.crop(tuple(box))
    if im.mode in ('RGBA', 'LA', 'P'):  # прозрачное — на кремовый фон сайта, не на чёрный
        im = im.convert('RGBA')
        bg = Image.new('RGB', im.size, (250, 243, 238))
        bg.paste(im, mask=im.split()[3])
        im = bg
    im = im.convert('RGB')
    if crop:
        im = ImageOps.fit(im, crop, Image.LANCZOS)
    im.thumbnail((w, w), Image.LANCZOS)  # w — предел по длинной стороне
    im.save(dst, 'WEBP', quality=q, method=6)
    return os.path.getsize(dst)


CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pick.json')))
for dst, (name, w, *box) in CFG['single'].items():
    f = find(name)
    print(dst, name, save(f, f'{OUT}/i/{dst}.webp', w, box=box[0] if box else None) if f else 'НЕТ ИСХОДНИКА')

G = []
for cat, title, names in CFG['gallery']:
    for n in names:
        f = find(n)
        if not f:
            print('нет', n)
            continue
        key = f'{cat}-{n.split("_")[-1]}'
        save(f, f'{OUT}/i/g/{key}.webp', 1100, 72)
        save(f, f'{OUT}/i/g/{key}-s.webp', 480, 74, crop=(480, 480))
        G.append({'s': f'i/g/{key}-s.webp', 'f': f'i/g/{key}.webp', 'c': cat, 't': title, 'home': n in CFG['home']})
open(f'{OUT}/gallery.js', 'w').write('var G=' + json.dumps(G, ensure_ascii=False) + ';\n')
print('галерея', len(G))
