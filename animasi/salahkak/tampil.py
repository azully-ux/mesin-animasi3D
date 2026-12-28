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
    a=(1.16,1.02,1.0,.98,1.07,.0)
    if sh=='C1':a=(.55,.98,1.0,1.05,1.05,.01)
    if sh[0]=='G' or sh in('E4','H1','H2'):a=(1.14,1.02,1.0,.98,1.07,.0)
    if MTL<=t<TNG and not MTL+.10<t<MTL+.17:k=min(1,(t-MTL)/.05);k*=1-ease((t-MTL-.75)/.8);a=(1.16-.45*k,1.02-.42*k,1.0-.36*k,.98-.20*k,1.07-.05*k,.0)
    return skia.ColorFilters.Matrix(_mat(*a))
def bintang(c,x,y,r,rot,al=1.):
    p=skia.Path()
    for i in range(10):q=r if i%2==0 else r*.46;a=-math.pi/2+i*math.pi/5;(p.lineTo if i else p.moveTo)(q*math.cos(a),q*math.sin(a))
    p.close();c.save();c.translate(x,y);c.rotate(rot);c.drawPath(p,skia.Paint(AntiAlias=True,Color=0x80000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF8A5200,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join));c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFFFC91F,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=6,StrokeJoin=skia.Paint.kRound_Join));c.restore()
TNG=S0['G3']
def ledakan(c,rx,ry,n,p,col,lw=0,ph=0):
    q=skia.Path()
    for i in range(2*n):
        a=math.pi*i/n+ph;r=1 if i%2==0 else p;(q.lineTo if i else q.moveTo)(rx*r*math.cos(a),ry*r*math.sin(a))
    q.close();c.drawPath(q,skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style if lw else skia.Paint.kFill_Style,StrokeWidth=lw,StrokeJoin=skia.Paint.kRound_Join))
def gambarbalon(c,t,b):
    a,e,s,x,y,sz,ar,kuat=b
    if not a-.02<=t<e:return
    v=t-a+.02;k=spring(v);o=ease((t-e+.10)/.10);f=skia.Font(TX2,sz);w=f.measureText(s);rx=w/2+sz*.42;ry=sz*.82;fit=min(1,1010/(2*rx*(1.18 if kuat else 1)));k*=fit
    if kuat:x+=9*math.sin(t*90);y+=7*math.cos(t*77)
    c.saveLayerAlpha(None,int(255*(1-o)));c.save();c.translate(x,y);c.rotate(-4*ar+(3*math.sin(t*7) if not kuat else 0));c.scale(k,k);hk=0xFF15110F;pt=0xFFFFFFFF
    if kuat:
        ledakan(c,rx*1.20,ry*1.75,13,.74,0x60000000,26);ledakan(c,rx*1.20,ry*1.75,13,.74,hk,26);ledakan(c,rx*1.20,ry*1.75,13,.74,0xFFFFD21F)
    else:
        ek=skia.Path();ek.moveTo(ar*rx*.18,ry*.6);ek.quadTo(ar*rx*.50,ry*1.35,ar*rx*.98,ry*1.72);ek.quadTo(ar*rx*.78,ry*1.10,ar*rx*.62,ry*.5);ek.close();o_=skia.Rect.MakeLTRB(-rx,-ry,rx,ry);st=skia.Paint(AntiAlias=True,Color=hk,Style=skia.Paint.kStroke_Style,StrokeWidth=22,StrokeJoin=skia.Paint.kRound_Join)
        c.save();c.translate(0,10);c.drawRoundRect(o_,ry*.85,ry*.85,skia.Paint(AntiAlias=True,Color=0x70000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)));c.restore()
        c.drawRoundRect(o_,ry*.85,ry*.85,st);c.drawPath(ek,st);c.drawRoundRect(o_,ry*.85,ry*.85,P_(pt));c.drawPath(ek,P_(pt))
    c.drawString(s,-w/2,sz*.35,f,P_(0xFFD81E1E if s[:2] in('KA','FR') else 0xFF1450C8));c.restore();c.restore()
AGN=[]   # garis angin: (mulai, lama, arah, y tengah, banyak)
_wk=lambda sh:S0[sh]+WK.get(sh,0)
AGN+=[(_wk('C3'),.85,1,760,7),(_wk('D4')+.02,1.1,1,720,7),(S0['D5']-.1,1.05,1,850,10),(_wk('E2')+.02,1.0,1,760,8),(_wk('E3')+.02,1.0,1,760,8),(_wk('E4')+.02,1.1,1,760,10),(S0['F1']+.46,.6,1,760,6),(S0['F1']+1.16,.6,-1,760,6),(S0['F1']+1.86,.7,1,760,7),(S0['F2']+.4,2.8,1,850,16),(S0['F3']-.1,1.55,1,850,14),(S0['G5']+.34,.8,1,800,7),(S0['G5']+1.34,.9,1,800,7),(S0['H2']+1.45,.8,-1,760,6)]
def garisangin(c,t,a,d,ar,y0,n):
    if not a<=t<a+d:return
    r=np.random.default_rng(int(a*100))
    for i in range(n):
        s0=r.uniform(0,d*.62);q=(t-a-s0)/.42;y=y0+r.uniform(-430,430);L=r.uniform(320,620);b=r.uniform(-60,60);w=r.uniform(5,11);lk=r.random()<.35
        if not 0<q<1:continue
        x=-L*1.1+(1080+L*1.5)*q;p=skia.Path();p.moveTo(x,y);p.cubicTo(x+L*.33,y+b,x+L*.66,y-b,x+L,y+b*.3)
        if lk:p.cubicTo(x+L+90,y+b*.3,x+L+80,y-110,x+L+10,y-86)
        m=skia.PathMeasure(p,False);pt=skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(190*math.sin(math.pi*q))),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap);c.save()
        if ar<0:c.translate(1080,0);c.scale(-1,1)
        c.drawPath(p,pt);c.restore()
KLP={'A1':[(800,860,.15),(880,1010,.45),(760,960,.8),(850,790,1.15)],'A3':[(560,820,.35),(480,1040,.6),(640,930,.85)],'D4':[(760,700,.95),(880,830,1.15),(640,640,1.35)],'Z1':[(800,860,.15),(880,1010,.45),(760,960,.8),(850,790,1.05)],'Z3':[(430,860,.35),(360,1050,.6),(520,960,.85)]}
def bling(c,x,y,v):
    if not 0<v<.5:return
    k=math.sin(math.pi*v/.5);p=skia.Path()
    for i in range(8):a=math.pi*i/4;r=(62 if i%2==0 else 13)*k;(p.lineTo if i else p.moveTo)(x+r*math.sin(a+v),y-r*math.cos(a+v))
    p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Color=0x90FFFFFF,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)));c.drawPath(p,P_(0xFFFFFFFF))
def bawah(c,sh,t,u):   # di bawah teks
    if MUN-.02<=t<MUN2:k=min(1,(t-MUN+.02)/.08);garisvhs(c,t,k);ikonmundur(c,540,330,.8+.2*spring(t-MUN),k)
    q=t-MUN2
    if 0<=q<.16:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(150*(1-ease(q/.16))))))
    def tanya(v,x,y,sz=250):
        if v>0:s=spring(v);c.save();c.translate(x,y);c.rotate(12+7*math.sin(t*6+x));c.scale(s,s);tulis(c,'?',0,80,sz,0xFFFFCE2E,.5,18);c.restore()
    if sh=='D1':tanya(u-.40,860,560,210);tanya(u-.66,215,600,170)
    for x,y,s in KLP.get(sh,()):bling(c,x,y,u-s)
    for a in AGN:garisangin(c,t,*a)
    for b in BL:gambarbalon(c,t,b)
