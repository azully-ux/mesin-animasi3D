"""python3 thumbnail.py : coba/th/TH_0000.png + teks -> thumbnail.png (1080x1920). Render dulu: O=$PWD/coba/th FULL=1 PC=100 SPP=24 TH=4 FR=0 python3 set.py TH 0 0 $PWD/coba/th"""
import skia,sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
_s=open('../salahojol/thumbnail.py').read();exec(compile(_s.split("if __name__")[0],'tn','exec'))
s=skia.Surface(1080,1920);c=s.getCanvas();gambar(c,1.0,0,0,1080,1920)
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[0x80000000,0])))
tulis(c,'SALAH NEPUK',540,310,142,0xFFFFFFFF);tulis(c,'ORANG!',540,535,238,AKSEN,32)
panah(c,(850,1560),(975,1240),(1010,1420));kotak(c,"BUKAN TEMEN",600,1610,92,rot=-5)
s.makeImageSnapshot().save('thumbnail.png',skia.kPNG)
