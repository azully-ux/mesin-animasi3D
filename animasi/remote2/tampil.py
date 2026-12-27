# ---------- lapisan di atas gambar ----------
TX2=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
KOM=[('@leanschannel1773','C lari aja soalnya…'),('@Dantas-z8r','C bg…'),('@hafiz_fens_roblox','C bang lari keluar plis'),('@MaulanaSukry','C lari keluar bg biar selamet 🗿'),('@ainur-jr7zn','C bg gampang banget bang 😂😂😂'),('@fishingae','Kayak nya c deh'),
 ('@BundaYatik','C BG lariiiii'),('@NanaPriatna-vk3yk','c. lari'),('@SriKani-z9z','C lari aja'),('@syepriandi6200','Lari aja'),('@YustinaNurhawindy','C aku c'),('@Rava-z2w5b','Ya larilah'),('@elsa-y5m7t','iya lari keluar lari aja…')]
WRN=[0xFFE8453C,0xFF2FA86A,0xFF3E7BFA,0xFFF29A1F,0xFF9A55E0,0xFF14A6B8,0xFFE0529C]
P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
def kotak(c,x,y,w,h,r,col):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),P_(col))
def tulis(c,s,x,y,sz,col=0xFFFFFFFF,rata=0,garis=0,al=1.):
    pot=re.split('([🗿😂]+)',s);f=skia.Font(TX2,sz);e=skia.Font(TE,sz*.9);L=[(q,e if q[:1] in '🗿😂' else f) for q in pot if q];w=sum(k.measureText(q) for q,k in L);x-=w*rata;al<1 and c.saveLayerAlpha(None,int(255*max(0,al)))
    for q,k in L:
        if garis and k is f:c.drawString(q,x,y+4,k,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=garis));c.drawString(q,x,y,k,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join))
        c.drawString(q,x,y,k,P_(col));x+=k.measureText(q)
    al<1 and c.restore();return w
def kartukom(c,i,x,y,s,al=1.,rot=0):   # satu komentar; x,y tengah
    nm,tx=KOM[i];c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);al<1 and c.saveLayerAlpha(None,int(255*al));W_,H_=960,168;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W_/2,-H_/2+8,W_,H_),40,40),skia.Paint(AntiAlias=True,Color=0x70000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)));kotak(c,-W_/2,-H_/2,W_,H_,40,0xFFFDFDFD)
    c.drawCircle(-W_/2+86,0,54,P_(WRN[i%7]));tulis(c,nm[1].upper(),-W_/2+86,22,62,0xFFFFFFFF,.5);f=skia.Font(TX2,54);k=min(1,(W_-190)/f.measureText(nm));tulis(c,nm,-W_/2+164,-12,54*k,0xFF10131A);f=skia.Font(TX2,44);k=min(1,(W_-190)/(f.measureText(re.sub('[🗿😂]','M',tx))));tulis(c,tx,-W_/2+164,54,44*k,0xFF4A5160);al<1 and c.restore();c.restore()
_kc={}
def gkom(i):   # kartu digambar sekali saja
    if i not in _kc:s=skia.Surface(1040,240);k=s.getCanvas();k.clear(0);kartukom(k,i,520,110,1.);_kc[i]=s.makeImageSnapshot()
    return _kc[i]
def komentar(c,t):
    if t>=LARI+.40:return
    n=sum(t>=q for q in KM);bl=max(0,t-LARI)
    for i in range(n):
        v=t-KM[i];sp=spring(v);gs=sum(ease((t-KM[j])/.16) for j in range(7,13) if j>i)   # daftar bergeser ke atas saat yang baru masuk
        y=250+172*min(i,99)-172*max(0,sum(ease((t-KM[j])/.14) for j in range(7,13)));x=540;s=.55+.45*sp;al=ease(v/.07);rot=(1.6 if i%2 else -1.6)*(1-.55*min(1,v*3))
        if bl>0:   # meledak
            q=bl/.40;a=i*2.4;x+=1500*math.cos(a)*q**1.1;y+=1500*math.sin(a)*q**1.1;rot+=260*q*(1 if i%2 else -1);s*=1+.5*q;al*=1-ease((q-.55)/.45)
        if y<-120 or y>2040:continue
        c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p=skia.Paint();p.setAlphaf(min(1,max(0,al)));c.drawImage(gkom(i),-520,-110,skia.SamplingOptions(skia.CubicResampler.Mitchell()),p);c.restore()
def ikon(c,nm,x,y,s,al):
    c.saveLayerAlpha(None,int(255*max(0,min(1,al))));c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,0,80,P_(0xC815110F));w=P_(0xFFFFFFFF)
    if nm=='jeda':[kotak(c,a,-36,22,72,5,0xFFFFFFFF) for a in(-32,10)]
    elif nm=='main':p=skia.Path();p.moveTo(-24,-38);p.lineTo(40,0);p.lineTo(-24,38);p.close();c.drawPath(p,w)
    else:
        for a in(-38,4):p=skia.Path();p.moveTo(-a,-34);p.lineTo(-(a+40),0);p.lineTo(-a,34);p.close();c.drawPath(p,w)
    c.restore();c.restore()
def garisvhs(c,t,k):
    r=np.random.default_rng(int(t*30))
    for i in range(int(16*k)):y=r.uniform(0,1920);c.drawRect(skia.Rect.MakeXYWH(r.uniform(-300,500),y,r.uniform(300,1200),r.uniform(2,9)),skia.Paint(Color=skia.Color(255,255,255,int(r.uniform(20,95)*k))))
    y=(t*2600)%2300-200;c.drawRect(skia.Rect.MakeXYWH(0,y,1080,90),skia.Paint(Color=skia.Color(255,255,255,int(28*k))))
muncul=lambda t,a,b,q=.12:ease((t-a)/q)*(1-ease((t-b+.18)/.18))
def penanda(c,t,a,b,atas,bawah,col,y=250):
    if a<=t<b:k=muncul(t,a,b,.14);s=.85+.15*spring(t-a);c.save();c.translate(540,y);c.scale(s,s);tulis(c,atas,0,0,62,col,.5,9,k);tulis(c,bawah,0,122,128,0xFFFFFFFF,.5,13,k);c.restore()
def _mat(s,r,g,b,k,o):
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return M+[0,0,0,1,0]
def warna(sh,t):
    a=(1.12,1.0,1.0,1.0,1.06,.012)
    if BEKU<=t<BEKU2 and not KIL<=t<KIL2:q=ease((t-BEKU)/.12)*(1-ease((t-BEKU2)/.1));b=(.80,.95,1.0,1.08,1.07,.012);a=tuple(x+(y-x)*q for x,y in zip(a,b))
    if sh in('C2','C3'):a=(.95,1.08,1.0,.86,1.02,.012)
    if KN0<=t<KN1 or KN2<=t<KN3:a=(.45,.98,1.0,1.06,1.05,.0)
    return skia.ColorFilters.Matrix(_mat(*a))
BLM=skia.ColorFilters.Matrix([1.9,0,0,0,-1.12,0,1.9,0,0,-1.12,0,0,2.1,0,-1.12,0,0,0,1,0])
def bawah(c,sh,t,u):   # di bawah teks
    if sh=='A0':c.drawPaint(skia.Paint(Color=skia.Color(6,8,16,int(110*(1-ease((t-LARI)/.3))))))
    q=t-BEKU
    if 0<=q<.30:c.drawPaint(skia.Paint(Color=skia.Color(190,225,255,int(210*(1-ease(q/.30))))))
    for a in(KN0,KN2,S0['A3c']):
        q=t-a
        if 0<=q<.18:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(220*(1-ease(q/.18))))))
    if BEKU<=t<BEKU+1.25:ikon(c,'jeda',540,330,.7+.3*spring(t-BEKU),muncul(t,BEKU,BEKU+1.25))
    if BEKU2-.05<=t<BEKU2+.9:ikon(c,'main',540,330,.7+.3*spring(t-BEKU2+.05),muncul(t,BEKU2-.05,BEKU2+.9))
    for a in(KIL,KIL2):
        if a-.12<=t<a+.40:k=muncul(t,a-.12,a+.40,.06);garisvhs(c,t,k);ikon(c,'mundur',540,330,.8+.2*spring(t-a+.12),k)
    penanda(c,t,KN0+.05,KN1,'BESOK','09.00',0xFF9FD0FF);penanda(c,t,S0['A3d']+.05,S0['A3d']+LN['A3d'],'SEKARANG','18.55',0xFFFFCE2E);penanda(c,t,KIL+.30,KIL+LN['C2'],'TADI SORE','',0xFFFFCE2E,300);penanda(c,t,KN2+.05,KN3,'BESOK','09.00',0xFF9FD0FF);penanda(c,t,S0['E4']+.05,S0['E5']+LN['E5'],'SEKARANG','18.59',0xFFFFCE2E)
    if sh!='F1':return
    c.drawPaint(skia.Paint(Color=skia.Color(6,8,14,int(150*ease(u/.3)))))
    for i,(h,a1,a2,col,g) in enumerate((('A','Tarik Mamah','keluar',0xFF2FA8FF,'PA'),('B','Teriak: jangan','masak, Mah!',0xFFFFB020,'PB'),('C','Kabur lagi','',0xFFFF4D5E,'PC'))):
        v=t-PIL[i]
        if v<=0:continue
        sp=spring(v);fk=1 if (i==2 or t<PIL[i+1]) and t<KOMEN else 0;dn=.018*max(0,math.sin((t-KOMEN)*7-i*1.1)) if t>KOMEN else .02*fk;k_=.9+.1*sp+dn;y=452+296*i;c.save();c.translate(540-160*(1-min(1,sp)),y);c.scale(k_,k_);c.saveLayerAlpha(None,int(255*ease(v/.10)));kotak(c,-505,-128,1010,276,46,0x70000000);kotak(c,-505,-138,1010,276,46,0xF215161C)
        im=pilgb(g);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-497,-130,330,260),40,40),True);w=im.width();s=(1.12+.05*math.sin(t*2+i))*330/w;yy={'PA':.40,'PB':.42,'PC':.40}[g]*im.height()*s;c.translate(-332,0);c.scale(s,s);c.drawImage(im,-w/2,-yy/s,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(_mat(1.15,1.04,1.02,1,1.06,.03))));c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-501,-134,1002,268),44,44),skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style,StrokeWidth=9));c.drawCircle(-150,-78,60,P_(0xFF15161C));c.drawCircle(-150,-78,52,P_(col));tulis(c,h,-150,-52,72,0xFFFFFFFF,.5);tulis(c,a1,-82 if 1 else 0,(-8 if a2 else 24)+(-12 if a2 else 0),68 if i!=2 else 84);a2 and tulis(c,a2,-82,66,68);c.restore();c.restore()
    if KOMEN-.1<=t:
        a=ease((t-KOMEN+.1)/.15);c.save();c.translate(540,250);s=.8+.2*spring(t-KOMEN+.1)+.02*math.sin(t*6);c.scale(s,s)
        if t<SUB-.05:tulis(c,'Komen A, B, atau C!',0,0,88,0xFFFFCE2E,.5,12,a*(1-ease((t-SUB+.2)/.15)))
        c.restore()
    v=t-SUB+.05
    if v>0:
        kl=D('N30')*.3+.05;on=v>kl;sc=spring(v)*(1-.10*math.exp(-((v-kl)/.06)**2));c.save();c.translate(540,225);c.scale(sc,sc);kotak(c,-270,-58,540,132,66,0x70000000);kotak(c,-270,-66,540,132,66,0xFF3A3F47 if on else 0xFFE5152B);tulis(c,'SUBSCRIBED' if on else 'SUBSCRIBE',0,22,64,0xFFFFFFFF,.5);c.restore()
    if t>=NM-.05:   # nama yang milih C berjalan di bawah
        a=ease((t-NM+.05)/.2);tulis(c,'Makasih yang udah milih C:',540,1284,42,0xFFFFCE2E,.5,7,a);f=skia.Font(TX2,33);br=[[]]
        for k in KOM:
            if f.measureText('   '.join(br[-1]+[k[0]]))>1000:br.append([])
            br[-1].append(k[0])
        for i,q in enumerate(br):tulis(c,'   '.join(q),540,1332+44*i,33,0xFFFFFFFF,.5,6,a*ease((t-NM-.12*i)/.2))
_pg={}
def pilgb(k):
    if k not in _pg:p=f'{FR}/{k}_0000.png';_pg[k]=load(p) if os.path.exists(p) else load('/home/user/animasi/remote2/foto.png')
    return _pg[k]
