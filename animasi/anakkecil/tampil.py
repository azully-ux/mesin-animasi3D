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
def nama(c,x,y,a,b,v,col):
    if v<=0:return
    s=spring(v);c.save();c.translate(x,y);c.scale(s,s);tulis(c,a,0,0,104,col,.5,17);tulis(c,b,0,66,50,0xFFFFFFFF,.5,11);c.restore()
def bawah(c,sh,t,u):
    if sh=='A3':nama(c,690,470,'BU RINI','Tetangga sebelah',t-NL-WK['N3']-mulai('N3','rini'),AKSEN);nama(c,300,850,'DODO','5 tahun',t-NL-WK['N3']-mulai('N3','dodo'),AKSEN)
    if sh in('B3','C3','D5'):   # hitungan alasan yang sama
        n=('B3','C3','D5').index(sh);v=t-CT[n]
        if v>0:s_=spring(v)*(1+.12*n);c.save();c.translate(540,330);c.rotate(-5+5*n);c.scale(s_,s_);tulis(c,f'{n+1}x',0,0,190,AKSEN if n<2 else 0xFFFF4B3E,.5,22);c.restore()
    if sh in('E1','D4'):   # panas
        k=ease(u/.5)*(1 if sh=='E1' else .6);c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply,Shader=skia.GradientShader.MakeRadial((540,820),1200,[skia.Color(255,int(255-70*k),int(255-85*k)),skia.Color(255,int(255-150*k),int(255-160*k))],[.1,1])))
        if sh=='E1':
            for s in(-1,1):
                for i in range(7):q=(u*1.7+i/7)%1;c.drawCircle(UAP[0]+s*(UAP[2]+230*q),UAP[1]-90*q+14*math.sin(i*3+u*9),16+46*q,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(130*(1-q)*k)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    if sh=='I3':
        for i in range(6):
            q=(u*.8+i*.17)%1;kilat(c,(230,860,330,800,180,900)[i],(520,480,900,860,700,690)[i],70*math.sin(math.pi*q),q*1.5+i,.8)
    if sh!='J1':return
    v=t-KOMEN;c.save();c.translate(540,270);k=.85+.15*spring(v)+.012*math.sin(t*6);c.scale(k,k);tulis(c,'Barang lu apa yang',0,0,92,0xFFFFFFFF,.5,17,ease(v/.12));tulis(c,'PERNAH DIRUSAK?',0,115,112,AKSEN,.5,18,ease(v/.12));c.restore()
    v=t-SUB
    if v>0:kl=.55;on=v>kl;sc=spring(v)*(1-.10*math.exp(-((v-kl)/.06)**2));c.save();c.translate(540,1640);c.scale(sc,sc);kotak(c,-270,-58,540,132,66,0x70000000);kotak(c,-270,-66,540,132,66,0xFF3A3F47 if on else 0xFFE5152B);tulis(c,'SUBSCRIBED' if on else 'SUBSCRIBE',0,22,64,0xFFFFFFFF,.5);c.restore()
UAP=(540,760,120)
