"""Thumbnail Herlambang: 4 part (9:16) + video lengkap (16:9). Dasar: gambar render di herlambang/simpan & akhir/"""
import sys;sys.path.insert(0,'/home/user/animasi/tidur')
import skia;from thumbteks import buat,TF,MM;from gaya import AKSEN,PUTIH
A='/home/user/animasi/herlambang/simpan/';B='/home/user/animasi/herlambang2/akhir/'
import numpy as np;from PIL import Image
a=np.asarray(Image.open(A+'D3_0040.png').convert('RGB').resize((1080,1920),3));Image.fromarray(np.concatenate([np.repeat(a[:6].mean(0,keepdims=True),130,0),a[:-130]]).astype('uint8')).save('tn/d1.png')   # turunin gambar biar muka nggak ketutup teks
a=np.asarray(Image.open(B+'S6_0040.png').convert('RGB')).copy();y0,y1=235,345;q=a[y0:y1];m=q.min(2)>95;m=np.array([[m[max(0,i-3):i+4,max(0,j-3):j+4].any() for j in range(1080)] for i in range(y1-y0)]);m[:,:135]=0;m[:,860:]=0;q[m]=np.median(q[(q.min(2)<60)&(q[...,2]>100)],0);Image.fromarray(a).save('tn/d3.png')   # hapus tulisan papan
buat('tn/d1.png','tn/1.png','MAKAN INI,','JUJUR 1 JAM!',z=1.05,oy=0,pil='PART 1',pily=1700,pilx=40)
buat(B+'M8_0060.png','tn/2.png','ISTRINYA','KECEPLOSAN!',z=1.04,oy=0,pil='PART 2',pily=1700,pilx=40)
buat('tn/d3.png','tn/3.png','TOPI INI','PUNYA SIAPA?',z=1.3,oy=-300,pil='PART 3',pily=1700,pilx=40)
buat(B+'V23_0045.png','tn/4.png','NGGAK ADA','YANG BERANI!',z=1.25,ox=-10,oy=-340,pil='PART 4 · TAMAT',pily=1700,pilx=40)
W,H=1280,720;S=skia.Surface(W,H);c=S.getCanvas();SM=skia.SamplingOptions(skia.CubicResampler.CatmullRom());P=skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM))
def panel(f,x,w,y0,titik):   # potong persegi panjang dari gambar tegak
    im=skia.Image.open(f);k=im.width()/1080;p=skia.Path();[p.moveTo(*titik[0])]+[p.lineTo(*q) for q in titik[1:]];p.close();c.save();c.clipPath(p,True);c.drawImageRect(im,skia.Rect.MakeXYWH(0,y0*k,1080*k,1080*k*H/w),skia.Rect.MakeXYWH(x,0,w,H),SM,P);c.restore()
panel(A+'A2_0085.png',-60,740,470,[(0,0),(680,0),(600,720),(0,720)]);panel(B+'V23_0045.png',560,760,640,[(680,0),(1280,0),(1280,720),(600,720)])
c.drawLine(680,0,600,720,skia.Paint(AntiAlias=True,Color=PUTIH,StrokeWidth=10));c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,720),(0,430)],[0xB0000010,0])))
def tx(t,x,y,sz,col):
    f=skia.Font(TF,sz);w=f.measureText(t)
    for q in(skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=24,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,x-w/2,y,f,q)
tx('DULU',300,560,92,PUTIH);tx('DIINJEK',300,665,118,PUTIH);tx('SEKARANG',940,560,92,AKSEN);tx('DITAKUTIN',940,665,112,AKSEN);S.makeImageSnapshot().save('tn/5.png',skia.kPNG)
