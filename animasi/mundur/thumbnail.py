"""python3 thumbnail.py -> thumbnail.png. Render dulu: O=$PWD/coba/th FULL=1 PC=100 SPP=20 TH=4 FR=0 python3 set.py TH 0 0 $PWD/coba/th"""
import sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
import skia
exec(open('/home/user/animasi/salahojol/thumbnail.py').read().split("if __name__")[0])
s=skia.Surface(1080,1920);c=s.getCanvas();gambar(c,1080/I.width(),0,0,I.width(),I.height())
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,800)],[0xE0101820,0x00101820])))
tulis(c,'MASUK VIDEO',540,290,136,0xFFFFFFFF,30);tulis(c,'ORANG?!',540,485,196,AKSEN,40)
panah(c,(830,1560),(440,1575),(640,1480),28);kotak(c,'MUNDUR AJA',690,1720,96,rot=-4)
s.makeImageSnapshot().save('thumbnail.png',skia.kPNG)
