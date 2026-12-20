# контактный лист скачанных картинок для просмотра агентом
import glob,sys
from PIL import Image,ImageDraw,ImageOps
files=sorted(glob.glob('/tmp/markova-src/img/*'))+sorted(glob.glob('/tmp/markova-src/img157/*'))
W=220;cols=6
ims=[]
for f in files:
    try:
        im=Image.open(f);im=ImageOps.exif_transpose(im).convert('RGB');im.thumbnail((W,W))
        ims.append((f.split('/')[-1].split('.')[0],im))
    except Exception as e: print('skip',f,e)
rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(cols*W,rows*(W+18)),'white');d=ImageDraw.Draw(sheet)
for k,(n,im) in enumerate(ims):
    x=(k%cols)*W;y=(k//cols)*(W+18)
    sheet.paste(im,(x+(W-im.width)//2,y+(W-im.height)//2));d.text((x+4,y+W+3),n,fill='black')
sheet.save('/tmp/markova-src/sheet.jpg',quality=80);print(len(ims),sheet.size)
