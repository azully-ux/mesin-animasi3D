import skia,math,numpy as np
C=skia.Color;W,H=900,1240;S=skia.Surface(W,H);c=S.getCanvas();TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');A=lambda **k:skia.Paint(AntiAlias=True,**k);tn=C(38,32,26)
KS=lambda c,v:(c.clear(C(226,212,182)),c.drawPaint(skia.Paint(Shader=skia.PerlinNoiseShader.MakeFractalNoise(.010,.012,4,3),BlendMode=skia.BlendMode.kMultiply,Alphaf=.22,ColorFilter=skia.ColorFilters.Matrix([.33,.33,.33,0,.18]*3+[0,0,0,1,0]))))
KS(c,3)
TB=skia.Typeface('Liberation Serif') or TF
def paragraf(x,y,w,z,lh,teks,maks=99):
    f=skia.Font(TB,z);f.setEmbolden(True);br=[];b=''
    for q in teks.split():
        n=(b+' '+q).strip()
        if f.measureText(n)>w:br.append(b);b=q
        else:b=n
    br.append(b)
    for i,l in enumerate(br[:maks]):
        ks=l.split();sp=(w-sum(f.measureText(q) for q in ks))/max(1,len(ks)-1) if i<len(br)-1 else f.measureText(' ');xx=x
        for q in ks:c.drawString(q,xx,y+i*lh,f,A(Color=tn));xx+=f.measureText(q)+sp
    return y+len(br)*lh
def T(t,x,y,z,mid=1):
    f=skia.Font(TF,z);w=f.measureText(t);c.drawString(t,x-(w/2 if mid else 0),y,f,A(Color=tn));return w
T('HARIAN KOTA',W/2,104,74);c.drawRect(skia.Rect.MakeXYWH(50,128,800,4),A(Color=tn));T('MINGGU, 15 JUNI 2003',W/2,166,24);c.drawRect(skia.Rect.MakeXYWH(50,182,800,2),A(Color=tn))
T('RUMAH TERBAKAR,',W/2,278,84);T('SEORANG BAYI SELAMAT',W/2,364,66);T('Ayahnya nekat masuk menembus api',W/2,416,33)
R=skia.Rect.MakeXYWH(110,446,680,430);c.save();c.clipRect(R);c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,446),(0,876)],[C(84,74,62),C(150,134,108)])))
g=lambda v:A(Color=C(v,int(v*.9),int(v*.76)))
import os
if os.path.exists('foto.png'):
    im=skia.Image.open('foto.png');cf=skia.ColorFilters.Matrix([.42*1.02,.50*1.02,.14*1.02,0,.02,.42*.92,.50*.92,.14*.92,0,.015,.42*.76,.50*.76,.14*.76,0,.01,0,0,0,1,0]);c.drawImageRect(im,R,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),A(ColorFilter=cf))
c.restore();c.drawPaint(skia.Paint(Shader=skia.PerlinNoiseShader.MakeTurbulence(.7,.7,1,5),BlendMode=skia.BlendMode.kSoftLight,Alphaf=.4));rng=np.random.default_rng(2)
T('Kedua tangannya mengalami luka bakar.',W/2,916,29)
paragraf(56,958,244,25,29,'Api melahap sebuah rumah pada Sabtu malam (14/6). Seorang bayi terjebak di kamar belakang saat api sudah membesar dan atap mulai runtuh.')
paragraf(328,958,244,25,29,'Warga melarang masuk. Namun sang ayah nekat menerobos api seorang diri dan menahan balok yang jatuh dengan tangan kosong.')
paragraf(600,958,244,25,29,'Bayi itu selamat tanpa luka sedikit pun. “Yang penting anak saya hidup,” kata sang ayah kepada warga di lokasi.')
S.makeImageSnapshot().save('koran.png')
s=skia.Surface(512,512);c=s.getCanvas();c.clear(C(120,190,205))
for y in range(0,512,64):
    for x in range(0,512,64):c.drawCircle(x+32*((y//64)%2)+16,y+32,11,A(Color=C(245,240,225)));
s.makeImageSnapshot().save('selimut.png')

S=skia.Surface(W,H);c=S.getCanvas();KS(c,5);T('EKONOMI',W/2,110,60)
for k in range(3):
    for i in range(48):
        if k==1 and 6<i<22:continue
        c.drawRect(skia.Rect.MakeXYWH(56+k*272,160+i*21,(244 if i%7 else 150)-rng.integers(0,14),7),A(Color=C(70,60,48,200)))
c.drawRect(skia.Rect.MakeXYWH(328,300,244,300),A(Color=C(120,108,88)))
S.makeImageSnapshot().save('belakang.png')
