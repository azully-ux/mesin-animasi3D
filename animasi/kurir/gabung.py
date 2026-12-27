"""Racta si Kurir. BAG=1|2 python3 gabung.py FOLDER_FRAME suara.json keluaran.mp4 — mesin parkir/gabung.py, tanpa musik: semua suara latar disintesis di sini"""
import os
BAG=os.environ.get('BAG','1')
_g=open('/home/user/animasi/parkir/gabung.py').read()
def G(a,b,n=1):
    global _g
    assert _g.count(a)==n,(_g.count(a),a);_g=_g.replace(a,b)
i=_g.index("ev('priit',.03);x=omong('L1'");j=_g.index("TOT=t;S0=")
_g=_g[:i]+("LT=[];lantai=lambda dt,n:LT.append((t+dt,n))\nGELAP=[]\nPR=[]\nhantam=lambda dt:PR.append(t+dt)\n"+('''
ev('pintulobi',0);x=omong('S1',.55,'“Lantai:2.4^ sepuluh,:2.6^ / Mas.”:1.6^');lantai(0,1);ev('tinglift',x+.15);adegan('A0',x+.55,lp(0,20),1.0,1.10,.45,.40)
ev('liftjalan',0);x=omong('N1a',.35,'Kenalin,:3 / ini:1 Racta.:2.4*');x=omong('N1a2',x+.25,'Dia:1.4 cuma:2 kurir.:2.4*');x=omong('N1b',x+.45,'Paket:2 terakhir:3 / malam:2 ini,:2 / lantai:2 sepuluh.:3*');du_=x+.35
for i in range(1,10):lantai(.25+(du_-.5)*i/9,i+1);ev('lewat',.25+(du_-.5)*i/9)
adegan('A1',du_,lp(0,20),1.0,1.20,.5,.30)
ev('jreng',0);ev('koridor',0);x=omong('N1c',.35,'Yang:1 dia:1 nggak:1.6 tahu...:2 / pembunuh:3* berantai:3* itu:1 / juga:1.6 ada:1.4 di:.8 sana.:2.2*');adegan('A2',x+.35,lp(0,24),1.0,1.28,.51,.42)
ev('dingsampai',0);ev('kamar',0);x=omong('A1',.75,'“Om...:2.4^ / dia:2^ masih:2.4^ / di:1^ sini.”:2.4^');adegan('A3',x+.45,lp(0,20),1.0,1.12,.5,.62)
hantam(.083);ev('kapakpintu',.083);adegan('A4',1.0,tahan(0,1,pp(0,14,16)),1.06,1.14,.5,.45)
ev('lari',0);x=omong('N2a',.12,'LARI!:2!');adegan('A5',x+1.0,lp(0,16),1.0,1.10,.5,.45)
lantai(0,9);ev('turun',0);x=omong('N2b',.10,'Lantai:2 sembilan.:3*');adegan('A6',max(1.0,x+.02),lin(0,24),1.0,1.05,.5,.4)
lantai(0,8);ev('turun',0);x=omong('N2c',.06,'Lantai:2 delapan.:3*');adegan('A6',max(1.0,x+.02),lin(0,24),1.12,1.18,.5,.45)
ev('seretan',0);x=omong('N2d',.30,'Dia:1.2 nggak:2 ngejar.:2.4*');x=omong('N2d2',x+.3,'Dia:1.2 cuma:2 jalan.:2.4*');adegan('A7',x+.30,pp(0,8,36),1.0,1.16,.48,.36)
lantai(0,7);ev('turun',0);ev('seretan2',0);x=omong('N2e',.08,'Tapi:1.6 suaranya:3 / makin:2* dekat.:2.4*');adegan('A6',1.0,lin(0,24),1.0,1.06,.5,.4)
lantai(0,6);ev('turun',0);ev('seretan2',0);adegan('A6',max(1.0,x-1.0+.1),pp(0,22,24),1.14,1.22,.5,.45)
lantai(0,5);ev('turun',0);x=omong('N2f',.10,'Lantai:2 LIMA.:2.4*');adegan('A6',max(1.0,x+.02),pp(0,22,24),1.28,1.34,.5,.45)
ev('muncul',.05);x=omong('N2g',.20,'Di:1 atas,:2 / ada:1.6 pembunuhnya.:4*');adegan('A8',x+.30,pp(0,20,30),1.0,1.20,.47,.40)
ev('muncul2',.05);x=omong('N2h',.30,'Tapi:2 di:1 bawah...:2.4 / juga:2.4* ada.:2.4*');adegan('A9',x+.35,pp(0,12,24),1.0,1.24,.48,.42)
ev('sunyi',0);x=omong('R1',.35,'“Mereka...:3.4^ / berdua?”:3.2^');adegan('A10',x+.45,lp(0,24),1.0,1.10,.55,.42)
ev('klimaks',0);q=1.25;GELAP.append((t+q+.05,'BERSAMBUNG'));hantam(q);adegan('B0',q+2.0,pp(0,26,30),1.0,1.16,.5,.42)
''' if BAG=='1' else '''
lantai(0,5);ev('kepung',0);x=omong('N3a',.40,'Satu:2 di:1 atas.:2.2* / Satu:2 di:1 bawah.:2.4*');x=omong('N3a2',x+.3,'Racta:2.4 kejepit.:3*');adegan('B0',x+.30,pp(0,20,30),1.0,1.18,.5,.42)
ev('jantung',0);x=omong('N3b',.12,'Dia:1.2 nggak:2 bisa:1.6 berantem.:3.4*');x=omong('N3b2',x+.3,'Dia:1.2 cuma:2 kurir.:2.4*');adegan('A10',x+.30,lp(0,24),1.0,1.12,.55,.42)
ev('dengung',0);x=omong('N3c',.15,'Tapi:1.8 dia:1.2 lihat:2 / satu:2* hal...:2.4*');x=omong('N3c2',x+.35,'sakelar:3* lampu.:2.4*');adegan('B2',x+.30,lin(0,1),1.0,1.30,.62,.50)
x=omong('R2',.25,'“Dek...:2.4^ / tutup:2.4^ mata.”:2.6^');adegan('B3',x+.40,lp(0,20),1.0,1.10,.50,.35)
ev('klik',.58);adegan('B2',.60,lin(0,20),1.12,1.2,.62,.50)
GELAP.append((t,.75));ev('gelap',0);x=omong('N4a',.62,'Gelap.:2');adegan('B4a',x+.35,lp(0,24),1.0,1.05,.5,.45)
ev('napas',0);q=0;x=omong('N4b',.10,'Kapak:2.4* terayun.:3.2');x=omong('N4c',x+.22,'Tapi:1.6 yang:1 kena...:2.4');h_=x+.38;q=h_-14/24;ev('ayun',h_-.30);ev('kapakadu',h_);hantam(h_);x=omong('N4d',h_+.42,'TEMANNYA:4* SENDIRI.:3.6*');adegan('B4',x+.35,tahan(q,1,lin(0,36)),1.0,1.14,.5,.45)
ev('jantung',0);ev('angkat',.35);x=omong('N4e',.12,'Racta:2.4 / ambil:2 kapaknya.:3.4*');x=omong('N4f',x+.35,'Kali:1.6 ini,:1.6 / dia:1.4 nggak:2* lari.:2.4*');adegan('B5a',x+.20,lp(0,24),1.0,1.16,.45,.45)
x=omong('N4g',.15,'Sekali:2.6 ayun...:2.6');h_=max(x+.32,1.06);ev('ayun',h_-.26);ev('hantam2',h_);hantam(h_);x=omong('N4h',h_+.60,'SELESAI!:2!');adegan('B5',max(x+.55,h_+1.5),tahan(h_-1.055,1,lin(0,40)),1.0,1.14,.5,.45)
lantai(0,3);ev('turun',0);adegan('A6',1.0,lin(0,24),1.0,1.06,.5,.4)
lantai(0,2);ev('turun',0);adegan('A6',1.0,pp(0,22,24),1.14,1.22,.5,.45)
lantai(0,1);ev('rantai',0);x=omong('N4i',.25,'Tapi:1.6 pintu:2 lobinya:2.8 / KEKUNCI!:3.4*');adegan('B6',x+.35,lp(0,16),1.0,1.16,.5,.42)
x=omong('N4j',.12,'Racta:2.4 / nggak:2* berhenti.:3.2*');h_=x+.12;q=max(0,h_-7/24);ev('ayun',h_-.22);ev('kaca',h_);hantam(h_);adegan('B7',h_+1.1,tahan(q,1,lin(0,26)),1.0,1.12,.5,.42)
ev('luar',0);x=omong('A2',.9,'“Om:1.8^ polisi,:3^ ya?”:1.6^');adegan('B8',x+.25,lp(0,20),1.0,1.06,.5,.45)
x=omong('R3',.20,'“Bukan,:2.4^ Dek.:1.6^');x=omong('R3b',x+.3,'Om:1.4^ cuma:2^ kurir.”:2.4^');x=omong('N5a',x+.55,'Akhirnya:3 aman.:2.4*');adegan('B8b',x+.35,lp(0,20),1.06,1.14,.5,.42)
ev('buka',.05);x=omong('N5b',.12,'Sampai:2 Racta:2 / lihat:2 isi:1.4 paketnya.:3*');h_=max(x+.1,.7);ev('topeng',h_);x=omong('N5c',h_+.25,'Topeng:2.6* putih.:2.4*');x=omong('N5c2',x+.35,'Sama:2.2 persis.:2.6*');adegan('B9',x+.45,pp(0,14,26),1.0,1.34,.5,.62)
ev('pelan',0);x=omong('S2',1.15,'“Mas...:2.6^ / itu:1.8^ paket:2.4^ saya.”:2.4^');ev('petir',x+.35);GELAP.append((t+x+.42,''));adegan('B10',x+1.7,pp(0,24,44),1.0,1.10,.05,.38)
''')+_g[j:]).lstrip()
G("PR=[t for n,t in EV if n.startswith('priit')]\n","")
G("q=(n-b)%(2*(b-m)-2)","q=(n-b)%max(1,2*(b-m)-2)")
# --- suara latar, semuanya sintetis
a=_g.index("    for nm,t in EV:");z=_g.index("load=lambda p")
_g=_g[:a]+'''    Z=V.copy()   # Z: masuk gema tangga
    tm=np.arange(n)/SR;dur={s[1]:s[2] for s in SH};DS=lambda t:next(s[1]+s[2] for s in SH if s[1]-1e-6<=t<s[1]+s[2])-t
    def kurva(d,l=.25):   # keras-pelan tiap adegan, dihaluskan
        y=np.zeros(n)
        for s in SH:y[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(l*SR));return FC(y,w/w.sum())[:n]
    def panjang(lo,hi,seed):q=np.random.default_rng(seed);return np.stack([(lambda w:w/np.sqrt((w**2).mean()))(filt(q.normal(size=n),lo,hi)) for _ in(0,1)],1)
    # hujan: teredam di dalam gedung, terbuka di luar
    X[:n]+=panjang(900,9000,3)*(kurva({'A0':.035,'B6':.03,'B7':.045,'B8':.050,'B8b':.042,'B9':.030,'B10':.036})*(1+.15*np.sin(6.283*.13*tm)))[:,None]
    X[:n]+=panjang(120,700,4)*kurva({'A0':.05,'A2':.018,'A3':.035,'A4':.03,'B4a':.040,'B4':.035,'B5a':.040,'B5':.035,'B6':.05,'B7':.05,'B8':.03,'B8b':.03,'B9':.02,'B10':.03})[:,None]
    X[:n]+=panjang(28,95,5)*(kurva({'A2':.10,'A3':.06,'A7':.10,'A8':.11,'A9':.13,'A10':.07,'B0':.13,'B2':.06,'B3':.05,'B4a':.05,'B5a':.07,'B9':.09,'B10':.11},.8)*(1+.4*np.sin(6.283*.31*tm)))[:,None]
    X[:n]+=panjang(180,900,6)*kurva({s:.012 for s in('A6','A7','A8','A9','A10','B0','B2','B3')},.4)[:,None]   # angin lorong tangga
    nl=sum(np.sin(6.283*f*tm+f)*a for f,a in((100,.5),(200,.4),(300,.2),(500,.10),(700,.06)))*(1+.25*np.sign(np.sin(6.283*.7*tm))*np.sin(6.283*3.1*tm));X[:n]+=(nl*kurva({'A0':.014,'A2':.022,'A5':.016,'A8':.02,'A9':.02,'B0':.018,'B2':.030,'B3':.018},.04))[:,None]
    def duk(m,t,g=1,p=0):add(m,t,sweep(105,48,22,.20,15),g,p)
    def detak(t0,t1,b0,b1,g):
        t=t0
        while t<t1-.05:
            u=(t-t0)/(t1-t0);b=60/(b0+(b1-b0)*u);duk(X,t,g*(.65+.35*u));duk(X,t+.30*b,g*.6*(.65+.35*u));t+=b
    def logam(m,t,g,f0=900,d=1.4,dc=4,p=0):
        q=tt(d);add(m,t,sum(np.sin(6.283*f0*k*q+k)*np.exp(-dc*(1+.35*i)*q)/(1+.4*i) for i,k in enumerate((1,1.51,2.27,3.02,4.18,5.43,6.79)))*np.minimum(1,q*2500),g*.45,p)
    def gesek(m,t,d,g,p=0,hi=5200):   # mata kapak terseret di beton
        q=tt(d);w=noise(d,1400,hi)*(.35+.65*abs(filt(R.normal(size=len(q)),3,22))/.02**.5*.2);w=w[:len(q)];e=np.sin(np.pi*np.minimum(1,q/d))**.6;f=2300+260*np.sin(6.283*2.1*q)+180*filt(R.normal(size=len(q)),1,9)*8
        add(m,t,np.tanh(w*2.2)*e,g*.55,p);add(m,t,np.sin(6.283*np.cumsum(f)/SR)*e*(.4+.6*abs(np.sin(6.283*7*q))),g*.10,p)
    def debum(t,g):add(X,t,sweep(120,34,9,1.1,3.6),g);add(X,t,noise(.25,80,1500,16),g*.7)
    def tapak(m,t,g,p=0):add(m,t,sweep(150,70,20,.10,30),g,p);add(m,t,noise(.07,700,4200,60),g*.45,p)
    def naik(t,d,g):q=tt(d);u=q/d;add(X,t,(filt(R.normal(size=len(q)),300,7000)*u**3*2+np.sin(6.283*np.cumsum(60+240*u**2)/SR)*u**2*.6),g)
    def hela(t,g,d=.32,hi=2600):add(X,t,pend(noise(d,500,hi),d*.45,d*.5),g)
    def deru(t,g):q=tt(.34);u=q/.34;w=filt(R.normal(size=len(q)),350,2600)*np.sin(np.pi*u)**2;add(X,t,w/abs(w).max(),g,-.2)
    def petir(t,g):q=tt(2.6);w=filt(R.normal(size=len(q)),25,420)*np.exp(-1.5*q)*(1+.7*np.sin(6.283*3.3*q)*np.exp(-q));add(X,t,w/abs(w).max()*np.minimum(1,q*60),g);add(X,t,noise(.18,300,7000,18),g*.6)
    tegang={'A2':(58,64),'A3':(72,78),'A7':(84,92),'A8':(104,112),'A9':(112,122),'A10':(122,132),'B0':(132,150) if BAG=='1' else (96,104),'B2':(100,100),'B3':(92,86),'B4a':(76,76),'B5a':(84,100),'B9':(66,74),'B10':(76,96)}
    for s in SH:
        if s[0] in tegang and s[2]>.7:
            b0,b1=tegang[s[0]];detak(s[1]+.05,s[1]+(s[2] if s[0] not in('B0','B10') else min([g[0]-s[1] for g in GELAP if g[0]>s[1]+.1]+[s[2]])),b0,b1,.34 if s[0] in('A10','B4a','B0','B5a') else .22)
    for nm,t in EV:
        d=DS(t)
        if nm=='pintulobi':petir(t+.02,.30);[add(X,t+R.uniform(0,d),noise(.05,2500,9000,70),.05,R.uniform(-.7,.7)) for i in range(16)]
        if nm=='tinglift' or nm=='dingsampai':ting(t+.02,84,.13,1.3);ting(t+.20,79,.11,1.5)
        if nm=='dingsampai':add(X,t+.15,pend(noise(.6,120,1400),.1,.25),.14)
        if nm=='liftjalan':q=tt(d);u=q/d;add(X,t,pend(sum(np.sin(6.283*np.cumsum(f*(.9+.35*np.minimum(1,u*4)+.05*u))/SR)*g for f,g in((52,1),(104,.6),(156,.35),(311,.10))),.35,.3),.065);add(X,t,pend(noise(d,150,900),.4,.3),.030)
        if nm=='lewat':add(X,t,noise(.05,900,4500,70),.10);ting(t,91,.022,.25)
        if nm=='jreng':debum(t,.42);logam(Z,t,.06,410,2.2,2)
        if nm=='koridor':
            for i in range(int(d/.5)):tapak(Z,t+.05+.5*i,.20,(-1)**i*.15)
            [gesek(Z,t+.1+1.0*i,.85,.12,-.25) for i in range(int(d))]
        if nm=='kamar':
            for i in range(int(d/.42)):hela(t+.3+.42*i,.05,.2,4200)
            [tapak(Z,t+.55+.8*i,.13,.4) for i in range(int(d/.8))]
        if nm=='kapakpintu':debum(t,.75);add(X,t,noise(.30,300,6500,13),.75);logam(X,t,.16,1300,.8,7);[add(X,t+.04+R.uniform(0,.45),noise(.04,900,6000,70),.20,R.uniform(-.7,.7)) for i in range(16)]
        if nm=='lari':
            k=0
            while k*.333<d:tapak(Z,t+k*.333,.34,(-1)**k*.2);hela(t+.12+k*.333,.09);k+=1
            naik(t,d,.10)
        if nm=='turun':
            for k in range(int(d*10.5)):tapak(Z,t+k/10.5,.27,(-1)**k*.25)
            [hela(t+.05+.34*k,.09) for k in range(int(d/.34))]
        if nm=='seretan':
            for k in range(int(d/.667)+1):
                if k*.667<d-.1:duk(Z,t+k*.667,.45);tapak(Z,t+k*.667,.22);gesek(Z,t+.08+k*.667,.52,.26,.1);logam(Z,t+.60+k*.667,.075,1500,.5,9)
        if nm=='seretan2':[gesek(Z,t+.05+.5*k,.42,.17+.05*k,.5) for k in range(2)]
        if nm in('muncul','muncul2'):debum(t,.60);logam(Z,t,.12,620 if nm=='muncul' else 540,1.8,3);naik(t+max(0,d-.9),min(d,.9)-.02,.10)
        if nm=='sunyi':[hela(t+.1+.40*k,.10) for k in range(int(d/.4))]
        if nm=='klimaks':naik(t,1.24,.32);[gesek(Z,t+.05,1.0,.20,p) for p in(-.8,.8)];debum(t+1.25,.95);logam(Z,t+1.25,.24,480,2.6,2)
        if nm=='kepung':debum(t,.5);[gesek(Z,t+.3+1.1*k,.9,.14,(-1)**k*.8) for k in range(int(d/1.1))]
        if nm=='jantung':[hela(t+.1+.62*k,.06,.42) for k in range(int(d/.62))]
        if nm=='klik':add(X,t,noise(.02,1200,9000,200),.65);add(X,t+.045,noise(.03,500,5000,130),.45)
        if nm=='gelap':q=tt(.6);add(X,t,sum(np.sin(6.283*np.cumsum(f*np.exp(-3*q))/SR) for f in(200,400))*np.exp(-5*q),.05);[tapak(Z,t+.55+.62*k,.10,(-1)**k*.7) for k in range(int((d-.4)/.62))]
        if nm=='napas':[hela(t+.1+.7*k,.045,.45,1200) for k in range(3)]
        if nm=='ayun':deru(t-.04,.45)
        if nm=='kapakadu':debum(t,.70);logam(Z,t,.55,1150,2.4,2.6);logam(X,t,.30,1730,1.6,4);[add(X,t+.02+R.uniform(0,.35),noise(.02,4000,14000,160),.12,R.uniform(-.6,.6)) for i in range(18)];debum(t+.62,.55);logam(Z,t+.70,.20,880,1.2,5);logam(Z,t+.86,.13,960,.9,7)
        if nm=='angkat':gesek(Z,t,.35,.22,-.3);logam(Z,t+.36,.16,1250,1.4,4)
        if nm=='hantam2':
            debum(t,1.0);logam(Z,t,.42,760,2.0,3);add(X,t,noise(.2,150,2500,18),.6)
            for k in range(6):o=.30+.15*k+.012*k*k;add(Z,t+o,sweep(110,45,14,.25,13),.55*.84**k,.3+.08*k);add(Z,t+o,noise(.08,300,3000,40),.24*.84**k,.4)
            logam(Z,t+.75,.16,1400,.9,6,.5);logam(Z,t+1.05,.10,1320,.8,7,.6)
        if nm=='rantai':
            for k in range(int(d*3)):
                add(X,t+.05+k/3,noise(.10,120,1500,30),.34);[logam(X,t+.05+k/3+R.uniform(0,.16),.055,R.uniform(2200,3800),.28,16,R.uniform(-.4,.4)) for _ in range(5)]
            [hela(t+.2+.36*k,.08) for k in range(int(d/.36))]
        if nm=='kaca':
            debum(t,.75);add(X,t,noise(.5,2500,15000,8),.62)
            for k in range(70):o=abs(R.normal())*.42;f=R.uniform(2600,9000);q=tt(.22);add(X,t+o,np.sin(6.283*f*q)*np.exp(-R.uniform(18,45)*q),.11*np.exp(-o),R.uniform(-.9,.9))
        if nm=='luar':
            zz=min(TOT-t,sum(s[2] for s in SH if s[0] in('B8','B8b','B9')));q=tt(zz);f=np.where(np.sin(6.283*.72*q)>0,620,470);w=filt(np.sign(np.sin(6.283*np.cumsum(f)/SR)),250,1500);add(Z,t,pend(w*(.4+.6*np.minimum(1,q/3)),.6,1.5),.020,-.4)
            [add(X,t+R.uniform(0,zz),sweep(1500+R.uniform(0,900),700,40,.07,45),.05,R.uniform(-.8,.8)) for k in range(int(zz*4))]
        if nm=='buka':add(X,t,noise(.35,500,5500,7),.26);[add(X,t+.08+.07*k,noise(.05,900,7000,45),.16,R.uniform(-.4,.4)) for k in range(6)]
        if nm=='topeng':debum(t,.62);logam(Z,t,.07,330,2.6,1.6);naik(t-.5,.5,.12)
        if nm=='pelan':[tapak(X,t+.10+.31*k,.17+.05*k,.45) for k in range(3)];[add(X,t+.12+.31*k,noise(.14,1500,8000,22),.07,.45) for k in range(3)]
        if nm=='petir':petir(t,.95);debum(t,.6)
        if nm=='dengung':pass
    # gema tangga
    L_=int(1.9*SR);q=np.arange(L_)/SR;ir=np.stack([filt(np.random.default_rng(8+c).normal(size=L_),180,4200)*np.exp(-3.4*q)*np.minimum(1,q*90) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));wet=np.stack([FF(Z[:,c],ir[:,c])[:len(Z)] for c in(0,1)],1);X+=Z*.8+wet*.55
    for f,st,_ in KL:
        x=filt(klip(f),75,16000);q=x[abs(x)>.02*abs(x).max()];r_=np.sqrt((q**2).mean());y=np.tanh(x*(.17/r_)**.92*1.3)/1.3;add(V,st-.05,y)
        if f in('R1','R2','N2a'):rv=FF(np.pad(y,(0,SR)),ir[:,0]);add(V,st-.05,rv,.16)   # suara di tangga ikut bergema
    # begitu lampu mati atau layar habis: hening sesaat
    mati=np.ones(n)
    for g_,z_ in GELAP:
        if isinstance(z_,float):mati*=np.interp(tm,[g_-.01,g_+.04,g_+.45,g_+.7],[1,.12,.12,1])
    X[:n]*=mati[:,None];X=X[:n];V=V[:n];mk=np.ones(n)
    for f,st,_ in KL:mk[int((st-.12)*SR):int((st+D(f)+.08)*SR)]=.55
    w=np.hanning(int(.16*SR));mk=FC(np.pad(mk,SR,'edge'),w/w.sum())[SR:SR+n]
    mix=V+X*mk[:,None]*float(os.environ.get('AMB','.9'));m=np.tanh(mix*1.25)*np.interp(tm,[0,.02,TOT-.5,TOT-.02],[0,1,1,0])[:,None];m*=.80/abs(m).max();sf.write(FR+f'/mix{BAG}.wav',m,SR);r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9)
    print('suara-vs-latar',{f:round(r(V,st,st+D(f))-r(X*mk[:,None]*.9,st,st+D(f))) for f,st,_ in KL})
'''+_g[z:]
G("def audio():","def FF(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[:len(a)+len(w)]\ndef FC(a,w):o=(len(w)-1)//2;return FF(a,w)[o:o+len(a)]\ndef audio():")
G("FR+'/mix.wav'","FR+f'/mix{BAG}.wav'")
# --- gambar
G("if 0<=t-q<.35:k=(1-(t-q)/.35)**2;z+=.035*k;sx+=9*k","if 0<=t-q<.45:k=(1-(t-q)/.45)**2;z+=.06*k;sx+=20*k");G("sy+=9*k*math.cos","sy+=16*k*math.cos")
G("if sh=='D':sx+=3*math.sin(t*70);sy+=3*math.cos(t*61);z+=.012","if sh in('A5','A6'):sx+=5*math.sin(t*21);sy+=8*abs(math.sin(t*16.5));z+=.02\n    elif sh not in('A0','A1','B8','B8b'):sx+=4*math.sin(t*2.1);sy+=4*math.cos(t*1.7);z+=.01   # kamera digenggam")
k=_g.index("    for q in PR:   # tulisan PRIIIT");l=_g.index("    for ws,T,end in CUES:")
_g=_g[:k]+'''    if sh in('B8','B8b','B9','B10','B6','B7'):   # hujan miring
        kr=1 if sh[:2] in('B8','B1') else .45 if sh=='B9' else .5
        for i in range(int(130*kr)):
            r1,r2,r3=(math.sin(i*12.9898)*43758.5453)%1,(math.sin(i*78.233)*24634.6345)%1,(math.sin(i*39.425)*9631.17)%1;L=34+70*r3;y=(r2*2100+t*(1700+1500*r3))%2150-120;x=(r1*1300-(y*.10))%1300-80;c.drawLine(x,y,x-L*.10,y+L,skia.Paint(AntiAlias=True,Color=skia.Color(190,210,240,int(26+62*r3)),StrokeWidth=1.2+1.8*r3))
    for q in PR:   # kilat tumbukan
        v=t-q
        if 0<=v<.12:c.drawPaint(skia.Paint(Color=skia.Color(255,236,205,int(165*(1-v/.12)**2)),BlendMode=skia.BlendMode.kScreen))
        if sh in('B4','B5') and 0<=v<.55:   # percikan api
            rg=np.random.default_rng(int(q*100));cx,cy=(540,800) if sh=='B4' else (800,790)
            for i in range(46):
                an=rg.uniform(0,6.283);sp=rg.uniform(300,1500);e=1-math.exp(-4*v);x=cx+math.cos(an)*sp*e*.5;y=cy+math.sin(an)*sp*e*.4+900*v*v;al=max(0,1-v/.5);v2=max(0,v-.03);e2=1-math.exp(-4*v2);c.drawLine(cx+math.cos(an)*sp*e2*.5,cy+math.sin(an)*sp*e2*.4+900*v2*v2,x,y,skia.Paint(AntiAlias=True,Color=skia.Color(255,int(150+90*al),int(60+130*al),int(255*al)),StrokeWidth=1.5+3*rg.random(),BlendMode=skia.BlendMode.kPlus))
    if sh in('A2','A5','A7','A8','A9','B0','B2','B3','A10'):   # lampu neon kedip
        fl=.03+.03*math.sin(t*51)*math.sin(t*7.3)
        if sh in('A2','A8','A9','B0'):fl+=sum(.42 for o in(.10,.20,.95,1.9) if 0<=u-o<.05)
        c.drawPaint(skia.Paint(Color=skia.Color(4,6,12,int(255*max(0,min(.6,fl))))))
    if sh in('A8','A9','A10','B0','B4a','B5a'):   # tepi layar berdenyut
        pv=max(0,math.sin(u*6.283*2))**4;c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1150,[0,0,skia.Color(120,8,4,int(60+85*pv))],[0,.55,1])))
    if sh=='B10':pass
    nw=[(a,k) for a,k in LT if a<=t and (not LT or True)]
    if nw and sh in('A0','A1','A6','B6') or nw and sh=='B0' and BAG=='2':   # penunjuk lantai
        a0,nk=nw[-1];v=t-a0;sp=spring(v*1.3) if sh!='A0' else 1;c.save();c.translate(540,330);c.saveLayerAlpha(None,int(255*ease((t-ts)/.12) if sh!='A6' else 255));k3=1+.16*max(0,1-v/.25);c.scale(k3,k3)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150,-104,300,208),34,34),skia.Paint(AntiAlias=True,Color=0xC80B0E13));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150,-104,300,208),34,34),skia.Paint(AntiAlias=True,Color=0x50FFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=3))
        f1=skia.Font(TF,34);f2=skia.Font(TF,136);w1=f1.measureText('LANTAI');w2=f2.measureText(str(nk));c.drawString('LANTAI',-w1/2,-52,f1,skia.Paint(AntiAlias=True,Color=0xFFDDE3EA));c.save();c.clipRect(skia.Rect.MakeXYWH(-150,-44,300,140));dr_=-1 if sh=='A1' else 1;y=76+dr_*-120*(1-min(1.08,sp));c.drawString(str(nk),-w2/2,y,f2,skia.Paint(AntiAlias=True,Color=0xFFFF6A2E,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)));c.drawString(str(nk),-w2/2,y,f2,skia.Paint(AntiAlias=True,Color=0xFFFF7A3C));c.restore();c.restore();c.restore()
    for g_,z_ in GELAP:
        if isinstance(z_,float) and 0<=t-g_<z_:c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,int(255*(1-ease((t-g_-z_*.55)/(z_*.45)))))))
        if isinstance(z_,str) and t>=g_:
            c.drawPaint(skia.Paint(Color=0xFF000000));v=t-g_-.22
            if z_ and v>0:
                fn=skia.Font(TF,128);w1=fn.measureText(z_);zz=min(1,960/w1)*(1.10-.10*ease(v/.5)+.02*v);c.save();c.translate(540,930);c.scale(zz,zz);c.saveLayerAlpha(None,int(255*ease(v/.16)));c.drawString(z_,-w1/2,40,fn,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));f3=skia.Font(TF,58);tx='PART 2';w3=f3.measureText(tx);c.drawString(tx,-w3/2,140,f3,skia.Paint(AntiAlias=True,Color=0xFFFFCE2E));c.restore();c.restore()
    if t<2.0:   # tanda bagian
        f3=skia.Font(TF,46);tx='PART '+BAG;w3=f3.measureText(tx);al=ease(t/.2)*(1-ease((t-1.7)/.3));y0_=500 if BAG=='1' else 500;c.saveLayerAlpha(None,int(255*al));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(540-w3/2-34,y0_-54,w3+68,80),40,40),skia.Paint(AntiAlias=True,Color=0xFFFFCE2E));c.drawString(tx,540-w3/2,y0_+3,f3,skia.Paint(AntiAlias=True,Color=0xFF15110F));c.restore()
'''+_g[l:]
exec(compile(_g,'gabung.py','exec'))
