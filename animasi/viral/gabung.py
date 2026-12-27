"""Viral Dulu. python3 gabung.py FOLDER_FRAME suara.json keluaran.mp4 — mesin parkir/gabung.py, lagu Numbers"""
_g=open('/home/user/animasi/parkir/gabung.py').read()
def G(a,b,n=1):
    global _g
    assert _g.count(a)==n,(_g.count(a),a);_g=_g.replace(a,b)
i=_g.index("ev('priit',.03);x=omong('L1'");j=_g.index("TOT=t;S0=")
_g=_g[:i]+'''UI=[];layar=lambda d,*k:UI.append((t,t+d,k))   # tampilan LIVE: (detik relatif, jumlah views)
SF=[];CF=[];JP=[];DIAM=[]
ev('api',0);x=omong('L1',.30,'Di:1 negara:2.4 ini,:2 / masalah:2.6 baru:2 diurus...:2.6');x=omong('L1b',x+.25,'kalau:2 udah:2 VIRAL.:2.6*');adegan('A0',x+.30,lp(0,20),1.0,1.10,.5,.45)
ev('api',0);ev('debum',0);x=omong('L2',.15,'Rumah:2 kamu:2 / KEBAKARAN!:4*');adegan('A0',x+.35,lp(0,20),1.22,1.36,.5,.36)
ev('sirene',0);ev('rem',.62);x=omong('L3',.35,'Untung,:2.4 / petugasnya:3.4 / cepat:2* datang.:2.4*');adegan('A1',max(1.6,x+.30),pp(0,34,36),1.0,1.08,.45,.5)
ev('api',0);x=omong('P1',.45,'“Udah:2^ berapa:2.4^ / views,:2.2^ Kak?”:1.6^');adegan('A2',x+.40,lp(0,20),1.0,1.10,.5,.40)
d_=1.35;layar(d_,(0,0),(.55,12));ev('ping',.05);ev('gagal',.60);adegan('A0',d_,lp(0,20),1.10,1.16,.5,.42)
ev('api',0);x=omong('P2',.25,'“Wah...:7.4^ / belum:2.4^ bisa,:2.2^ Kak.”:1.6^');adegan('A3',x+.40,lp(0,20),1.06,1.14,.5,.38)
ev('api',0);ev('lampu',.02);SF.append(('L4s',t+.12,'')) if 'L4s' in VO else 0;x=omong('L4',.89 if 'L4s' in VO else .25,'Jadi:2 kamu:2 / JOGET.:3*');x=omong('L5',x+.35,'Di:1 depan:2 / rumah:2* sendiri.:2.6*');d_=x+.30;layar(d_,(0,12),(d_,870));adegan('B0',d_,lp(0,24),1.0,1.10,.5,.45)
ev('api',0);y=omong('L6',.12,'SERIBU:3* views.:2');ev('ping',.10);x=omong('L7',y+.28,'SERATUS:3* RIBU.:2.4*');ev('ping',y+.30);d_=x+.22;layar(d_,(0,870),(.35,1204),(y+.25,1980),(y+.75,102400),(d_,384000));adegan('B1',d_,lp(0,24),1.0,1.12,.5,.45)
ev('api',0);ev('menang',.28);x=omong('L8',.20,'SATU:2! JUTA!:2.4!');d_=max(1.35,x+.45);CF.append(t+.28);layar(d_,(0,384000),(.45,1000000),(d_,1204500));adegan('B0',d_,lp(0,24),1.16,1.26,.5,.42)
ev('heli',0);ev('sirene2',0);x=omong('L9',.30,'Semuanya:3* / langsung:2.6 datang.:2.4');adegan('B2',max(2.3,x+.50),lp(0,20),1.0,1.12,.5,.45)
ev('semprot',0);x=omong('L10',.75,'Apinya:2.4 padam.:2.6*');adegan('B3a',max(1.55,x+.25),pp(0,34,36),1.0,1.08,.5,.42)
ev('foto',.02);JP.append(t+.02);x=omong('L11',.40,'Fotonya:2.6 bagus.:2.4*');ev('foto',x+.10);JP.append(t+x+.10);x=omong('L12',x+.35,'Masalah:2.6 / SELESAI.:3*');ev('ting3',x-.3);CF.append(t+.05);adegan('B3',x+.40,lp(0,20),1.0,1.10,.5,.42)
ev('api',0);ev('debum',0);x=omong('T1',.12,'“TOLONG!:3.5^ / Rumah:2^ saya:2^ juga!”:2.4^');adegan('B3b',x+.25,lp(0,20),1.0,1.12,.5,.42)
DIAM.append((t,0));ev('gores',0);ev('jangkrik',.3);ev('ping',1.0);x=omong('P3',1.15,'“Followers:3^ Ibu...:2.4^ / BERAPA?”:2.1*');adegan('B4',x+.75,pp(0,27,36),1.0,1.14,.5,.38)
DIAM[-1]=(DIAM[-1][0],t);ev('api',0);x=omong('L13',.40,'Makanya...:3.6');x=omong('L14',x+.35,'SHARE:2.4* / video:2.2 ini.:2');ev('ting3',x);adegan('C0',x+1.0,pp(0,10,30),1.0,1.14,.42,.40)
'''+_g[j:]
G("q=(n-b)%(2*(b-m)-2)","q=(n-b)%max(1,2*(b-m)-2)")
G("        if nm=='priit':priit(t)\n",'''        z=DS(t)
        if nm=='api':
            w=noise(z,60,420);add(X,t,pend(w*(.7+.3*np.sin(6.283*1.3*tt(z)[:len(w)])),.06,.08),.20)
            for i in range(int(z*22)):add(X,t+R.uniform(0,max(.05,z-.06)),noise(R.uniform(.01,.04),900,9000,120),R.uniform(.05,.22),R.uniform(-.8,.8))
        if nm=='debum':add(X,t,sweep(120,40,9,.8,5),.55)
        if nm in('sirene','sirene2'):
            q=tt(z);f=np.where(np.sin(6.283*1.35*q)>0,960,720);w=filt(np.sign(np.sin(6.283*np.cumsum(f)/SR)),300,3200);k=np.minimum(1,q/.8)*(1 if nm=='sirene2' else np.interp(q,[0,1.0,z],[1,1,.35]));add(X,t,pend(w*k,.05,.1),.055,.2)
            if nm=='sirene2':f=np.where(np.sin(6.283*1.1*q+1)>0,880,660);add(X,t,pend(filt(np.sign(np.sin(6.283*np.cumsum(f)/SR)),300,2600),.05,.1),.04,-.5)
        if nm=='sirene':q=tt(1.0);add(X,t,pend(filt(np.sign(np.sin(6.283*np.cumsum(95-45*q)/SR))+R.normal(size=len(q)),50,700),.1,.3),.22)
        if nm=='lampu':add(X,t,noise(.03,900,7000,120),.4);ting(t+.03,96,.05,.4)
        if nm=='ping':ting(t,88,.11,.5);ting(t+.07,95,.10,.6)
        if nm=='gagal':
            for i,m in enumerate((58,57,56,55)):q=tt(.20 if i<3 else .55);f=440*2**((m-69)/12)*(1+.012*np.sin(6.283*6*q));add(X,t+.20*i-.12,pend(filt(np.sign(np.sin(6.283*np.cumsum(f)/SR)),90,1500),.02,.06),.10)
        if nm=='menang':[ting(t+.07*i,m,.10,1.1) for i,m in enumerate((72,76,79,84,88,91))];add(X,t,sweep(90,42,6,.9,4),.6);add(X,t+.02,pend(noise(.9,900,7000),.05,.6),.07)
        if nm=='heli':q=tt(z);w=noise(z,45,700);add(X,t,pend(w*(np.maximum(0,np.sin(6.283*11*q[:len(w)]))**2),.25,.12),.42,.2)
        if nm=='semprot':w=noise(z,700,9000);add(X,t+.05,pend(w,.12,.25),.17,-.2);add(X,t+.45,pend(noise(max(.3,z-.5),3500,14000),.15,.4),.10,.3)
        if nm=='foto':add(X,t,noise(.03,1500,9000,90),.55);add(X,t+.07,noise(.04,900,7000,80),.40);q=tt(.35);add(X,t+.08,np.sin(6.283*(4200+2600*q)*q)*np.exp(-6*q),.025)
        if nm=='ting3':[ting(t+.08*i,m,.09,.9) for i,m in enumerate((79,84,91))]
        if nm=='gores':q=tt(.42);f=np.interp(q,[0,.12,.22,.42],[500,2600,700,160]);add(X,t,pend(np.sin(6.283*np.cumsum(f)/SR)*.5+filt(R.normal(size=len(q)),600,6000)*.9,.005,.1),.30)
        if nm=='jangkrik':
            for k in range(int((z)/.62)):
                for c_ in range(3):q=tt(.05);add(X,t+.62*k+.075*c_,np.sin(6.283*4300*q)*np.sin(np.pi*q/.05),.055,.5)
''')
G("    dur={s[1]:s[2] for s in SH}\n","    dur={s[1]:s[2] for s in SH};DS=lambda t:next(s[1]+s[2] for s in SH if s[1]-1e-6<=t<s[1]+s[2])-t\n")
G("h=S0['H'];vol=np.interp(tm,[0,.04,h-.35,h,h+1.55,h+1.75,TOT-.9,TOT-.02],[0,1,1,0,0,1,1,0])","h,h2=DIAM[0];vol=np.interp(tm,[0,.04,h-.02,h+.03,h2-.02,h2+.03,TOT-.6,TOT-.02],[0,1,1,0,0,1,1,0])")
G("np.convolve(np.pad(q,len(w)//2,'edge'),w,'same')","FC(np.pad(q,len(w)//2,'edge'),w)")
G("def audio():","def FC(a,w):\n    n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]\ndef audio():")
G("def FC(a,w):","KL+=SF\ndef FC(a,w):")
# --- gambar
G("    if sh=='D':sx+=3*math.sin(t*70);sy+=3*math.cos(t*61);z+=.012","    for q in GC:\n        if 0<=t-q<.4:k=(1-(t-q)/.4)**2;z+=.05*k;sx+=14*k*math.sin((t-q)*95);sy+=11*k*math.cos((t-q)*80)\n    if sh=='B2':sx+=3*math.sin(t*60);sy+=3*math.cos(t*53);z+=.01")
G("PR=[t for n,t in EV if n.startswith('priit')]","PR=[]\nGC=[t for n,t in EV if n in('debum','menang')]\nAPI_={'A0','A2','A3','B0','B1','B2','B3b','B4','C0'}")
G("    c.restore();c.restore();c.drawPaint(","""    c.restore()
    if sh in API_ or sh=='B3a' and u<.9:   # pendar api
        fl=.50+.07*math.sin(t*23)+.05*math.sin(t*37);fl*=.18 if sh=='C0' else 1;c.drawImageRect(im,skia.Rect.MakeXYWH(x0,y0,iw,ih),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(24*k,24*k,skia.TileMode.kClamp,skia.ImageFilters.ColorFilter(skia.ColorFilters.Matrix([2.4,0,0,0,-1.45, 0,2.0,0,0,-1.0, 0,0,1.2,0,-.75, 0,0,0,1,0]))),BlendMode=skia.BlendMode.kPlus,Alphaf=fl))
    c.restore();c.drawPaint(""")
k=_g.index("    for q in PR:   # tulisan PRIIIT");l=_g.index("    for ws,T,end in CUES:")
_g=_g[:k]+'''    hs=lambda i,a:(math.sin(i*a+1.7)*43758.5453)%1
    if sh in API_ or sh=='B3a':   # bara melayang
        for i in range(46):
            r1,r2,r3=hs(i,12.9898),hs(i,78.233),hs(i,39.425);per=1.8+1.6*r3;v=(t/per+r2)%1;x=r1*1080+50*math.sin(t*2+i)+60*v;y=1250-1150*v;al=math.sin(math.pi*v)*(1 if sh!='B3a' else max(0,1-u/1.1));c.drawCircle(x,y,1.6+2.6*r3,skia.Paint(AntiAlias=True,Color=skia.Color(255,int(110+100*r1),40,int(230*al)),BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,1.2)))
    if sh=='B3a' and u>.5 or sh=='B3':   # uap / sisa asap
        for i in range(16):
            r1,r2,r3=hs(i,12.9898),hs(i,78.233),hs(i,39.425);v=(t/(2.4+r3)+r2)%1;al=math.sin(math.pi*v)*(min(1,(u-.5)/.4)*70 if sh=='B3a' else 42);y=(860 if sh=='B3a' else 420)-460*v;c.drawCircle(140+800*r1+40*math.sin(t+i),y,70+120*v,skia.Paint(AntiAlias=True,Color=skia.Color(215,222,232,int(al)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,38)))
    for q in CF:   # konfeti
        v=t-q
        if 0<=v<3.2 and sh in('B0','B3'):
            for i in range(110):
                r1,r2,r3,r4=hs(i,12.9898),hs(i,78.233),hs(i,39.425),hs(i,51.17);sd=1 if i%2 else -1;x=(-20 if sd>0 else 1100)+sd*(250+900*r1)*(1-math.exp(-2.2*v));y=1150-(700+900*r2)*(1-math.exp(-2.6*v))*1.15+330*v*v*(.4+.6*r3);c.save();c.translate(x+18*math.sin(t*4+i),y);c.rotate(t*300*(r4-.5)+i*40);c.scale(1,abs(math.cos(t*7+i))+.12);c.drawRect(skia.Rect.MakeWH(20,12),skia.Paint(AntiAlias=True,Color=(0xFFFFCE2E,0xFFFF5A3C,0xFF35C2FF,0xFF5BE36B,0xFFFFFFFF,0xFFFF6FB5)[i%6]));c.restore()
    for q in JP:   # lampu kilat kamera
        if 0<=t-q<.30:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(235*(1-(t-q)/.30)**1.6))))
    for a0,b0,ks in UI:
        if a0<=t<b0:
            v=t-a0;nv=int(np.interp(v,[k_[0] for k_ in ks],[k_[1] for k_ in ks]));f1=skia.Font(TF,40);f2=skia.Font(TF,92);wt=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF);kotak=lambda x,y,w,h,r_,col:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r_,r_),skia.Paint(AntiAlias=True,Color=col))
            c.drawRect(skia.Rect.MakeWH(1080,560),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,560)],[0xA0000000,0])));kotak(64,214,150,66,16,0xFFF0243C);c.drawCircle(92,247,8+2*math.sin(t*9),wt);c.drawString('LIVE',112,261,f1,wt)
            tx=f'{nv:,}'.replace(',','.');kn=0
            for k0 in ks[1:]:
                if v>=k0[0]:kn=max(kn,max(0,1-(v-k0[0])/.30))
            w1=f2.measureText(tx);besar=nv<=12 or nv>=1000000;c.save();c.translate(540,400);sc=(1+.14*kn)*(1.25 if besar else 1);c.scale(sc,sc);wv=skia.Font(TF,44);w2=wv.measureText('views');c.drawString(tx,-(w1+w2+18)/2,30,f2,skia.Paint(AntiAlias=True,Color=0xC0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)));c.drawString(tx,-(w1+w2+18)/2,30,f2,skia.Paint(AntiAlias=True,Color=0xFFFFCE2E if nv>=1000 else 0xFFFFFFFF));c.drawString('views',-(w1+w2+18)/2+w1+18,30,wv,wt);c.restore()
            if nv>12:   # hati & komentar
                nh=6 if nv<1000 else 14 if nv<200000 else 26
                for i in range(nh):
                    r1,r2,r3=hs(i,12.9898),hs(i,78.233),hs(i,39.425);per=1.3+.8*r3;q=(t/per+r2)%1;x=930+70*math.sin(q*7+i*2)-120*r1*q;y=1700-1000*q;s_=(.7+.7*r3)*min(1,q*8);al=int(255*(1-q)**.7);p_=skia.Path();p_.moveTo(0,14);p_.cubicTo(-46,-16,-22,-50,0,-24);p_.cubicTo(22,-50,46,-16,0,14);c.save();c.translate(x,y);c.rotate(14*math.sin(q*9+i));c.scale(s_,s_);c.drawPath(p_,skia.Paint(AntiAlias=True,Color=skia.Color(*[(255,58,92),(255,120,60),(255,80,170)][i%3],al)));c.restore()
                KM=['Wkwk rumahnya kenapa?','Gas terus Kak!','Itu api beneran?','Joget lagi dong','FYP!!!','Baksonya berapa?','Follback ya','Kualitas HD banget','Semangat Kak!'];g0=(t-UI[1][0])*1.9
                for i in range(4):
                    n_=int(g0)-i
                    if n_<0:continue
                    fr=g0-int(g0);y=1720-(i+min(1,fr*4)-1)*74;tk=KM[n_%len(KM)];f3=skia.Font(TF,34);w3=f3.measureText(tk);al=min(1,fr*4) if i==0 else 1-.25*i;c.saveLayerAlpha(None,int(255*al));kotak(60,y-46,w3+44,62,31,0x8C000000);c.drawString(tk,82,y-3,f3,wt);c.restore()
    if t>TOT-.30:c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,int(255*min(1,(t-TOT+.30)/.28)))))
'''+_g[l:]
exec(compile(_g,'gabung.py','exec'))
