"""Hotel. python3 gabung.py FOLDER_FRAME suara.json keluaran.mp4 — memakai mesin parkir/gabung.py dengan cerita, efek, dan transisi pintu sendiri"""
import re
_g=open('/home/user/animasi/parkir/gabung.py').read()
def G(a,b,n=1):
    global _g
    assert _g.count(a)==n,(_g.count(a),a);_g=_g.replace(a,b)
i=_g.index("ev('priit',.03);x=omong('L1'");j=_g.index("TOT=t;S0=")
_g=_g[:i]+'''PT=[]   # pintu: (awal, mulai buka, gambar)
ev('dengung',0);x=omong('L1',.35,'Di:1 hotel:2 ini,:2.4 / tiap:1.6 kamar:2* / adalah:2 hidup:2 / kamu:2* yang:1 lain.:2.4*');adegan('A0',x+.25,pp(0,0,25),1.0,1.13,.5,.40)
ev('kunci',.02);x=omong('R1',.2,'“Kamar:2^ Anda,:2.2^ / 107.:5*');ev('kunci',x+.1);x=omong('R2',x+.4,'Yang:1^ lain...:2.4^ / jangan:2* dibuka.”:3*');ev('serem',x-.5);adegan('A1',x+.35,lp(0,20),1.0,1.16,.48,.42)
ev('dengung',0);x=omong('L2',.3,'Tentu:2 aja:1.6 / kamu:2 buka.:2.4*');ev('gagang',x+.05);adegan('B',x+.4,pp(0,0,25),1.0,1.10,.62,.42)
def kamarx(a,b,ta,tb,sh,p,ex,*z):
    global t
    q=D(a)+.12;ev('langkah',0);x=omong(a,.08,ta);ev('buka',q);ev(ex,q+.05);x=omong(b,q+.42,tb);PT.append((t,t+q,p));adegan(sh,x+.45,lp(0,20),*z)
kamarx('L3','L4','Kamar:2 201.:5*','Kamu:2 yang:1 / kaya:2* raya.:2.4*','C','P1','uanghujan',1.0,1.12,.5,.38)
kamarx('L5','L6','Kamar:2 305.:5*','Kamu:2 yang:1 / nggak:2 jadi:2 putus.:2.6*','D','P2','air',1.0,1.13,.5,.42)
kamarx('L7','L8','Kamar:2 412.:5*','Kamu:2 yang:1 / berani:2.6* pergi:2 jauh.:2.4*','E','P3','angin',1.0,1.13,.48,.40)
ev('dengung',0);ev('kedip',.4);x=omong('L9',.35,'Semuanya:3 kelihatan:3.4 / lebih:2 bahagia.:3.6*');adegan('F',x+.7,lp(0,20),1.0,1.12,.35,.6)
ev('jalan',0);x=omong('L10',.12,'Kamu:2 balik:2 / ke:1 kamar:2 sendiri.:3');x=omong('L11',max(x+.25,1.75),'Tapi:2 pintunya:3 / udah:2 terbuka.:3.2*');adegan('G',x+.35,tahan(0,1,pp(0,52,60)),1.0,1.16,.60,.45)
x=omong('L12',.3,'Di:1 dalam,:2.4 / ada:1.6 mereka:2.6* semua.:2.6*');q=max(0,x+.35-.62);x=omong('L13',q+.95,'Lagi:2 ngintip:2.6* / hidup:2 kamu.:2.4*');adegan('H',x+.45,tahan(q,13,pp(0,24,36)),1.0,1.16,.52,.40)
x=omong('Y1',.45,'“Ibu...:7.5^ / masih:3^ suka:3.2^ / nelepon:4.4* kamu?:3.4* / Ibuku:6.5^ udah:4^ / nggak:4* ada.”:4.6*');adegan('I',x+.45,lp(0,20),1.0,1.10,.5,.40)
ev('dering',.05);x=omong('L14',1.55,'ANGKAT.:3!');adegan('J',x+.35,lp(0,8),1.0,1.28,.5,.5)
ev('jawab',0);x=omong('L15',.4,'Mereka:2.6 semua:2.4 / pengen:2.4 ada:1.8 di:1 / posisi:3* kamu.:2.6*');adegan('Z',x+2.6,lp(0,24),1.14,1.0,.62,.36)
'''+_g[j:]
# --- efek suara
G("        if nm=='priit':priit(t)\n",'''        if nm=='dengung':add(X,t,pend(filt(sum(np.sin(6.283*f*tt(d)+f)*a for f,a in((100,.5),(200,.35),(300,.18),(600,.06)))*(1+.15*np.sin(6.283*.9*tt(d))),60,1500)+noise(d,1500,6000)*.12,.15,.15),.045)
        if nm=='kunci':[ting(t+.05*i+R.uniform(0,.02),m,.045,.35) for i,m in enumerate((103,107,101,108))]
        if nm=='serem':q=tt(1.7);add(X,t,pend(sum(np.sin(6.283*f*q*(1+.004*np.sin(6.283*5*q))) for f in(110,116.5,164.8,233)),.25,.9),.055)
        if nm=='gagang':add(X,t,noise(.05,900,5000,60),.30);add(X,t+.11,noise(.06,500,3500,50),.36)
        if nm=='langkah':[add(X,t+.02+.24*i,sweep(130,70,16,.12,26),.30,(-1)**i*.2) for i in range(2)]
        if nm=='buka':add(X,t-.05,noise(.05,900,4500,60),.34);q=tt(.45);f=380+190*q/.45+30*np.sin(6.283*17*q);add(X,t,pend(np.sign(np.sin(6.283*np.cumsum(f)/SR))*filt(R.normal(size=len(q)),5,60),.08,.2)*.2,.12);add(X,t,pend(noise(.55,200,1800),.15,.3),.20)
        if nm=='uanghujan':
            for i in range(int(d*9)):add(X,t+R.uniform(0,max(.1,DS(t)-.3)),noise(.09,2500,10000,30),.09,R.uniform(-.6,.6))
            [ting(t+.05+.07*i,m,.07,.8) for i,m in enumerate((88,91,96,100))]
        if nm=='air':z=DS(t);add(X,t,pend(noise(z,150,900),.2,.2),.03);[ting(t+.05+.13*i,m,.055,1.6) for i,m in enumerate((72,76,79,84,88))]
        if nm=='angin':z=DS(t);q=tt(z);w=noise(z,250,1300);add(X,t,pend(w*(.6+.4*np.sin(6.283*.6*q[:len(w)])),.2,.25),.14)
        if nm=='kedip':[add(X,t+o,noise(.05,1500,7000,50),.10) for o in(0,.12,.31)]
        if nm=='jalan':[add(X,t+.21+.4167*i,sweep(120,65,16,.13,24),.32,(-1)**i*.2) for i in range(4)]
        if nm=='hangat':[ting(t+.05+.11*i,m,.05,2.0) for i,m in enumerate((67,71,74,79))]
        if nm=='dering':
            for k in range(2):
                for i,m in enumerate((79,83,86,83,79,86)):ting(t+k*.95+.11*i,m,.13,.35)
                q=tt(.62);add(X,t+k*.95,pend(filt(np.sign(np.sin(6.283*150*q)),80,600),.02,.05),.10)
        if nm=='jawab':ting(t,84,.07,.4)
''')
G("    dur={s[1]:s[2] for s in SH}\n","    dur={s[1]:s[2] for s in SH};DS=lambda t:next(s[1]+s[2] for s in SH if s[1]<=t<s[1]+s[2])-t\n")
G("if f=='U1':g*=1.15","if f in('R2','Y1'):g*=.94");G("if f=='U1':","if f in('R1','R2'):")
G("for i in(1,2,3):add(V,st-.05+.21*i,filt(y,250,2600),.34*.55**i,(-1)**i*.6)","for i in(1,2,3):add(V,st-.05+.13*i,filt(y,250,2600),.16*.6**i,(-1)**i*.6)")
# lagu: terdengar teredam seperti dari ruangan lain saat di lorong/lobi, penuh saat di dalam kamar
G("h=S0['H'];vol=np.interp(tm,[0,.04,h-.35,h,h+1.55,h+1.75,TOT-.9,TOT-.02],[0,1,1,0,0,1,1,0]);LG=LG*vol[:,None]",'''
    mf=np.stack([filt(LG[:,c],90,620) for c in(0,1)],1);gm=mf.copy();[gm.__setitem__(slice(int(o*SR),None),gm[int(o*SR):]+mf[:-int(o*SR)]*g) for o,g in((.043,.45),(.097,.32),(.171,.2))];gm*=np.sqrt((LG**2).mean()/(gm**2).mean())*.95
    a=np.zeros(len(tm));PB={p[0]:p[1] for p in PT}
    for s in SH:
        i,j=int(s[1]*SR),int((s[1]+s[2])*SR);a[i:j]={'C':1,'D':1,'E':1,'Z':1,'I':.25,'H':.25}.get(s[0],0)
        if s[1] in PB:a[i:int(PB[s[1]]*SR)]=0
    hn=np.hanning(int(.25*SR));a=FC(a,hn/hn.sum())[:len(tm),None];LG=LG*a+gm*(1-a);jj=S0['J'];hh=S0['H']
    gg=S0['G'];nv=np.interp(tm,[0,.04,gg-.3,gg+1.3],[0,1,1,0])[:,None]
    # lagu kedua mulai saat kamu balik ke kamar sendiri; intro yang pelan sedikit dinaikkan
    L2=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',HERE+'/lagu2.mp3','-ac','2','-ar',str(SR),'-t',str(TOT-gg+1),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k0=int(gg*SR);Z2=np.zeros_like(LG);m2=min(len(L2),len(LG)-k0);u2=np.arange(m2)/SR;Z2[k0:k0+m2]=L2[:m2]*np.interp(u2,[0,9.5,12],[1.75,1.75,1])[:,None]/.25*.125
    v2=np.interp(tm,[gg,gg+1.6,jj-.2,jj+.1,jj+1.45,S0['Z']+.5,TOT-1.8,TOT-.03],[0,1,1,.32,.32,1,1,0])[:,None];LG=LG*nv+Z2*v2''')
G("np.convolve(np.pad(q,len(w)//2,'edge'),w,'same')","FC(np.pad(q,len(w)//2,'edge'),w)")
G("def audio():","def FC(a,w):\n    n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]\ndef audio():")
# --- gambar
G("if sh=='D':sx+=3*math.sin(t*70);sy+=3*math.cos(t*61);z+=.012","if sh=='J':sx+=2.5*math.sin(t*70);sy+=2.5*math.cos(t*61)")
k=_g.index("    for q in PR:   # tulisan PRIIIT");l=_g.index("    for ws,T,end in CUES:")
_g=_g[:k]+'''    if sh=='E':   # salju
        for i in range(90):
            r1,r2,r3=(math.sin(i*12.9898)*43758.5453)%1,(math.sin(i*78.233)*24634.6345)%1,(math.sin(i*39.425)*9631.17)%1;sp=150+260*r3;y=(r2*2000+t*sp)%2000-40;x=(r1*1200+40*math.sin(t*1.3+i)+t*35)%1200-60;c.drawCircle(x,y,2.2+5.5*r3**2,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(120+110*r3)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.8+1.6*r3)))
    for ta,tb,pn in PT:   # daun pintu berayun ke dalam
        if ta<=t<tb+.55:
            if pn not in _bd:_bd[pn]=load(f'{FR}/{pn}_bg.png')
            pi_=_bd[pn];q=min(1,max(0,(t-tb)/.55));q=q*q*(3-2*q);zz=1.0+.10*min(1,(t-ta)/(tb-ta))+.55*q;an=q*1.5;c.save();k2=W/pi_.width()
            c.translate(540,960);c.scale(zz,zz);c.translate(-540,-960);m=skia.M44();
            f=1500.;ca,sa=math.cos(an),math.sin(an)   # putar mengelilingi tepi kiri, menjauh dari kamera
            M3=skia.Matrix.MakeAll(ca,0,0, 960*sa/f,1,0, sa/f,0,1);c.concat(M3)
            c.drawImageRect(pi_,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),None)
            if q>0:c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=skia.Color(0,0,0,int(150*q))))
            c.restore()
    if sh in('A0','A1','B','F','G'):   # lampu neon berkedip halus
        fl=.03+.03*math.sin(t*51)*math.sin(t*7.3)
        if sh=='F':fl+=sum(.34 for o in(.4,.52,.71) if 0<=u-o<.06)
        if sh=='G':fl+=sum(.25 for o in(.9,1.05) if 0<=u-o<.05)
        c.drawPaint(skia.Paint(Color=skia.Color(6,6,14,int(255*max(0,min(.5,fl))))))
    if sh=='J' and u<.12 or sh=='H' and u<.2:c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,int(255*(1-u/(.12 if sh=='J' else .2))))))
    c.drawPaint(skia.Paint(Shader=GR,BlendMode=skia.BlendMode.kOverlay,Alphaf=.16)) if 0 else None
    if t>TOT-.35:c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,int(255*min(1,(t-TOT+.35)/.33)))))
'''+_g[l:]
G("else 94;fn=","else 94;fn=")
exec(compile(_g,'gabung.py','exec'))
