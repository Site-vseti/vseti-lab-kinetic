# обложка 640x360 для мини-приложения у BotFather
from PIL import Image, ImageDraw, ImageFont, ImageOps
W, H = 640, 360
bg = Image.new('RGB', (W, H), (250, 243, 238))
ph = ImageOps.exif_transpose(Image.open('/tmp/markova-src/img/g06_94214a.jpg')).convert('RGB')
ph = ImageOps.fit(ph, (270, H), Image.LANCZOS, centering=(0.5, 0.3))
bg.paste(ph, (W - 270, 0))
d = ImageDraw.Draw(bg)
f = '/home/sergei/.fonts/gf/Cormorant[wght].ttf'
big = ImageFont.truetype(f, 46); big.set_variation_by_axes([500])
sm = ImageFont.truetype('/home/sergei/.fonts/gf/Manrope[wght].ttf', 13); sm.set_variation_by_axes([600])
d.text((34, 92), 'ШКОЛА РУССКОЙ ВЫШИВКИ', font=sm, fill=(138, 106, 48))
d.text((32, 118), 'Анна', font=big, fill=(65, 64, 66))
d.text((32, 166), 'Маркова', font=big, fill=(65, 64, 66))
d.line((34, 236, 124, 236), fill=(176, 137, 74), width=2)
d.text((34, 252), 'курсы · работы · мастер-классы', font=sm, fill=(110, 106, 107))
bg.save('/tmp/markova-cover.jpg', quality=90)
print(bg.size)
