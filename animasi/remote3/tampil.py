# ---------- lapisan di atas gambar ----------
TX2=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
KOM=[('@amritamahesvari4181','A bang udah paket lengkappppp !!!'),('@candra-anakff','A bang udh follow nama ku candra😅'),('@YaniRoyani-b3l','A tarik mamah keluar aja bang'),('@cicicici-s5m','A bang 😊'),('@MetroPusat-q3t','A bang'),('@MichelleSinggih','A aja bang'),('@ArdilaHasna','A ajaaa bangg'),('@Benggol-j4k','A aja bang!'),('@ttykamal1940','A aja bang'),('@ThereMose-q1x','A kak😊'),('@OchaOcha-f6t','A plesse'),('@BilqisAzzahra-e8g3l','A bangg'),('@CILAElzira','A aja bngg'),('@p-nyamuk','A=tarik mama😊'),('@DikMusa','A lah'),('@mymelodi-k3m','a bang harusnya b sama c bahaya ⚠️'),('@ahmadsihabudin8214','A bang'),('@AgustianSaputra-f2c','A b'),('@ahmadpardiansyah9254','A tarik mamah keluar'),('@AbijafarSidiq','A bang'),('@anitaanita9171','A'),('@afdhil-2tj','A=tarik mamah biar mamah aman'),('@randompeople-s4t','A tarik mama'),('@NewiPerda','Aaaa bang'),('@AiraOn-r5g','A kak😊😊'),('@Jaisidodo','A'),('@AzkiaZeline-u7d','A'),('@anissulistyani7630', 'A tarik mamah keluar👌👍'),('@Faiz-v6k5m', 'A'),('@LutfyAdam7', 'A'),('@andikwaskito3254', 'Aku pilih Aa gara-garanya lebih selamat'),('@urangpanjalu3124', 'A.tarik mamah'),('@Melindajulia-e9q', 'a'),('@SuryatiYati-u6b', 'A'),('@PauziahHariani', 'A.tarik mamah keluar'),('@gataleiluvrita', 'aku pilih a'),('@PakBandiman-wb6qq', 'A kasian'),('@indraandisusanto3977', 'Aaaaaaaa aja'),('@AdamBadar-k5u', 'A. TARIK MAMAH KELUAR BANGGGGGGG.'),('@jatmikoiko7690', 'A bng'),('@MalaMala-wz9vd', 'A'),('@kinzzja', 'A dah pakleng'),('@rahamanomar812', 'A'),('@sintasinta2462', 'A bang'),('@YTTA-s3z1n', 'A. Bang'),('@Arbian-q2q', 'A. Bang'),('@EkaSulis-f2x', 'A aja bang soalnya kalo lari sendiri mamahnya udah nga ada deh'),('@alwaysyoneguys', 'A sih kata ku 😀'),('@MulYati-p7e', 'A saya milih A bng'),('@gogoping-the-gogo', 'A dong'),('@MartaleniMarta', 'A bang udah paket lengkap'),('@Pojok-w9j', 'A dong'),('@habibakrom5701', 'A'),('@revelanmiryard8552', 'A bangg'),('@gudangreceh1', 'A. Tarik mamah keluar'),('@rara_57081', 'A:tarik mamah keluar'),('@YumaNingsih-u1y', 'Aku pilih a'),('@AdzraIzzatunnisya', 'A bg'),('@resmanamuhamad', 'A. Ako'),('@dikaXverity', 'a'),('@BambangSutejo-o3e', 'A'),('@AfyAfy-k7t', 'A'),('@adeliapuspita8468', 'A'),('@Zahra-x9m8o', 'A banggg'),('@IraWati-b7j1n', 'A')]
WRN=[0xFFE8453C,0xFF2FA86A,0xFF3E7BFA,0xFFF29A1F,0xFF9A55E0,0xFF14A6B8,0xFFE0529C]
P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
def kotak(c,x,y,w,h,r,col):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),P_(col))
def tulis(c,s,x,y,sz,col=0xFFFFFFFF,rata=0,garis=0,al=1.):
    pot=re.split('([🗿😂😊😅😀👌👍⚠\ufe0f]+)',s);f=skia.Font(TX2,sz);e=skia.Font(TE,sz*.9);L=[(q,e if q[:1] in '🗿😂😊😅😀👌👍⚠' else f) for q in pot if q];w=sum(k.measureText(q) for q,k in L);x-=w*rata;al<1 and c.saveLayerAlpha(None,int(255*max(0,al)))
    for q,k in L:
        if garis and k is f:c.drawString(q,x,y+4,k,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=garis));c.drawString(q,x,y,k,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join))
        c.drawString(q,x,y,k,P_(col));x+=k.measureText(q)
    al<1 and c.restore();return w
def kartukom(c,i,x,y,s,al=1.,rot=0):   # satu komentar; x,y tengah
    nm,tx=KOM[i];c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);al<1 and c.saveLayerAlpha(None,int(255*al));W_,H_=960,168;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W_/2,-H_/2+8,W_,H_),40,40),skia.Paint(AntiAlias=True,Color=0x70000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)));kotak(c,-W_/2,-H_/2,W_,H_,40,0xFFFDFDFD)
    c.drawCircle(-W_/2+86,0,54,P_(WRN[i%7]));tulis(c,nm[1].upper(),-W_/2+86,22,62,0xFFFFFFFF,.5);f=skia.Font(TX2,54);k=min(1,(W_-190)/f.measureText(nm));tulis(c,nm,-W_/2+164,-12,54*k,0xFF10131A);f=skia.Font(TX2,44);k=min(1,(W_-190)/(f.measureText(re.sub('[🗿😂😊😅😀👌👍⚠]','M',tx))));tulis(c,tx,-W_/2+164,54,44*k,0xFF4A5160);al<1 and c.restore();c.restore()
_kc={}
def gkom(i):   # kartu digambar sekali saja
    if i not in _kc:s=skia.Surface(1040,240);k=s.getCanvas();k.clear(0);kartukom(k,i,520,110,1.);_kc[i]=s.makeImageSnapshot()
    return _kc[i]
_kk={}
def kkecil(i):   # kartu kecil dua kolom
    if i not in _kk:
        nm,tx=KOM[i];S_=skia.Surface(1040,200);c=S_.getCanvas();c.clear(0);c.scale(2,2);kotak(c,6,6,508,86,24,0xFFFDFDFD);c.drawCircle(50,49,29,P_(WRN[i%7]));tulis(c,nm[1].upper(),50,61,34,0xFFFFFFFF,.5);f=skia.Font(TX2,33);tulis(c,nm,90,44,33*min(1,410/f.measureText(nm)),0xFF10131A);f=skia.Font(TX2,26);k=lambda q:f.measureText(re.sub('[🗿😂😊😅😀👌👍⚠]','M',q))
        if k(tx)>410:
            while k(tx+'…')>410:tx=tx[:-1].rstrip()
            tx+='…'
        tulis(c,tx,90,78,26,0xFF4A5160);_kk[i]=S_.makeImageSnapshot()
    return _kk[i]
def komentar(c,t):
    if t>=LARI+.40:return
    bl=max(0,t-LARI);n=len(KOM);BR=94;Y0,Y1=452,1430;brs=math.ceil((n-2)/2);jml=brs*BR-(Y1-Y0)+14;gul=jml*min(1,max(0,(t-GL0)/(LARI-.45-GL0)))
    for i in range(n):
        v=t-KM[i]
        if v<=0:continue
        sp=spring(v);al=ease(v/.07);s=.55+.45*sp
        if i<2:x,y=540,196+172*i;rot=(1.6 if i%2 else -1.6)*(1-.55*min(1,v*3));im,hw,hh=gkom(i),520,110
        else:
            j=i-2;x=(277 if j%2==0 else 803) if not(j==n-3 and j%2==0) else 540;y=Y0+47+BR*(j//2)-gul;rot=0;im,hw,hh=kkecil(i),260,50
            al*=ease((y-Y0-6)/36)*ease((Y1+30-y)/50)
        if bl>0:   # meledak
            q=bl/.40;a=i*2.4;x+=1500*math.cos(a)*q**1.1;y+=1500*math.sin(a)*q**1.1;rot+=260*q*(1 if i%2 else -1);s*=1+.5*q;al*=1-ease((q-.55)/.45)
        if al<=.01:continue
        c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p=skia.Paint();p.setAlphaf(min(1,max(0,al)));c.drawImageRect(im,skia.Rect.MakeLTRB(-hw,-hh,hw,hw*0+im.height()*2*hw/im.width()-hh),skia.SamplingOptions(skia.CubicResampler.Mitchell()),p);c.restore()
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
    if BEKU<=t<BEKU2 and sh!='B6':q=ease((t-BEKU)/.12)*(1-ease((t-BEKU2)/.1));b=(.90,.96,1.0,1.06,1.07,.012);a=tuple(x+(y-x)*q for x,y in zip(a,b))
    if sh in('E4','E5'):a=(1.14,.98,1.0,1.04,1.06,.010)
    if sh=='B6':a=(.75,.98,1.0,1.05,1.05,.0)
    return skia.ColorFilters.Matrix(_mat(*a))
BLM=skia.ColorFilters.Matrix([1.9,0,0,0,-1.12,0,1.9,0,0,-1.12,0,0,2.1,0,-1.12,0,0,0,1,0])
def sisa(t):return float(np.interp(t,[HIT,CD[0],CD[1],CD[2],BEKU2],[10,3,2,1,0]))
def baterai(c,t):   # hitung mundur baterai remote Mamah
    if not HIT<=t<BEKU2+.25:return
    v=t-HIT;s_=sisa(t);nn=max(0,math.ceil(s_-1e-3));fr=s_-math.floor(s_) if s_%1 else 1;k=ease(v/.12)*(1-ease((t-BEKU2)/.25));mr=nn<=3;col=0xFFFF3B30 if mr else 0xFFFFCE2E;c.save();c.translate(540,235);b_=1+(.16 if mr else .07)*max(0,fr-.75)*4*(nn>0);c.scale((.8+.2*spring(v))*b_,(.8+.2*spring(v))*b_);c.saveLayerAlpha(None,int(255*k))
    kotak(c,-250,-88,500,176,50,0xC815110F);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-214,-52,190,104),20,20),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=9));kotak(c,-18,-22,13,44,5,0xFFFFFFFF);w=166*s_/10;w>4 and kotak(c,-202,-40,w,80,11,col);tulis(c,str(nn),105,50,140,col,.5,9);c.restore();c.restore()
def aman(c,t,a,b,y):
    if a<=t<b:k=muncul(t,a,b,.2);c.saveLayerAlpha(None,int(255*k));kotak(c,70,y,940,136,34,0xD8FFFFFF);kotak(c,70,y,18,136,9,0xFFE5152B);tulis(c,'Kalau nyium bau gas, langsung keluar',548,y+56,42,0xFF15161C,.5);tulis(c,'dan panggil orang dewasa ya!',548,y+108,42,0xFFE5152B,.5);c.restore()
def bawah(c,sh,t,u):   # di bawah teks
    if sh=='A0':c.drawPaint(skia.Paint(Color=skia.Color(6,8,16,int(110*(1-ease((t-LARI)/.3))))))
    q=t-BEKU
    if 0<=q<.30:c.drawPaint(skia.Paint(Color=skia.Color(190,225,255,int(210*(1-ease(q/.30))))))
    q=t-BEKU2
    if 0<=q<.22:c.drawPaint(skia.Paint(Color=skia.Color(255,235,200,int(190*(1-ease(q/.22))))))
    q=t-S0['E5']-WK['E5']
    if -.10<=q<1.1:   # cahaya meletus: kilat + cincin
        c.drawPaint(skia.Paint(Color=skia.Color(200,228,255,int(235*(ease((q+.10)/.10) if q<0 else math.exp(-4.5*q))))))
        for d,w_,co in((0,16,(150,205,255)),(.12,9,(255,215,140))):
            v=q-d
            if 0<v<.9:c.drawCircle(540,520,60+1150*(1-math.exp(-3.2*v)),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w_*(1-v/.9)+1,Color=skia.Color(*co,int(200*(1-ease(v/.9)))),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5)))
    for a in(KIL,KIL2):
        q=t-a
        if 0<=q<.18:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(220*(1-ease(q/.18))))))
    if BEKU<=t<BEKU+1.25:ikon(c,'jeda',540,330,.7+.3*spring(t-BEKU),muncul(t,BEKU,BEKU+1.25))
    if BEKU2+.02<=t<BEKU2+.9:ikon(c,'main',540,620,.7+.3*spring(t-BEKU2-.02),muncul(t,BEKU2+.02,BEKU2+.9))
    if KIL2-.12<=t<KIL2+.40:k=muncul(t,KIL2-.12,KIL2+.40,.06);garisvhs(c,t,k);ikon(c,'mundur',540,330,.8+.2*spring(t-KIL2+.12),k)
    if KIL-.12<=t<KIL+.30:garisvhs(c,t,muncul(t,KIL-.12,KIL+.30,.06))
    penanda(c,t,S0['A1']+.02,S0['A2'],'SATU MENIT LAGI','18.59',0xFFFF6A5E);penanda(c,t,KIL+.05,KIL2-.14,'BESOK','09.00',0xFF9FD0FF);penanda(c,t,S0['E0']+.25,S0['E1'],'TEPAT','19.00',0xFFFFCE2E);penanda(c,t,S0['F1']+.05,S0['F1b']+LN['F1b'],'BESOKNYA','09.00',0xFFFFCE2E)
    baterai(c,t);aman(c,t,S0['A6']+.15,S0['B0']+.5,215)
    if sh=='F1':c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(255*(1-ease(u/.45))))))
    if sh=='E5' and t>S0['F1']-.35:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(255*ease((t-S0['F1']+.35)/.35)))))
    if sh!='G1':return
    a=ease((t-NM+.1)/.25);c.drawPaint(skia.Paint(Color=skia.Color(6,8,14,int(60*ease(u/.3)+110*a))));v=t-TMT
    if v>0:   # TAMAT besar, lalu naik mengecil jadi judul
        k=1-.62*a;y=430-255*a;s_=k*(1+.9*math.exp(-9*v));c.save();c.translate(540,y);c.scale(s_,s_);tulis(c,'TAMAT',0,75,250,0xFFFFCE2E,.5,22,ease(v/.10));c.restore()
        if a<1:tulis(c,'Percepat Waktu',540,610,64,0xFFFFFFFF,.5,10,ease((v-.35)/.2)*(1-a))
    if a>0:   # semua yang milih A
        kotak(c,30,262,1020,1000,44,skia.Color(12,14,20,int(200*a)));tulis(c,f'Makasih {len(KOM)} orang yang milih A:',540,328,50,0xFF6FD0FF,.5,7,a);jr=66;brs=math.ceil(len(KOM)/2);U0,U1=356,1246;gl=max(0,brs*jr-(U1-U0)+16)*min(1,max(0,(t-NM-1.5)/(TOT-1.3-NM-1.5)));c.save();c.clipRect(skia.Rect.MakeLTRB(30,U0,1050,U1))
        for i,(nm,_) in enumerate(KOM):
            x,y=(56 if i%2==0 else 556),U0+50+jr*(i//2)-gl
            if i==len(KOM)-1 and i%2==0:x=306
            w=ease((t-NM-.06-.045*min(i,28))/.16)*ease((y-U0+6)/36)*ease((U1+20-y)/36)
            if w<=.01 or y<U0-30 or y>U1+60:continue
            f=skia.Font(TX2,39);sz=39*min(1,424/f.measureText(nm));c.drawCircle(x+24,y-13,23,P_((WRN[i%7]&0xFFFFFF)|(int(255*w)<<24)));tulis(c,nm[1].upper(),x+24,y-2,29,0xFFFFFFFF,.5,0,w);tulis(c,nm,x+58,y,sz,0xFFFFFFFF,0,0,w)
        c.restore()
    v=t-SUB+.05
    if KOMEN-.05<=t<SUB:w=ease((t-KOMEN+.05)/.12)*(1-ease((t-SUB+.12)/.12));c.save();c.translate(540,1345);k=.85+.15*spring(t-KOMEN+.05)+.02*math.sin(t*7);c.scale(k,k);tulis(c,'Mau balik ke hari apa?',0,0,74,0xFFFFCE2E,.5,11,w);c.restore()
    if v>0:
        kl=D('N43')*.3+.05;on=v>kl;sc=spring(v)*(1-.10*math.exp(-((v-kl)/.06)**2));c.save();c.translate(540,1350);c.scale(sc,sc);kotak(c,-270,-58,540,132,66,0x70000000);kotak(c,-270,-66,540,132,66,0xFF3A3F47 if on else 0xFFE5152B);tulis(c,'SUBSCRIBED' if on else 'SUBSCRIBE',0,22,64,0xFFFFFFFF,.5);c.restore()
    aman(c,t,SUB+.9,TOT+1,1455) if 0 else None
