"""python3 thumbnail.py -> thumbnail.png. Render dulu: O=$PWD/coba/th FULL=1 PC=100 SPP=20 TH=4 FR=0 python3 set.py TH 0 0 $PWD/coba/th"""
import skia
exec(open('/home/user/animasi/salahojol/thumbnail.py').read().split("if __name__")[0])
s=skia.Surface(1080,1920);c=s.getCanvas();gambar(c,1.0,0,0,1080,1920)
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[0xD0101820,0x00101820])))
tulis(c,'DIKIRA NGAJAK',540,300,128,0xFFFFFFFF);tulis(c,'SALAMAN',540,495,194,0xFFFFD21F,30)
panah(c,(420,1770),(262,1610),(270,1740));kotak(c,'DIKACANGIN',690,1755,100,rot=-4)
s.makeImageSnapshot().save('thumbnail.png',skia.kPNG)
