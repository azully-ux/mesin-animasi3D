"""Tiap shot = satu fungsi yang membangun tempat lalu mengembalikan upd(t). Muka tokoh ke -y, kamera melihat ke +y (langit magrib)."""
LAPS={}
def shotnya(k):
    def d(fn):LAPS[k]=fn;return fn
    return d
st=lambda t,a,b:ez(max(0,min(1,(t-a)/(b-a))))
def corong(h,q,b=1.):   # tangan jadi corong di samping mulut
    u=uk(h);g=1 if q=='.L' else -1;R=u['R'];c=u['k'];return {'hand'+q:((c[0]+g*R*.86,c[1]-R*.92,c[2]-R*(1.02-.0*b)),(g*1,.35,-.55),(-g*.10,-.55,.85),(-g*.85,.45,.1)),'curl'+q:.22}
def dikepala(h,q,g_=0):   # tangan memegang kepala
    u=uk(h);g=1 if q=='.L' else -1;R=u['R'];c=u['k'];return {'hand'+q:((c[0]+g*R*1.22,c[1]-R*.05,c[2]-R*.05+g_),(g*1,.1,-.2),(-g*.45,.05,1),(-g*1,0,-.3)),'curl'+q:.35}
def dadah(h,q,t,z=.42,k=9.):
    g=1 if q=='.L' else -1;s=sn(t*k);return {'hand'+q:tgn(h,q,.42+.10*s,-.28,z,(.9,.4,-.8),(.30*s,-.1,1),(0,-1,0)),'curl'+q:.08}
def gawang(y=3.,x=.9,mx=0,s2=1,k=(0,1)):   # sepasang sandal jadi gawang
    L=[]
    for i,g in enumerate((-1,1)):o=sandalj(SDL[k[i]],1.0,kn=g);o.location=(mx+g*x,y,tanahz(mx+g*x,y)+.012);o.rotation_euler=(0,0,g*.25);L.append(o)
    return L
def isi4():return riki(),tio(),dika(),ucup()
def hang(L,t,p0):   # posisi bola parabola
    pass
# ---------- pembuka ----------
@shotnya('A1')
def _():
    kampung('sore');mangga();bb=burung(7,(-7,38,13));h=riki(.075);B=bola();gawang(1.70,.34,.70,k=(0,0));hadap(h,-.18,1.55,.16);muka((-1.5,-1.0,1.7),(-.1,1.5,.6),30,1.5);muka((1.6,2.6,1.6),(-.1,1.5,.75),26,.7,(1,.48,.20));d=W('L_A1')
    def upd(t):
        bb(t);n=sn(t*1.7);s=st(t,W('N2')-.3,W('N2')+.9);u=uk(h);lh=-.10*st(t,1.2,2.4)+.42*s;duduk(h,.56,.02,neck=(.05+.10*s,0,lh*.5),head=(.02+.12*s,.05*s,lh*.5),spine=(.36+.012*n,0,0),root=((0,0,-(u['hz']-.105)+.003*n),(-.06,0,0)),**pegangbola(h,B,(0,u['s'].y-.335*u['L']-.10,u['hz']+.62*(u['s'].z-u['hz'])-(u['hz']-.105)),1.),merem=kedip(1,t),senyum=.18-.38*s,cemas=.25+.55*s,naik=.12,look=(.25*lh,-.10-.18*s))
        B.location=h.o.matrix_world@V((0,u['s'].y-.335*u['L']-.10,u['hz']+.62*(u['s'].z-u['hz'])-(u['hz']-.105)));up();q=ez(min(1,t/d));geser((.62,-2.35,.58),(.12,-.85,.70),(.26,1.6,1.00),(.02,1.55,.66),q,36,(-.18,1.5,.6),2.4,t,.006)
    return upd
# ---------- dulu ----------
@shotnya('B1')
def _():
    kampung('sore');mangga();h=riki();B=bola();muka((-1.4,-1.3,1.9),(0,1.2,.9),34,1.5);muka((1.7,2.9,1.8),(0,1.4,.9),34,.7,(1,.5,.22));T1=W('R1')-.35;yy=lambda t:7.2-5.6*min(1,t/T1)
    def upd(t):
        y=yy(t);v=st(t,T1-.25,T1+.05);R1=W('R1');m=mulut('R1')(t);hadap(h,.12-1.2*(1-min(1,t/T1))**1.5,y,-.10*(1-v))
        if t<T1-.12:lari(h,t*15.5,1.,senyum=.9,buka=.35+.15*sn(t*9),naik=.3,merem=kedip(2,t),**{k:w for k,w in tgnkempit(h).items()})
        else:
            q=max(0,t-R1);lo=.10*max(0,sn(min(pi,(t-R1+.1)*9)))*(t>R1-.1);sq=.05*math.exp(-6*max(0,t-T1))*cs((t-T1)*16);k=dict(tgnkempit(h));k.update(corong(h,'.L'));tg=.14*(t>R1)*sn(min(pi,q*3))
            pos(h,root=((0,0,-sq+lo),(-.05*m,0,.06*sn(t*3))),neck=(-.10-.12*m,0,.12),head=(-.10-.10*m,.08,.12),senyum=.75*(1-.6*m),buka=max(.15,m),o=.35*m,naik=.55,senang=0,merem=max(kedip(2,t),0),look=(.12,.10),**{**k,'foot.L':((uk(h)['hx']+.03,-.02,uk(h)['fz']+lo),(.2,-1,0),(.5*(lo>.02),0,.2)),'foot.R':((-uk(h)['hx']-.03,.02,uk(h)['fz']+lo),(-.2,-1,0),(.5*(lo>.02),0,-.2))})
        kempit(h,B);up();e=mata(h);q=st(t,0,W('L_B1'));geser((-.9,-2.3,.55),(-.25,-1.05,.88),(e.x*.5+.1,2.2,1.05),(.08,1.6,1.0),q,34,e,2.2,t,.006)
    return upd
@shotnya('B2')
def _():   # Tio di jendela, pipi penuh nasi
    langit('sore');h=tio();tb=mat('tbk0',WRN[0],.9,noise=.10,scale=2.5,bump=.15,bscale=20);pt=mat('ptkp',(.80,.76,.68),.6);k=mat('kykp',(.22,.10,.045),.6,noise=.2,scale=6);zb,zt,w=.80,1.72,.62
    box('d1',(0,.10,zb/2),(5,.16,zb),tb,0);box('d2',(0,.10,zt+.7),(5,.16,1.4),tb,0);[box('d3',(g*(w+1.0),.10,1.26),(2.0,.16,1.0),tb,0) for g in(-1,1)];[box('ks',(g*w,.0,1.26),(.07,.12,1.02),pt,.005) for g in(-1,1)];box('ks',(0,.0,zt+.02),(1.36,.12,.07),pt,.005);box('kb',(0,-.07,zb-.02),(1.40,.34,.055),pt,.008)
    for g in(-1,1):
        e=emp((g*(w+.02),-.06,1.26),-g*1.95);box('dj',(g*-.30 if 0 else -g*.30,0,0),(.58,.035,.92),k,.008,par=e);[box('dj2',(-g*.30,-.025,z),(.46,.02,.34),mat('kyk2',(.30,.145,.065),.6),.004,par=e) for z in(-.21,.21)]
    box('dl',(0,2.2,1.2),(4,.1,3),mat('dlm',(.72,.44,.20),.9),0);[ob('grd',[(x+.022*sn(x*60),.24+.03*sn(x*75),z) for z in(1.72,.86) for x in np.linspace(a_,a_+.24,16)],[(i,i+1,i+17,i+16) for i in range(15)],mat('grdn',(.78,.16,.13),.9),None,True) for a_ in(-.62,.38)];box('kld',(.52,2.12,1.62),(.34,.03,.42),mat('kldr',(.75,.72,.66),.8),0);box('kld',(.52,2.10,1.75),(.34,.03,.13),mat('kldm',(.60,.05,.05),.7),0);sph('lmp',(-.45,1.6,2.05),.07,NS('lmpd',(1,.72,.34),18));light('POINT',(-.3,1.0,1.95),(0,0,0),34,.12,(1,.66,.32));genteng();box('at',(0,-.55,2.22),(5,1.3,.06),genteng(),0,rot=(.35,0,0))
    pr=mat('pring',(.86,.86,.88),.2,coat=.6);bub('prg',[(.001,.0),(.075,.0),(.115,.022),(.118,.024),(.076,.007),(.001,.006)],pr,None,36).location=(-.20,-.11,zb+.008);sph('nsi',(-.20,-.11,zb+.030),.066,mat('nasi',(.92,.90,.84),.8,bump=.6,bscale=90),(1,1,.55),noise=.08);sph('tl',(-.165,-.165,zb+.062),.036,mat('telr',(.95,.93,.88),.35),(1.1,1.,.25),noise=.12);sph('kt',(-.165,-.167,zb+.071),.015,mat('ktel',(1,.45,.03),.3,coat=.6),(1,1,.55));sph('smb',(-.255,-.10,zb+.052),.022,mat('smbl',(.55,.03,.012),.35,coat=.4),(1.2,1,.5),noise=.2)
    daunan([(x,-.55,.42,.24) for x in(-1.1,-.75,.72,1.1)],.8,420,daunm('dpot',(.05,.17,.03),(.25,.42,.08)),4);[sph('bg',(x,-.72+.05*sn(x*9),.52+.12*sn(x*5)),.035,mat('bgm%d'%(i%2),((.85,.10,.22),(.90,.36,.62))[i%2],.6),(1,1,.6)) for i,x in enumerate((-1.2,-1.0,-.8,-.62,.62,.8,1.0,1.18))]
    sk=emp();mm=mat('sndk',(.75,.75,.78),.2,metal=.9);batang([(0,0,-.05),(0,-.004,.03),(0,0,.09)],.0045,.004,mm,8,sk);sph('sd',(0,0,.112),.022,mm,(.75,.32,1.15),par=sk);sph('nss',(0,-.008,.116),.017,mat('nasi',(.92,.90,.84),.8),(.8,.7,1.),par=sk,noise=.1);MV.append(sk);hadap(h,.06,.46,0,.17);muka((-1.1,-1.8,1.9),(0,.3,1.2),36,1.3);muka((1.5,-1.0,1.5),(0,.3,1.2),16,.7,(1,.55,.3));nb=[sph('nb',(0,0,-5),.0075,mat('nasi',(.92,.90,.84),.8),(1,.6,.7)) for _ in range(4)]
    def upd(t):
        T1=W('T1');m=mulut('T1')(t);ky=.5+.5*sn(t*17);a=st(t,.02,.20);uu=uk(h);R=uu['R'];c=uu['k'];mk=1-st(t,T1-.05,T1+.05);ak=st(t,W('T1')+W('D_T1')-.05,W('L_B2'));gm=.75*max(mk,ak)+.45
        ps={'hand.R':tgn(h,'.R',.30+.05*sn(t*14)*(1-mk),-.52,-.10+.16*(1-mk),(.9,.6,-.9),(.15,-.35,.9),(.6,-.6,.3)),'hand.L':tgn(h,'.L',.02,-.52,-.62,(1,.5,-.4),(-.5,-1,.0),(0,0,-1)),'curl.R':(.5,.85,.95,1,1),'curl.L':.2}
        pos(h,root=((0,-.05*a,.0-.10*(1-a)+.012*sn(t*17)*mk),(.10,0,-.05)),neck=(-.04,0,-.10*a),head=(-.06-.08*m,.10*sn(t*8.5)*(1-mk)*.6,-.18*a),gembung=gm*(.82+.18*ky),buka=max(.0,m*1.0,.14*mk*ky),o=.25*m,belo=.55*(1-ak)*a,naik=.75*a,senyum=.25*ak,mcx=.02*sn(t*17)*mk,merem=kedip(3,t+.9),look=(-.15,-.05),**ps)
        up();sk.matrix_world=M.Translation(bagian(h,'finger2-1.R' if 'finger2-1.R' in h.rest else 'wrist.R',h.TL['finger2-1.R']))@M.Rotation(.35,4,'Y')@M.Rotation(-.25,4,'X')
        for i,o in enumerate(nb):v,n=h.K.muka((-.30,.24,.36,-.12)[i],(-.44,-.62,-.36,-.74)[i]);o.location=bagian(h,'head',v+n*R*.01)
        geser((.16,-1.75,1.22),(.06,-1.40,1.26),(.0,.3,1.25),(.02,.3,1.29),st(t,0,W('L_B2')),42,mata(h),2.6,t,.005)
    return upd
@shotnya('B3')
def _():   # lari ke lapangan, Ucup ketinggalan
    kampung('sore');R,T,K,U=isi4();B=bola();lx=muka((-1.3,0,1.9),(0,1.5,.9),34,1.5);dbu=debu(10,(0,0,0),4,.05);vv=2.15
    def upd(t):
        y0=6.6-vv*t;q=mulut('U1')(t);kecil=dict(senyum=.95,naik=.35)
        hadap(K,.52,y0-.35,-.03);lari(K,t*13.5,1.,buka=.45,merem=kedip(1,t),**kecil);hadap(R,-.28,y0-.75,.03);lari(R,t*15+1,1.,buka=.5+.1*sn(t*8),merem=kedip(4,t),**{**kecil,**tgnkempit(R)});kempit(R,B)
        g=t*14.2+2;hadap(T,.30,y0+.45,0);lari(T,g,.85,buka=.4,gembung=.35+.2*sn(g*2),senyum=.6,naik=.4,cemas=.3)
        yu=y0+1.75-.25*t;ox=.62*sn(t*3.2);hadap(U,-.22+.10*sn(t*4),yu,.10*sn(t*7));al=dict(**{'hand.L':tgn(U,'.L',.18,-.88,.02+.12*sn(t*16),(.6,.2,-1),(0,-1,.2),(0,0,-1)),'hand.R':tgn(U,'.R',.18,-.88,.02-.12*sn(t*16),(.6,.2,-1),(0,-1,.2),(0,0,-1)),'curl.L':.05,'curl.R':.05})
        lari(U,t*19.5,.8,buka=max(.3,q),o=.3*q,cemas=.9,naik=.6,belo=.25,senyum=-.1,**al);dbu((t*1.6)%1.0,(-.2,yu+.35,.03));lx.location=(-1.3,y0-2.6,1.9)
        up();e=mata(U);w=st(t,.35,1.15);yc=3.0-.62*t;R.o.location.x-=.55*st(t,.4,1.3);K.o.location.x+=.45*st(t,.4,1.3);T.o.location.x+=.35*st(t,.6,1.5);geser((.25,yc,.72),(-.10,yc,.66),(.05,y0+.6,.92),(-.16,yu,.74),w,38-0*w,mata(R).lerp(e,w),2.0,t,.012)
    return upd
@shotnya('C1')
def _():   # sandal ditaruh jadi gawang, Tio kiper sok jago
    kampung('sore');mangga();T=tio();L=gawang(1.5,.72,0,k=(1,0));p0=[o.location.copy() for o in L];hadap(T,.0,2.0,0);muka((-1.3,-1.2,1.6),(0,1.8,.7),34,1.5);muka((1.7,3.2,1.6),(0,2,.8),30,.7,(1,.5,.22));d1=debu(7,p0[0],2,.035);d2=debu(7,p0[1],3,.035)
    def upd(t):
        for o,c,a,db in((L[0],p0[0],.32,d1),(L[1],p0[1],.72,d2)):
            v=min(1,max(0,t/a));o.location=c+V((0,-.35*(1-v),1.15*(1-v*v)));o.rotation_euler=(-5.5*(1-v),.6*(1-v),.25*(1 if o is L[1] else -1));x=t-a;db(x)
            if 0<x<.22:o.location.z+=.055*sn(x/.22*pi);o.rotation_euler[0]=.35*sn(x/.22*pi)
        tp=.5+.5*sn(t*13);gy=sn(t*6.5);u=uk(T);pk=lambda q,g:{'hand'+q:tgn(T,q,.02+.30*tp,-.60,-.12,(1,.2,-.6),(-g*0,-.6,.8),(-1,0,0)),'curl'+q:.12}
        pos(T,root=((.05*gy,0,-.13*u['T']-.02*tp),(.16,0,.10*gy)),spine=(.10,0,.06*gy),neck=(-.12,0,-.10*gy),head=(-.10,.10*gy,-.05*gy),senyum=.8,marah=.35,sipit=.25,buka=.25,look=(0,0),**{'foot.L':((u['hx']+.12,-.0,u['fz']+.03*max(0,gy)),(.6,-1,0),(0,0,.35)),'foot.R':((-u['hx']-.12,0,u['fz']+.03*max(0,-gy)),(-.6,-1,0),(0,0,-.35))},**pk('.L',1),**pk('.R',-1))
        up();w=st(t,.55,1.55);geser((-.55,-.55,.22),(-.10,-.95,.42),(-.25,1.5,.12),(0,1.95,.78),w,30,p0[0].lerp(mata(T),w),2.0,t,.008)
    return upd
def bolalari(B,P,t):   # P=[(t,x,y,z)] interpolasi + putaran
    from bisect import bisect
    i=max(0,min(len(P)-2,bisect([q[0] for q in P],t)-1));a,b=P[i],P[i+1];u=max(0,min(1,(t-a[0])/(b[0]-a[0])));p=V(a[1:]).lerp(V(b[1:]),u);B.location=p;j=sum((V(P[k+1][1:])-V(P[k][1:])).length for k in range(i))+(V(b[1:])-V(a[1:])).length*u;d=V(b[1:])-V(a[1:]);d.z=0
    if d.length>1e-4:putar(B,d,j)
    return p
@shotnya('C1b')
def _():   # main ramai, kamera rendah
    kampung('sore');mangga();bb=burung(9,(-3,36,14),5);R,T,K,U=isi4();B=bola();gawang(4.1,1.0,-.2,k=(1,0));muka((-1.8,-1.2,2.),(0,2,.8),52,1.8);dbu=debu(12,(0,0,0),7,.05)
    def upd(t):
        bb(t);s=t*2.3;pb=bolalari(B,[(0,-1.0,1.3,.12),(.7,-.2,1.75,.12),(1.3,.55,1.35,.12),(2.0,.95,2.2,.12),(3,1.5,2.8,.12)],t);dbu((t*1.3)%1.,(pb.x-.3,pb.y+.1,.03))
        for h,dx,dy,fr,sd,kk in((K,-.42,.22,14,0,{}),(R,-.80,.62,15.5,1,{}),(U,-1.30,-.15,19,2.4,dict(cemas=.4))):
            hadap(h,pb.x+dx+.06*sn(t*3+sd),pb.y+dy,1.35+.25*sn(t*2+sd));lari(h,t*fr+sd,.85,senyum=.9,buka=.5+.2*sn(t*7+sd),naik=.4,merem=kedip(sd,t),**kk)
        gy=sn(t*7);u=uk(T);hadap(T,-.2+.35*sn(t*2.6),3.95,-.15);pos(T,root=((0,0,-.12*u['T']+.05*abs(gy)),(.14,0,0)),head=(-.1,0,-.2),buka=.6,senyum=.5,belo=.4,naik=.5,**{'hand.L':tgn(T,'.L',.85,-.25,.25+.12*gy,(.4,.4,-1),(.4,-.2,1),(0,-1,0)),'hand.R':tgn(T,'.R',.85,-.25,.25-.12*gy,(.4,.4,-1),(.4,-.2,1),(0,-1,0)),'curl.L':.05,'curl.R':.05,'foot.L':((u['hx']+.12,0,u['fz']+.05*abs(gy)),(.6,-1,0),(0,0,.3)),'foot.R':((-u['hx']-.12,0,u['fz']+.05*abs(gy)),(-.6,-1,0),(0,0,-.3))})
        up();w=st(t,0,W('L_C1b'));geser((-.55,-1.9,.40),(.35,-1.7,.48),(-.50,2.1,.86),(.25,2.2,.88),w,31,mata(K),3.2,t,.012)
    return upd
@shotnya('C2')
def _():   # Dika gocek, Ucup kegocek muter
    kampung('sore');mangga();K,U=dika(),ucup();B=bola();muka((-1.4,-1.2,1.9),(0,1.6,.9),38,1.5);muka((1.7,3.0,1.8),(0,1.6,.9),30,.7,(1,.5,.22));dbu=debu(9,(0,0,0),7,.045)
    def upd(t):
        zz=sn(t*6.6);y=2.6-.62*t;xb=.05+.20*zz;m=mulut('D1')(t);B.location=(xb,y-.36,.108+tanahz(0,1.4));putar(B,(cs(t*6.6),-.6,0),t*2.6+.2*zz);u=uk(K);hadap(K,.10*zz+.08,y,-.16*zz);q=u['T']
        a=max(0,zz);b=max(0,-zz)
        pos(K,root=((-.05*zz,0,-.09*q-.02*abs(cs(t*13))),(.16,0,.18*zz)),spine=(.12,0,-.22*zz),neck=(-.12,0,.08*zz),head=(-.05,.10*zz,.06*zz),senyum=.9,buka=max(.18,m*.9),sipit=.35,naik=.0,**{'naik.L':.9,'marah.R':.4},merem=kedip(5,t),look=(.1*zz,-.05),
          **{'foot.L':((u['hx']+.03+.05*b,-.10*q-.20*q*a,u['fz']+.10*q*abs(sn(t*6.6+.8))),(.3,-1,0),(.2,0,.35*a)),'foot.R':((-u['hx']-.03-.05*a,-.10*q-.20*q*b,u['fz']+.10*q*abs(cs(t*6.6+.8))),(-.3,-1,0),(.2,0,-.35*b)),'hand.L':tgn(K,'.L',.62,-.12-.2*zz,-.40+.12*zz,(.6,1,-.4),(.5,-.5,-.2),(0,0,-1)),'hand.R':tgn(K,'.R',.62,-.12+.2*zz,-.40-.12*zz,(.6,1,-.4),(.5,-.5,-.2),(0,0,-1)),'curl.L':.25,'curl.R':.25})
        w=st(t,.75,1.55);hadap(U,-.72+.18*w,2.25-.55*t,.9*(1-w)+w*(6.28+.4));uu=uk(U);g=t*15
        if t<.75:lari(U,g,.7,buka=.3,marah=.4,senyum=.4)
        else:pos(U,root=((0,0,-.02),(.10*sn(t*9),.16*sn(t*12),0)),head=(0,.22*sn(t*11),0),belo=.9,buka=.35,o=.8,naik=.8,look=(.4*sn(t*12),.3*cs(t*12)),**{'hand.L':tgn(U,'.L',.8,-.1,-.1+.2*sn(t*13)),'hand.R':tgn(U,'.R',.8,-.1,-.1-.2*sn(t*13))})
        dbu((t*1.5)%1.,(xb,y,.03));up();geser((.45,-1.35,.55),(.20,-1.55,.72),(-.02,2.0,.86),(-.10,1.5,.80),st(t,0,W('L_C2')),32,mata(K),2.2,t,.012)
    return upd
@shotnya('C3')
def _():   # Riki teriak, dekat
    kampung('sore');h=riki();muka((-1.1,-.9,1.7),(0,1.5,1.0),26,1.1);muka((1.3,2.6,1.6),(0,1.5,1.0),30,.6,(1,.5,.22));hadap(h,0,1.5,-.12)
    def upd(t):
        m=mulut('R2')(t);j=abs(sn(t*8));u=uk(h);pos(h,root=((0,0,.05*j),(.06,0,.05*sn(t*8))),neck=(-.06,0,-.10),head=(-.05-.10*m,.06*sn(t*8),-.05),buka=max(.25,m),senyum=.55,belo=.6,naik=.85,merem=0,look=(-.2,0),**{'hand.R':tgn(h,'.R',.30,-.75-.08*sn(t*16),.10,(.8,.2,-1),(-.15,-1,.12),(0,0,-1)),'curl.R':(.6,.0,.95,1,1),'hand.L':tgn(h,'.L',.40,-.28,.34+.12*sn(t*16),(1,.3,-.6),(0,-.2,1),(-.6,-.6,0)),'curl.L':(.8,1,1,1,1)},**{'foot.L':((u['hx']+.03,0,u['fz']+.05*j),(.2,-1,0),(.3*j,0,.2)),'foot.R':((-u['hx']-.03,0,u['fz']+.05*j),(-.2,-1,0),(.3*j,0,-.2))})
        up();geser((-.42,-.62,.92),(-.30,-.30,.98),(.0,1.5,1.04),(.02,1.5,1.06),st(t,0,W('L_C3')),42,mata(h),1.8,t,.010)
    return upd
@shotnya('C4')
def _():   # Dika menendang, bola melambung lewat kamera
    kampung('sore');K,R=dika(),riki();B=bola();muka((-1.5,-1.0,1.6),(0,1.8,.8),40,1.5);muka((1.7,3.1,1.8),(0,1.8,.9),30,.7,(1,.5,.22));dbu=debu(11,(0,1.15,.04),9,.05);z0=.108+tanahz(0,1.2);tk=W('tendang')
    def upd(t):
        u=uk(K);q=u['T'];v=(t-tk);a=st(t,.0,tk-.10);k=st(t,tk-.10,tk+.10);hh=st(t,tk+.15,tk+.7)
        fy=.42*a-1.10*k+.62*hh;fz=.30*a*(1-k)+.62*k*st(t,tk,tk+.12)*(1-hh);hadap(K,.10,1.62-.12*k,-.08);pos(K,root=((.03,-.03*k,-.05*q),(-.10*a+.22*a*(1-k)-.22*k*(1-hh),0,-.35*a+.55*k)),spine=(.08,0,.3*a-.45*k),neck=(-.05,0,0),head=(.10*(1-k)-.35*hh,0,-.05),marah=.8*(1-hh),buka=.30+.45*k,senyum=.35,belo=.4*k,naik=.8*hh,look=(0,-.3*(1-k)+.5*hh),
          **{'foot.L':((u['hx']*.8+.02,.02,u['fz']),(.2,-1,0),(0,0,.1)),'foot.R':((-u['hx']*.7,fy*q,u['fz']+fz*q),(-.1,-1,.1),(.9*a*(1-k)-.35*k*(1-hh),0,0)),'hand.L':tgn(K,'.L',.75,-.55*a+.2*k,.05,(.6,.8,-.6)),'hand.R':tgn(K,'.R',.60,.30*a-.5*k,-.30,(.6,1,-.4)),'curl.L':.2,'curl.R':.3})
        if v<0:B.location=(0,1.13,z0)
        else:B.location=(.75*v*1.6,1.13-4.4*v,z0+4.6*v-2.*v*v);putar(B,(0,-1,0),v*3.5)
        dbu(v);uu=uk(R);hadap(R,-.72,2.7,.1);lp=max(0,sn(max(0,v)*9))*.10;pos(R,root=((0,0,lp),(0,0,0)),buka=.35+.4*(v>0),senyum=.7,naik=.8,belo=.4,head=(-.35*hh,0,0),look=(0,.4*hh),**{'hand.L':tgn(R,'.L',.55,-.2,.55*st(t,tk,tk+.25)-.3,(1,.4,-.5),(0,0,1),(0,-1,0)),'hand.R':tgn(R,'.R',.55,-.2,.55*st(t,tk,tk+.25)-.3,(1,.4,-.5),(0,0,1),(0,-1,0)),'foot.L':((uu['hx']+.02,0,uu['fz']+lp),(.2,-1,0),(0,0,.2)),'foot.R':((-uu['hx']-.02,0,uu['fz']+lp),(-.2,-1,0),(0,0,-.2))})
        up();geser((.30,-1.05,.26),(.22,-1.15,.34),(0,1.5,.62),(.12,1.6,1.02),st(t,tk-.05,tk+.45),27,B.location.lerp(mata(K),st(t,tk,tk+.1)) if v<.1 else mata(K),2.2,t,.014)
    return upd
@shotnya('C5')
def _():   # dari atas pohon: empat muka mendongak, Riki melempar sandal
    langit('sore');tanahlap('sore');R,T,K,U=isi4();daunan([(-.80,2.0,3.05,.42),(.95,2.15,2.85,.40),(.75,.95,3.3,.3)],1.25,420,daunm('dmg0',(.05,.14,.025),(.22,.40,.06)),3);s=sandalj(SDL[1],1.35);muka((-.6,.2,3.4),(0,1.5,1),70,1.6);tl=W('lempar')
    def upd(t):
        for h,x,y,rz,sd in((R,-.02,1.95,.0,1),(T,.66,2.10,-.25,2),(K,-.58,2.45,.12,3),(U,.30,1.30,-.1,4)):
            hadap(h,x,y,rz);k=dict(root=((0,0,0),(-.06,0,0)),neck=(-.40,0,0),head=(-.42+.03*sn(t*3+sd),.10*sn(t*2.1+sd),.05*sn(t*2+sd)),look=(0,.26),naik=.6,cemas=.35 if h is not K else 0,buka=.28 if h in(T,U) else .12,o=.7,belo=.35,merem=kedip(sd,t))
            if h is T:k.update({'hand.R':tgn(h,'.R',.3,-.55,.50,(1,.2,-.4),(-.3,-.3,1),(0,-.3,-1)),'curl.R':.1})
            if h is R:
                a=st(t,.35,tl-.15);b=st(t,tl-.15,tl+.05);k.update(marah=.7,cemas=0,naik=0,buka=.1+.4*b,o=0,senyum=.1,spine=(-.10*a+.25*b,0,-.35*a+.6*b));k['hand.R']=tgn(h,'.R',.45-.25*b,.30*a-.75*b,.35+.35*b,(1,.5,-.2),(0,-.2,1),(0,-1,.2));k['curl.R']=.75-.6*st(t,tl,tl+.1)
            pos(h,**k)
        up();g=bagian(R,'wrist.R',R.TL['finger3-1.R'])
        if t<tl:s.matrix_world=M.Translation(g+V((0,-.03,.07)))@M.Rotation(-1.2,4,'X');R._g=g.copy()
        else:v=(t-tl)/.42;g=getattr(R,'_g',g);s.matrix_world=M.Translation(g.lerp(V((.42,1.05,3.65)),v))@M.Rotation(v*7,4,'X')
        geser((.05,.55,3.05),(.03,.62,2.92),(.03,1.95,1.05),(.03,1.95,1.08),st(t,0,1.6),30,mata(R),3.,t,.010)
    return upd
@shotnya('C6')
def _():   # sandal kena bola, bola jatuh, sandalnya nyangkut
    kampung('sore');mangga();B=bola();s=sandalj(SDL[1],1.35);D_=V(DHN[0]);b0=D_+V((.03,.02,.10));tk=W('kena');muka((.9,1.3,2.1),D_,22,.8);jd=debu(1,(0,0,-9),1,.01);dl=daunan([(0,0,0,.25)],1.2,46,daunm('dmg0',(.05,.14,.025),(.22,.40,.06)),8);rg=random.Random(4);jt=[(daunan([(0,0,0,.01)],1.1,2,daunm('dmg0',(.05,.14,.025),(.22,.40,.06)),20+i),rg.uniform(-.35,.35),rg.uniform(-.3,.3),rg.random()*6) for i in range(7)];dl.location=D_+V((.22,.12,.12))
    def upd(t):
        v=t-tk;a=min(1,t/tk);S0=V((D_.x-.50,D_.y-1.6,1.25))
        if v<0:s.location=S0.lerp(D_+V((-.02,-.05,.03)),a);s.rotation_euler=(-9*(1-a)+.9,.4,.6);B.location=b0
        else:
            w=math.exp(-3.2*v)*sn(v*15);s.location=D_+V((-.02,-.05,.03))*math.exp(-9*v);s.rotation_euler=(.9+.55*w,.4+.25*w,.6);f=max(0,v);B.location=b0+V((-.30*f,-.38*f,.5*f-4.2*f*f));B.rotation_mode='XYZ';B.rotation_euler=(5*f,2*f,0)
        for o,x,y,k in jt:q=max(0,v);o.location=(0,0,-5) if v<0 else D_+V((x*(.4+q)+.06*sn(q*6+k),y*(.4+q),.15-.42*q));o.rotation_euler=(q*3+k,q*2,k)
        dl.rotation_euler=(.10*math.exp(-3*max(0,v))*sn(max(0,v)*17),0,0);geser((1.45,.95,1.55),(1.55,1.18,1.72),D_+V((0,0,.03)),D_+V((0,0,.02)),st(t,0,W('L_C6')),44,D_,2.2,t,.012)
    return upd
@shotnya('C7')
def _():   # Tio panik
    kampung('sore');T,U=tio(),ucup();muka((-1.1,-.9,1.7),(0,1.6,.95),30,1.1);muka((1.4,2.8,1.7),(0,1.6,1.),30,.6,(1,.5,.22));hadap(T,0,1.6,0);hadap(U,-.66,2.3,.3)
    def upd(t):
        m=mulut('T2')(t);a=st(t,.02,.22);tl=W('T2')+W('D_T2')*.33;b=st(t,tl,tl+.18);e=st(t,W('L_C7')-.4,W('L_C7'));j=.035*abs(sn(t*15))*a
        k=dict(dikepala(T,'.L',.02*sn(t*18)))
        if b>.02:k['hand.R']=tgn(T,'.R',.18,-.62,.52*b+.06*sn(t*20),(.9,.3,-.8),(-.05,-.55,.9),(0,-.6,-.6));k['curl.R']=(.6,.0,.95,1,1)
        else:k.update(dikepala(T,'.R',.02*sn(t*18)))
        pos(T,root=((0,0,j-.02),(-.04,0,.05*sn(t*15))),neck=(-.14,0,.0),head=(-.16-.06*m,.07*sn(t*17)*a,0),buka=max(.30*a,m),o=.25*(1-m),belo=1*a,naik=.9*a,cemas=.9*b,senyum=-.35*b,look=(-.05,.26*a),**k)
        pos(U,root=((0,0,0),(-.05,0,0)),neck=(-.25,0,0),head=(-.25,.10*sn(t*4),0),look=(0,.4),buka=.12+.35*e,senyum=.2+.7*e,naik=.5,o=.4*(1-e),**{'hand.L':tgn(U,'.L',-.02,-.42,.12,(1,.2,-.8),(-.4,-.1,1),(0,1,0)),'curl.L':.3})
        up();x=st(t,0,.35)*.6+.4*st(t,.3,W('L_C7'));geser((.12,-1.55,1.02),(.02,-.72,1.0),(0,1.6,.98),(-.02,1.6,1.03),x,37,mata(T),1.9,t,.012)
    return upd
def ngakak(h,t,sd,**k):   # tertawa: badan berguncang
    g=t*17+sd;n=abs(sn(g*.5));d=dict(root=((0,0,-.02+.02*n),(.05+.05*sn(t*2+sd),0,.05*sn(t*2.3+sd))),spine=(.10+.05*n,0,0),neck=(-.10,0,0),head=(-.22+.07*n+.10*sn(t*1.8+sd),.10*sn(t*2.1+sd),0),senang=1,senyum=1,buka=.72+.28*n,naik=.5);d.update(k);pos(h,**d)
@shotnya('C8')
def _():   # semua ketawa, Ucup sampai guling
    kampung('sore');mangga();bb=burung(7,(-5,38,13));R,T,K,U=isi4();muka((-1.6,-1.3,1.9),(0,1.6,.8),50,1.7);muka((1.9,3.2,1.8),(0,1.8,.9),36,.8,(1,.5,.22))
    def upd(t):
        bb(t);hadap(K,-.62,2.15,.20);hadap(R,.02,1.9,-.05);hadap(T,.66,1.95,-.28)
        ngakak(K,t,1,**{'hand.L':tgn(K,'.L',-.05,-.42,-.62,(1,.3,-.2),(-1,-.1,0),(0,1,0)),'hand.R':tgn(K,'.R',-.05,-.42,-.58,(1,.3,-.2),(-1,-.1,0),(0,1,0)),'spine':(.34+.06*sn(t*8),0,0)})
        ngakak(R,t,2.2,**{'hand.R':tgn(R,'.R',.28,-.70,.02,(1,.2,-.6),(.2,-1,.1),(0,0,-1)),'curl.R':(.6,0,.95,1,1),'hand.L':tgn(R,'.L',-.05,-.42,-.60,(1,.3,-.2),(-1,-.1,0),(0,1,0)),'head':(-.12+.06*sn(t*9),.10*sn(t*4),-.30)})
        s=st(t,.75,1.35);k=dikepala(T,'.L',0);g=lambda q:tgn(T,q,.02,-.45,-.58,(1,.3,-.2),(-1,-.1,0),(0,1,0))
        if s<.5:pos(T,**{**k,**dikepala(T,'.R',0)},head=(-.1,.05*sn(t*9),.2),cemas=.8*(1-s),marah=.0,buka=.25+.2*s,senyum=-.3+1.*s,gembung=.7*s,naik=.4,look=(.3,.2))
        else:ngakak(T,t,3.7,**{'hand.L':g('.L'),'hand.R':g('.R')})
        uu=uk(U);U.o.location=(.02+.04*sn(t*5),1.02,.075);U.o.rotation_euler=(-pi/2+.02*sn(t*17),.25*sn(t*3.4),1.25);kk=sn(t*13);U.pose({'neck':(.18,0,0),'head':(.12+.05*sn(t*17),.1*sn(t*4),.35),'spine':(.18,0,0),'hand.L':tgn(U,'.L',-.05,-.40,-.55,(1,.3,-.2),(-1,-.1,0),(0,1,0)),'hand.R':tgn(U,'.R',.0,-.42,-.50,(1,.3,-.2),(-1,-.1,0),(0,1,0)),'curl.L':.3,'curl.R':.3,'foot.L':((uu['hx'],-.42*uu['T'],uu['hz']-(.62+.12*kk)*uu['T']),(.2,-1,.2),(-.5,0,0)),'foot.R':((-uu['hx'],-.42*uu['T'],uu['hz']-(.62-.12*kk)*uu['T']),(-.2,-1,.2),(-.5,0,0)),'senang':1,'senyum':1,'buka':.75+.25*abs(sn(t*9)),'naik':.5})
        up();geser((.10,-2.05,.72),(.0,-1.6,.76),(0,1.9,.76),(0,1.8,.74),st(t,0,W('L_C8')),30,mata(R),3.4,t,.007)
    return upd
if os.path.exists(RT+'adegan2.py'):exec(compile(open(RT+'adegan2.py').read(),'adegan2','exec'))
upd=LAPS[sys.argv[1]]()
