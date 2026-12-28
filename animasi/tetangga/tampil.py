# ---------- lapisan di atas gambar ----------
TX2=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')

P_=lambda col:skia.Paint(AntiAlias=True,Color=col)

def kotak(c,x,y,w,h,r,col):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),P_(col))

def tulis(c,s,x,y,sz,col=0xFFFFFFFF,rata=0,garis=0,al=1.):
    pot=re.split('([🗿😂😊😅😀👌👍⚠\ufe0f]+)',s);f=skia.Font(TX2,sz);e=skia.Font(TE,sz*.9);L=[(q,e if q[:1] in '🗿😂😊😅😀👌👍⚠' else f) for q in pot if q];w=sum(k.measureText(q) for q,k in L);x-=w*rata;al<1 and c.saveLayerAlpha(None,int(255*max(0,al)))
    for q,k in L:
        if garis and k is f:c.drawString(q,x,y+4,k,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=garis));c.drawString(q,x,y,k,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join))
        c.drawString(q,x,y,k,P_(col));x+=k.measureText(q)
    al<1 and c.restore();return w

muncul=lambda t,a,b,q=.12:ease((t-a)/q)*(1-ease((t-b+.18)/.18))

def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
def warna(sh,t):
    a=(1.10,1.0,1.0,1.0,1.05,.010)
    if DIAM[0][0]<=t<DIAM[0][1]:q=ease((t-DIAM[0][0])/.12)*(1-ease((t-DIAM[0][1]+.3)/.3));a=tuple(x+(y-x)*q for x,y in zip(a,(.72,.96,1.0,1.04,1.06,.008)))
    return skia.ColorFilters.Matrix(_mat(*a))
def kilat(c,x,y,r,rot,al):   # bintang kilau
    p=skia.Path();[(p.moveTo if i==0 else p.lineTo)(x+(r if i%2==0 else r*.13)*math.cos(rot+i*math.pi/4),y+(r if i%2==0 else r*.13)*math.sin(rot+i*math.pi/4)) for i in range(8)];p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(150*al)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)));c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(255*al))))
def lencana(c,nm,n,x,y,v,col):
    if v<=0:return
    s=spring(v);c.save();c.translate(x,y);c.scale(s,s);kotak(c,-200,-110,400,226,44,0x60000000);kotak(c,-200,-118,400,226,44,0xFFFDFDFD);tulis(c,nm,0,-48,54,0xFF4A5160,.5);tulis(c,n,0,82,140,col,.5);c.restore()
def bawah(c,sh,t,u):
    if sh in('A2','A4','A5'):   # aura anak emas
        k=ease(u/.25)*.9;c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kScreen,Shader=skia.GradientShader.MakeRadial((540,120),1250,[skia.Color(255,236,170,int(105*k)),skia.Color(255,225,150,int(30*k)),0],[0,.5,1])))
        c.save();c.translate(540,-120)
        for i in range(7):p=skia.Path();a=math.radians(90+(i-3)*17+3*math.sin(t*.9+i));p.moveTo(0,0);p.lineTo(2200*math.cos(a-.035),2200*math.sin(a-.035));p.lineTo(2200*math.cos(a+.035),2200*math.sin(a+.035));p.close();c.drawPath(p,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kScreen,Color=skia.Color(255,238,185,int((20+8*math.sin(t*2+i*2))*k)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18)))
        c.restore()
    if sh=='A5':
        v=u-.35
        if 0<v<.75:kilat(c,GIGI[0],GIGI[1],130*math.sin(math.pi*min(1,v/.75)),v*1.6,1)
        v=t-NMR
        if v>0:c.save();c.translate(540,300);s_=spring(v);c.scale(s_,s_);tulis(c,'RIO',0,0,210,AKSEN,.5,20);tulis(c,'Anak tetangga',0,92,78,0xFFFFFFFF,.5,11);c.restore()
    if sh in('B1','B1b'):lencana(c,'KAMU','80',290,300,t-NL-WK['N3']-mulai('N3','delapan'),0xFFE5383B);lencana(c,'RIO','95',790,300,t-NL2+.02,0xFF1E9BE8)
    if sh=='D1':
        v=t-GUB
        if 0<=v<.25:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(120*(1-ease(v/.25))))))
    if sh!='G1':return
    v=t-KOMEN;c.save();c.translate(540,300);k=.85+.15*spring(v)+.012*math.sin(t*6);c.scale(k,k);tulis(c,'Siapa RIO',0,0,150,0xFFFFFFFF,.5,17,ease(v/.12));tulis(c,'di hidup lu?',0,140,150,AKSEN,.5,17,ease(v/.12));c.restore()
    v=t-SUB
    if v>0:kl=.55;on=v>kl;sc=spring(v)*(1-.10*math.exp(-((v-kl)/.06)**2));c.save();c.translate(540,1640);c.scale(sc,sc);kotak(c,-270,-58,540,132,66,0x70000000);kotak(c,-270,-66,540,132,66,0xFF3A3F47 if on else 0xFFE5152B);tulis(c,'SUBSCRIBED' if on else 'SUBSCRIBE',0,22,64,0xFFFFFFFF,.5);c.restore()
GIGI=(600,760)
