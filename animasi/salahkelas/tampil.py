import sys as _s;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
# ---------- lapisan di atas gambar ----------
TX2=TF
P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
def kotak(c,x,y,w,h,r,col):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),P_(col))
def tulis(c,s,x,y,sz,col=0xFFFFFFFF,rata=0,garis=0,al=1.):
    f=skia.Font(TX2,sz);w=f.measureText(s);x-=w*rata;al<1 and c.saveLayerAlpha(None,int(255*max(0,al)))
    if garis:c.drawString(s,x,y+4,f,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=garis));c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s,x,y,f,P_(col));al<1 and c.restore();return w
def ikonmundur(c,x,y,s,al):
    c.saveLayerAlpha(None,int(255*max(0,min(1,al))));c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,0,80,P_(0xC815110F))
    for a in(-38,4):p=skia.Path();p.moveTo(-a,-34);p.lineTo(-(a+40),0);p.lineTo(-a,34);p.close();c.drawPath(p,P_(0xFFFFFFFF))
    c.restore();c.restore()
def garisvhs(c,t,k):
    r=np.random.default_rng(int(t*30))
    for i in range(int(16*k)):y=r.uniform(0,1920);c.drawRect(skia.Rect.MakeXYWH(r.uniform(-300,500),y,r.uniform(300,1200),r.uniform(2,9)),skia.Paint(Color=skia.Color(255,255,255,int(r.uniform(20,95)*k))))
    y=(t*2600)%2300-200;c.drawRect(skia.Rect.MakeXYWH(0,y,1080,90),skia.Paint(Color=skia.Color(255,255,255,int(28*k))))
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
def warna(sh,t):
    a=(1.12,1.01,1.0,.99,1.03,.0)
    if sh=='C1':a=(.55,.98,1.0,1.05,1.05,.01)
    return skia.ColorFilters.Matrix(_mat(*a))
def bintang(c,x,y,r,rot,al=1.):
    p=skia.Path()
    for i in range(10):q=r if i%2==0 else r*.46;a=-math.pi/2+i*math.pi/5;(p.lineTo if i else p.moveTo)(q*math.cos(a),q*math.sin(a))
    p.close();c.save();c.translate(x,y);c.rotate(rot);c.drawPath(p,skia.Paint(AntiAlias=True,Color=0x80000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF123A5C,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join));c.drawPath(p,skia.Paint(AntiAlias=True,Color=AKSEN,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=6,StrokeJoin=skia.Paint.kRound_Join));c.restore()
def miring(c,x,y,r,s):c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
def bawah(c,sh,t,u):   # di bawah teks
    if MUN-.02<=t<MUN2:k=min(1,(t-MUN+.02)/.08);garisvhs(c,t,k);ikonmundur(c,540,330,.8+.2*spring(t-MUN),k)
    for a,g_,d_ in((MUN2,150,.16),(BSK,235,.30),(TGB,235,.30),(JPR,250,.40),(AKH,200,.30)):
        q=t-a
        if 0<=q<d_:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(g_*(1-ease(q/d_))))))
    if sh=='E6' and u>.10:miring(c,800,430,12+7*math.sin(t*6),spring(u-.10));tulis(c,'?',0,80,250,AKSEN,.5,18);c.restore()
    v=t-BUB
    if 0<v<1.62:   # balon omongan Bu Guru
        o=1-ease((v-1.46)/.14);miring(c,560,400,-2+1.2*math.sin(t*5),spring(v)*(.7+.3*o));o<1 and c.saveLayerAlpha(None,int(255*o));R_=skia.Rect.MakeXYWH(-430,-150,860,290)
        p=skia.Path();p.moveTo(-60,120);p.lineTo(-20,300);p.lineTo(90,120);p.close()
        for e,col in((16,0xFF15110F),(0,0xFFFFFFFF)):
            q=skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=max(1,e*1.3),StrokeJoin=skia.Paint.kRound_Join);c.drawRRect(skia.RRect.MakeRectXY(R_,130,130),q);c.drawPath(p,q)
        c.drawRRect(skia.RRect.MakeRectXY(R_,130,130),P_(0xFFFFFFFF));tulis(c,'Oh iya, maaf.',0,38,122,0xFF10131A,.5);o<1 and c.restore();c.restore()
    if sh=='G1' and t>KAS:   # kartu tagihan
        v=t-KAS;s=spring(v);miring(c,540,300-400*(1-min(1,s)),-2.5+2*math.exp(-3*v)*math.sin(v*35),1);kotak(c,-340,-140,680,290,40,0x60000000);kotak(c,-340,-152,680,290,40,0xFFFFFDF6);kotak(c,-340,-152,680,100,40,0xFFE23A2E);c.drawRect(skia.Rect.MakeXYWH(-340,-100,680,48),P_(0xFFE23A2E));tulis(c,'UANG KAS',0,-80,62,0xFFFFFFFF,.5);tulis(c,'Rp 2.000',0,82,122,0xFF10131A,.5);c.restore()
    if sh=='G3' and t>CAP:   # cap resmi
        v=t-CAP;s=1+1.6*math.exp(-16*v);miring(c,540,345,-9,s);c.saveLayerAlpha(None,int(255*min(1,v/.06)));q=skia.Paint(AntiAlias=True,Color=0xFFD8201C,Style=skia.Paint.kStroke_Style,StrokeWidth=16);kotak(c,-400,-135,800,270,34,0xE6FFFDF6);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-380,-115,760,230),24,24),q);tulis(c,'RESMI 9A',0,56,156,0xFFD8201C,.5);c.restore();c.restore()
