"""Isi layar HP: grup chat lama. gambar(c,t) menggambar 720x1560 (t = detik di adegan H1)"""
import skia,math
TF_=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');LW,LH=720,1560
import glob as _g
_c=[p for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf') if _g.glob(p)]
TR_=skia.Typeface.MakeFromFile(_c[-1]) if _c else TF_
pk=lambda c:skia.Paint(AntiAlias=True,Color=c)
def rr(c,x,y,w,h,r,col):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),pk(col))
def tl(c,s,x,y,sz,col,tf=None,rata=0):f=skia.Font(tf or TF_,sz);c.drawString(s,x-f.measureText(s)*rata,y,f,pk(col))
ez_=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)));sp_=lambda u:0 if u<=0 else 1-math.exp(-11*u)*math.cos(13*u)
WN=dict(Dika=0xFF2E86DE,Ucup=0xFF8E44AD,Tio=0xFF1E9E57)
def foto(c,x,y,w,h):   # foto sandal di pohon
    p='/home/user/animasi/terakhir/simpan/G3_0036.png';import os
    c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),22,22),True)
    if os.path.exists(p):im=skia.Image.open(p);iw,ih=im.width(),im.height();sw=iw*.80;sh=sw*h/w;c.drawImageRect(im,skia.Rect.MakeXYWH(iw*.12,ih*.42-sh/2,sw,sh),skia.Rect.MakeXYWH(x,y,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    else:rr(c,x,y,w,h,0,0xFF44663A)
    c.restore()
def pesan(c,y,nm,s,jam,v,aku=0,ft=0):   # kembalikan tinggi
    f=skia.Font(TF_,41);w=max(f.measureText(s)+56,250 if not aku else 330);h=(66 if nm else 22)+72+26;h+=330 if ft else 0
    if ft:w=470
    if v<=0:return h+20
    x=LW-26-w if aku else 112;k=.6+.4*sp_(v);c.saveLayerAlpha(None,int(255*ez_(v/.09)));c.save();c.translate(x+(w if aku else 0),y+h);c.scale(k,k);c.translate(-x-(w if aku else 0),-y-h);rr(c,x,y+3,w,h,28,0x22000000);rr(c,x,y,w,h,28,0xFFD9F5CF if aku else 0xFFFFFFFF);yy=y+16
    if nm:tl(c,nm,x+28,y+48,33,WN[nm]);yy=y+60;c.drawCircle(58,y+h-40,38,pk(WN[nm]));tl(c,nm[0],58,y+h-25,42,0xFFFFFFFF,None,.5)
    if ft:foto(c,x+14,y+14,w-28,322);yy=y+340
    tl(c,s,x+28,yy+50,41,0xFF17202A);tl(c,jam,x+w-22,y+h-16,25,0xFF7C8A93,TR_,1);c.restore();c.restore();return h+20
def gambar(c,t,WK,PK):
    c.drawColor(0xFFECE4D9);[c.drawCircle((i*97+j*41)%LW,190+j*88+((i*53)%40),5+(i+j)%4,pk(0x14806A50)) for i in range(8) for j in range(16)]
    ki,c1,c2,c3=WK['kirim'],WK['c1'],WK['c2'],WK['c3'];L=[(ki,'','Skornya masih 4-4.','17.52',1,1),(c1,'Dika','Besok lanjut?','17.52',0,0),(c2,'Ucup','Gua ikut!','17.53',0,0),(c3,'Tio','Balikin sandal bapak gua.','17.53',0,0)]
    Hs=[490,184,184,184];y=1390-0;tot=sum(h*ez_((t-q[0])/.22) for q,h in zip(L,Hs));g=max(0,tot-925)
    y0=300-g if True else 0
    rr(c,LW/2-190,y0-86,380,54,27,0xFFFFFFFF);tl(c,'Lebaran, 3 tahun lalu',LW/2,y0-48,30,0xFF6B7780,None,.5);y=y0+10
    pesan(c,y,'Dika','Maaf lahir batin, ya!','09.12',9);y+=184
    for q,h in zip(L,Hs):pesan(c,y,q[1],q[2],q[3],t-q[0],q[4],q[5]);y+=h*ez_((t-q[0])/.22)
    # sedang mengetik
    for a,b,nm in((c1-1.15,c1-.02,'Dika'),(c2-.95,c2-.02,'Ucup'),(c3-.9,c3-.02,'Tio')):
        if a<t<b:al=ez_((t-a)/.15);rr(c,112,min(y,1300),150,74,34,skia.Color(255,255,255,int(255*al)));[c.drawCircle(152+35*i,min(y,1300)+37-7*max(0,math.sin(t*9-i*.9)),9,pk(skia.Color(130,142,150,int(255*al)))) for i in range(3)]
    rr(c,0,0,LW,176,0,0xFF156D62);tl(c,'17.5'+('2' if t<c2-.3 else '3'),40,50,30,0xFFFFFFFF);rr(c,LW-92,27,48,24,6,0xFFFFFFFF);p=skia.Path();p.moveTo(52,96);p.lineTo(30,118);p.lineTo(52,140);c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=6,StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(118,118,42,pk(0xFFE9B384));c.drawCircle(118,118,23,pk(0xFFFFFFFF));c.drawCircle(118,118,10,pk(0xFF222222));tl(c,'Anak Lapangan',182,112,42,0xFFFFFFFF);tl(c,'Dika, Tio, Ucup, Kamu',182,152,27,0xFFCDE8E2,TR_)
    rr(c,0,1450,LW,110,0,0xFFF4EFE8);rr(c,24,1464,570,78,39,0xFFFFFFFF);s='Skornya masih 4-4.';n=int(max(0,min(1,(t-.12)/(ki-.42)))*len(s)) if t<ki else 0;tl(c,s[:n] if n else 'Ketik pesan',62,1515,36,0xFF17202A if n else 0xFFA5AEB4)
    k=1-.16*math.exp(-((t-ki)/.07)**2);c.drawCircle(655,1503,42*k,pk(0xFF1AA38C));p=skia.Path();p.moveTo(638,1484);p.lineTo(680,1503);p.lineTo(638,1522);p.lineTo(645,1503);p.close();c.drawPath(p,pk(0xFFFFFFFF))
if __name__=='__main__':
    import json;WK=json.load(open('/home/user/animasi/terakhir/waktu.json'));s=skia.Surface(LW*5,LH);c=s.getCanvas()
    for i,t in enumerate((.8,2.0,WK['c1']+.5,WK['c2']+.5,WK['c3']+1)):c.save();c.translate(LW*i,0);c.clipRect(skia.Rect.MakeWH(LW,LH));gambar(c,t,WK,None);c.restore()
    s.makeImageSnapshot().save('/tmp/claude-0/s/695883204799/scratchpad/layar.png')
