"""python3 thumbnail.py : thumb_dasar.png + teks -> thumbnail.png (1080x1920). Gambar dasar: FR=0 FULL=1 PC=100 SPP=40 TH=4 O=$PWD/coba python3 set.py T1 0 0 $PWD/coba"""
import skia,sys
sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH
_s=open('../salahojol/thumbnail.py').read().replace('coba/th/TH_0000.png','thumb_dasar.png').replace('M(1.22,1.10)','M(1.12,1.04)');exec(compile(_s.split("if __name__")[0],'tn','exec'))
s=skia.Surface(1080,1920);c=s.getCanvas();gambar(c,1.0,0,0,1080,1920)
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[0x50000000,0])))
tulis(c,'KASIR DIPANGGIL',540,290,114,PUTIH,30);tulis(c,'"MAH"?!',540,515,212,AKSEN,40)
kotak(c,'BUKAN MAMAH KAMU',540,1775,78,rot=-3)
s.makeImageSnapshot().save('thumbnail.png',skia.kPNG)
