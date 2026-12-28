"""Babak magrib, hilang satu-satu, dan dewasa"""
def tempel(o,h,tl,p,e=(0,0,0)):o.matrix_world=h.o.matrix_world@h.pm[tl]@h.rest[tl].inverted()@M.Translation(V(p))@Euler(e).to_matrix().to_4x4()
def goresan(P,m,r=.012):batang([(x,y,tanahz(x,y)+.010) for x,y in P],r,r,m,6)
def tulistanah(x,y,s=.42):   # "4 - 4" digores di tanah, dibaca dari -y
    m=mat('grs',(.055,.022,.010),1);m2=mat('grs2',(.62,.33,.17),1)
    for g in(-1,1):
        c=x+g*s*.78
        for mm,d,r in((m2,.010,.013),(m,0,.012)):goresan([(c+.10*s+d,y+.5*s-d),(c-.32*s+d,y-.10*s-d),(c+.34*s+d,y-.12*s-d)],mm,r);goresan([(c+.10*s+d,y+.18*s-d),(c+.09*s+d,y-.52*s-d)],mm,r)
    goresan([(x-.18*s,y),(x+.18*s,y+.01)],m)
def hpn(par=None,k=1.,terang=3.,wrn=(.45,.70,1)):   # HP, layar menghadap -y
    e=emp();e.parent=par;box('hp',(0,0,0),(.078*k,.0085*k,.165*k),mat('hpb',(.02,.022,.028),.25,coat=.6),.004,par=e);box('hpl',(0,-.0050*k,0),(.072*k,.001*k,.156*k),NS('hpl%s'%terang,wrn,terang),0,par=e);box('km',(.022*k,.0055*k,.060*k),(.024*k,.003*k,.034*k),mat('hpk',(.05,.05,.06),.2),.003,par=e);MV.append(e);return e
def jalanan(w='kelabu',ny=.9):
    langit(w);tanahlap(w,0,9000,(-9,9,-5,18));box('asp',(0,14,-.02),(3.2,46,.10),mat('aspl',(.16,.145,.15),.9,noise=.25,scale=6,bump=.4,bscale=40),0)
    for i,(x,y,c) in enumerate(((-5.2,3.0,0),(-5.4,8.4,6),(-5.2,14,2),(5.2,1.6,3),(5.3,7.0,5),(5.2,12.6,1))):rumahkp(x,y,pi/2 if x<0 else -pi/2,4.2,3.2,2.4,c,ny)
    masjid(-3.5,34,1.,ny+1);T_=[tiang(-2.3,-2),tiang(-2.3,7),tiang(-2.3,16),tiang(-2.3,27)];[kabel(a_,b_,.35) for a_,b_ in zip(T_,T_[1:])]
    for i,(x,y,hh,c) in enumerate(((-7,11,7,.6),(7,10,7.5,-.7),(-6.5,20,8,.6),(6,19,8.4,-.6),(3.5,29,8,.4))):kelapa(x,y,hh,1.15,c,i)
    for i,(x,y) in enumerate(((-3.1,5.9),(3.2,4.4),(3.1,10.4),(-3.2,11.5))):pisang(x,y,.95,i)
    daunan([(g*(2.0+.15*sn(y*3)),y,.18,.30) for g in(-1,1) for y in np.arange(2,20,1.4)],.8,3600,daunm('dsmk',(.035,.11,.02),(.18,.30,.05)),9)
@shotnya('D1')
def _():   # skor di tanah lalu empat punggung menghadap masjid
    kampung('senja');mangga();bb=burung(11,(-9,36,11),6);R,T,K,U=isi4();B=bola();B.location=(.98,1.35,.108+tanahz(.98,1.35));tulistanah(.0,.62,.42);batang([(.42,.30,tanahz(.42,.3)+.02),(.60,.62,tanahz(.6,.62)+.02)],.010,.007,mat('kykp',(.22,.10,.045),.6));muka((-2.0,-.6,1.8),(0,1.8,.8),26,1.6,(1,.62,.42));muka((-1.8,5.5,2.3),(0,2,1.),90,1.8,(1,.42,.16))
    def upd(t):
        bb(t);tg=2.1
        for h,x,y,sd,rz in((K,-.62,2.30,1,.05),(R,-.06,2.05,2,-.05),(T,.52,2.15,3,-.12),(U,-.98,1.75,4,.25)):
            a=st(t,tg-.05+.12*sd,tg+.55+.12*sd);hadap(h,x,y,pi*(.55+.45*a)+rz if sd%2 else -pi*(.55+.45*a)+rz);n=sn(t*5.5+sd)*(1-.7*a);pos(h,root=((0,0,.008*n),(.05*(1-a),0,0)),spine=(.03*n+.10*(1-a),0,0),neck=(-.08*a,0,0),head=(-.12*a,.03*sn(t+sd),.35*(1-a)*(1 if sd%2 else -1)),senyum=.6,buka=.3*(1-a),merem=kedip(sd,t))
        up();q=st(t,.7,3.0);geser((.02,-.62,1.05),(.10,-1.65,.62),(0,.75,.02),(-.15,2.6,1.42),q,30,V((0,.55,.02)).lerp(V((-.1,2.0,.8)),q),2.2,t,.006)
    return upd
@shotnya('D2')
def _():   # Emak Tio di pagar, bawa centong
    kampung('senja');E_=emaktio();muka((-1.2,2.8,1.9),(0,5.6,1.2),34,1.2,(1,.68,.42));muka((1.6,7.4,2.0),(0,5.6,1.4),36,.8,(1,.45,.18));ct=emp();mm=mat('ctg',(.55,.30,.13),.6);batang([(0,0,-.08),(0,0,.06),(0,0,.17)],.010,.008,mm,8,ct);sph('c2',(0,-.004,.205),.040,mm,(.85,.28,1.15),par=ct);MV.append(ct);pg=mat('pgbb',(.42,.27,.13),.85,noise=.25,scale=8)
    for x in np.arange(-2.2,2.3,.15):cyl('pb',(x,5.05+.01*sn(x*9),.38+.03*sn(x*31)),.022,.80,pg,bev=0,N=6)
    [batang([(-2.3,5.02,z),(2.3,5.02,z+.02)],.016,.016,pg,6) for z in(.28,.62)]
    def upd(t):
        m=mulut('E1')(t);u=uk(E_);hadap(E_,.02,5.55,.10);v=sn(t*11);k=corong(E_,'.L');k['hand.R']=tgn(E_,'.R',.34,-.40,.38+.13*v,(1,.3,-.5),(-.1,-.25,1),(.6,-.7,0));k['curl.R']=(.5,.95,1,1,1)
        pos(E_,root=((0,0,.012*abs(v)),(.10*m,0,.04*v)),neck=(-.06,0,.0),head=(-.04-.12*m,.05*v,.04),buka=max(.12,m),o=.3*m,marah=.55,naik=.2,senyum=.05,belo=.3*m,merem=kedip(6,t),look=(-.1,-.05),**k);up();tempel(ct,E_,'wrist.R',E_.TL['finger3-1.R']+V((0,-.02,-.01)),(0,0,0));q=bagian(E_,'wrist.R',E_.TL['finger3-1.R']);ct.matrix_world=M.Translation(q+V((0,-.03,.0)))@M.Rotation(.35*v-.15,4,'Y')
        geser((-.25,2.75,1.10),(-.08,3.25,1.18),(.0,5.5,1.16),(0,5.5,1.24),st(t,0,W('L_D2')),40,mata(E_),2.2,t,.007)
    return upd
@shotnya('D3')
def _():   # "Besok lanjut ya" - "Besok!"
    kampung('senja');mangga();R,T,K,U=isi4();B=bola();muka((-1.5,-1.0,1.8),(0,1.7,.9),40,1.5,(1,.66,.42));muka((1.8,3.4,2.0),(0,1.8,1.),60,1.,(1,.42,.18))
    def upd(t):
        md=mulut('D2')(t);tb=W('besok');mb=mulut('R3',tb)(t);a=st(t,tb-.12,tb+.12);j=.07*max(0,sn((t-tb)*8.5))*(t>tb)
        hadap(K,-.52,2.15,.25+.35*st(t,.0,.5));pos(K,root=((0,0,j),(0,0,0)),neck=(0,0,.10),head=(-.05-.05*md,.12,.12),buka=max(.16,md,mb),senyum=.85,naik=.5,senang=.0+.8*(t>tb+.35),merem=kedip(1,t),look=(.2,0),**dadah(K,'.R',t,.45))
        for h,x,y,rz,sd,q in((R,.10,1.85,-.25,2,'.L'),(T,.62,2.15,-.35,3,'.R'),(U,.30,1.15,-.30,4,'.R')):
            hadap(h,x,y,rz);uu=uk(h);k={}
            if h is R:k.update(tgnkempit(h))
            hg=tgn(h,q,.22,-.12,.78,(1,.3,.1),(0,0,1),(0,-1,0));nn=tgn(h,q,.28,-.13,-.88);z=j*(1+.25*sd*.3)
            k['hand'+q]=tuple(lp3(x1,x2,a) for x1,x2 in zip(hg[:1],hg[:1])) if 0 else ((lp3(nn[0],hg[0],a),hg[1],hg[2],hg[3]) if a>.05 else nn);k['curl'+q]=.8
            pos(h,root=((0,0,z),(0,0,0)),neck=(-.05,0,-.15*(1-a)),head=(-.08-.10*a,.06*sn(t*5+sd),-.22*(1-a)),buka=max(.10,mb*a),senyum=.9,naik=.4+.3*a,senang=1.*(t>tb+.3),merem=kedip(sd,t),look=(-.4*(1-a),.1),**{**k,'foot.L':((uu['hx']+.02,0,uu['fz']+z),(.2,-1,0),(2*z,0,.2)),'foot.R':((-uu['hx']-.02,0,uu['fz']+z),(-.2,-1,0),(2*z,0,-.2))})
        kempit(R,B);up();geser((-.10,-1.95,.88),(.05,-1.55,.88),(-.12,2.0,.95),(.12,1.9,.92),st(t,0,W('L_D3')),31,mata(K).lerp(mata(R),a),2.6,t,.007)
    return upd
@shotnya('D4')
def _():   # pulang ke arah masing-masing, kamera naik
    kampung('senja');bb=burung(9,(-5,34,12),4);R,T,K,U=isi4();B=bola();tulistanah(0,.35,.40);muka((-2.4,6.0,3.0),(0,3,.6),190,2.2,(1,.42,.17));muka((-1.8,-1.5,2.5),(0,2,.5),46,2.,(1,.60,.45));dbu=debu(8,(0,0,0),7,.045)
    def upd(t):
        bb(t)
        for h,x,y,dx,dy,fr,sd in((K,-.9,2.4,-.92,.75,14,1),(T,.8,2.6,.62,1.0,13.5,2),(U,-.25,2.2,-.12,1.0,19,3)):v=(1.95 if h is not U else 1.7);n=math.hypot(dx,dy);hadap(h,x+dx/n*v*t,y+dy/n*v*t,math.atan2(dx/n,-dy/n));lari(h,t*fr+sd,.9,senyum=.8,**({'hand.R':tgn(h,'.R',.4+.1*sn(t*12),-.1,.75)} if sd==1 else {}))
        dbu((t*1.4)%1.,(-.3+.1*t,2.0+1.5*t,.05));s=st(t,.35,1.1);b_=st(t,1.35,1.95);hadap(R,.20+.28*max(0,t-.5)*(1-b_*.6),1.35+.62*max(0,t-.45)*(1-.35*b_),pi-.35+.95*b_*-1)
        jalan(R,t*8.5,.22*(1-b_),**{**tgnkempit(R)},neck=(0,0,-.30*b_),head=(0,0,-.55*b_),senyum=.7,merem=kedip(1,t));kempit(R,B);up();q=st(t,0,W('L_D4'));geser((.05,-2.0,.75),(.0,-2.7,1.65),(0,2.6,.95),(.0,3.2,1.35),q,29,mata(R),3.4,t,.006)
    return upd
@shotnya('E0')
def _():   # besoknya: lapangan kosong, Riki datang sendiri
    kampung('kelabu');mangga();h=riki();B=bola();gawang(3.3,.62,.1,k=(0,0));muka((-1.8,-1.5,2.2),(0,1.6,.8),36,1.8,(.90,.88,1))
    def upd(t):
        x=st(t,0,1.1);hadap(h,.10,1.95-.35*x,0);lk=.55*sn(min(1,max(0,(t-1.1)/.8))*pi)-.55*sn(min(1,max(0,(t-1.9)/.9))*pi);s=st(t,1.5,2.8);n=sn(t*1.8)
        if t<1.1:jalan(h,t*8,.18,**tgnkempit(h),senyum=.6,naik=.4,merem=kedip(1,t))
        else:pos(h,root=((0,0,.004*n),(.02*s,0,0)),spine=(.05*s,0,.15*lk),neck=(.04*s,0,.4*lk),head=(.05*s,0,.5*lk),senyum=.6-.85*s,naik=.4*(1-s),cemas=.7*s,merem=kedip(1,t),look=(.5*lk,-.1*s),**tgnkempit(h))
        kempit(h,B);up();geser((.0,-2.6,.95),(.0,-3.35,1.15),(0,1.7,.95),(0,1.9,1.25),st(t,0,W('L_E0')),32,mata(h),3.,t,.005)
    return upd
def ransel(h,k=1.,col=(.10,.13,.34)):   # tas les kebesaran
    e=emp();m=mat('rnsl',col,.85,bump=.2,bscale=60);m2=mat('rnsl2',(.85,.36,.08),.7);box('rb',(0,0,0),(.27*k,.17*k,.38*k),m,.06*k,par=e);box('rk',(0,.095*k,-.06*k),(.21*k,.07*k,.19*k),m,.03*k,par=e);box('rs',(0,.133*k,.018*k),(.17*k,.008*k,.012*k),m2,.002,par=e);sph('gk',(.05*k,.14*k,-.02*k),.016*k,m2,par=e);batang([(-.05*k,-.0,.19*k),(0,0,.23*k),(.05*k,0,.19*k)],.009,.009,m,6,e);MV.append(e);return e
def talitas(h,e,k=1.):
    u=uk(h);m=mat('rnsl2',(.85,.36,.08),.7);o=[]
    for g in(-1,1):
        P=[];x=g*u['s'].x*.62
        for i in range(12):a=i/11;z=u['s'].z+.055-.30*a if a>.2 else u['s'].z+.05+.02*sn(a*5*pi/2);y=(-.03+.0*a) if a<.1 else 0;P.append((x*(1+.12*a),z))
        T_=[]
        for i,(xx,z) in enumerate(P):r_=h.bv.ray_cast(V((xx,-1,z)),V((0,1,0)));T_.append(V((xx,(r_[0].y if r_[0] else -.05)-.030,z)))
        o.append(T_)
    return o
@shotnya('E1')
def _():   # Dika mau les
    jalanan('kelabu');R,K=riki(),dika();B=bola();rs=ransel(K,1.25);muka((-1.5,-.8,1.9),(-.2,2.2,.9),40,1.4,(.95,.90,1));muka((1.6,3.5,2.),(0,2,1),30,1,(1,.70,.5))
    def upd(t):
        mr=mulut('R4')(t);md=mulut('D3')(t);T1=W('D3');T2=T1+W('D_D3');a=st(t,.0,.45);g=st(t,T2-.25,T2+.15);w=max(0,t-T2+.1);s=st(t,T1+.3,T2+.2)
        hadap(R,-.34,2.35-.35*a,.16);k=tgnkempit(R)
        if t<.4:jalan(R,t*11,.2,**k,senyum=.9,buka=max(.3,mr),naik=.5)
        else:pos(R,root=((0,0,.025*abs(sn(t*9))*(1-s)),(0,0,0)),neck=(-.06+.05*s,0,.06),head=(-.08+.10*s,.06*(1-s),.10+.25*st(t,T2,T2+.6)),buka=max(.22*(1-s),mr),senyum=.95-1.25*s,naik=.6*(1-s),cemas=.8*s,merem=kedip(1,t),look=(.25,.12-.25*s),**k)
        kempit(R,B);x=.42+.12*w+.55*w*w;hadap(K,x,1.62-1.0*w,pi*(1-.18)-(2.0*g));hd=.75*st(t,.25,.55)*(1-g)
        if w<=0:pos(K,root=((0,0,-.01),(.10,0,0)),spine=(.10,0,.25*hd),neck=(-.06,0,.25*hd),head=(.02,-.08,.4*hd),buka=md*.8,cemas=.5,senyum=.1,merem=kedip(4,t),look=(.4*hd,-.1),**{'hand.L':tgn(K,'.L',-.10,-.40,-.12,(1,.4,-.8),(-.3,-.2,1),(0,1,0)),'hand.R':tgn(K,'.R',-.10,-.40,-.12,(1,.4,-.8),(-.3,-.2,1),(0,1,0)),'curl.L':.9,'curl.R':.9})
        else:jalan(K,w*8,.24,neck=(.05,0,0),cemas=.4,senyum=-.1,merem=kedip(4,t),**{'hand.L':tgn(K,'.L',-.10,-.40,-.12,(1,.4,-.8),(-.3,-.2,1),(0,1,0)),'hand.R':tgn(K,'.R',-.10,-.40,-.12,(1,.4,-.8),(-.3,-.2,1),(0,1,0)),'curl.L':.9,'curl.R':.9})
        up();uu=uk(K);tempel(rs,K,'spine03',(0,.215,uu['s'].z-.10));geser((.05,-.75,1.02),(-.12,-.45,.98),(.02,2.0,.98),(-.24,2.0,.95),st(t,0,W('L_E1')),33,mata(R),2.3,t,.006)
    return upd
def mobil(col=(.62,.64,.68)):   # belakang mobil keluarga, menghadap jauh (+y maju)
    e=emp();m=mat('mbl',col,.28,metal=.35,coat=1.);h_=mat('mblh',(.015,.015,.018),.35,coat=.5);kr=mat('krm',(.8,.8,.82),.12,metal=1);mr=NS('lmr',(1,.03,.015),2.6);jk=mat('jokm',(.24,.22,.23),.9)
    box('bw',(0,1.9,.62),(1.68,3.8,.62),m,.09,par=e);box('ap',(0,1.7,1.74),(1.40,2.7,.07),m,.03,par=e)
    for g in(-1,1):
        box('pl',(g*.70,.12,1.32),(.13,.16,.86),m,.03,par=e,rot=(0,-g*.10,0));box('sm',(g*.75,1.7,1.32),(.04,2.6,.55),h_,.01,par=e,rot=(0,-g*.10,0));box('lr',(g*.71,-.01,.78),(.20,.05,.26),mr,.02,par=e);cyl('bn',(g*.72,.72,.31),.31,.20,h_,rot=(0,pi/2,0),par=e,N=32);cyl('bn',(g*.72,3.1,.31),.31,.20,h_,rot=(0,pi/2,0),par=e,N=32)
    box('bb',(0,-.03,.42),(1.72,.16,.20),h_,.04,par=e);box('pn',(0,-.015,.70),(.50,.03,.13),mat('plt',(.02,.02,.022),.5),.005,par=e);box('kk',(0,.03,1.03),(1.36,.06,.05),h_,.01,par=e);box('ka',(0,.10,1.70),(1.34,.10,.05),h_,.01,par=e);box('jk',(0,1.0,.98),(1.25,.16,.55),jk,.05,par=e);box('dlm',(0,2.6,1.35),(1.3,.05,.6),mat('kcd',(.30,.32,.38),.4),0,par=e)
    for x,y,z,w,d,t_,c in((-.35,1.2,1.93,.60,.8,.30,(.45,.20,.08)),(.32,1.3,1.90,.55,.9,.24,(.10,.28,.42)),(.0,2.1,1.92,.9,.6,.28,(.42,.38,.30))):box('kpr',(x,y,z),(w,d,t_),mat('kpr%.2f'%c[0],c,.8),.04,par=e)
    k=mat('kcm',(.75,.85,.95),.03,coat=1.);bsdf(k).inputs['Alpha'].default_value=.10;[box('kc',(x,.045,1.36),(w_,.004,.60),k,0,par=e,rot=(-.08,.35,0)) for x,w_ in((-.28,.10),(-.14,.035),(.42,.06))];light('POINT',(0,.45,1.62),(0,.5,1),22,.12,(1,.85,.68)).parent=e;MV.append(e);return e
@shotnya('E2')
def _():   # Ucup pindah, telapak di kaca
    jalanan('kelabu');R,U=riki(),ucup();c_=mobil();B=bola();muka((-1.0,-1.6,1.7),(0,1.5,1.2),44,1.2,(.95,.92,1));lk=muka((.4,.6,1.5),(0,2,1.3),13,.5,(1,.86,.72))
    def upd(t):
        y=1.35+.30*t+1.05*max(0,t-1.15)**2;m=mulut('U3')(t);c_.location=(.18,y,.04);j=.006*sn(t*31);c_.location.z+=j;hadap(U,.10,y+.36,.05,.50+j);lk.location=(.4,y-1.0,1.6);v=sn(t*7)
        pos(U,root=((0,-.04,0),(.06,0,0)),neck=(-.04,0,0),head=(-.02,.10,.04),buka=m*.7,cemas=1,senyum=-.35+.25*sn(t*2),naik=.3,merem=kedip(4,t)*.9,look=(-.15,-.10),**{'hand.L':tgn(U,'.L',.46,-.62,.22,(1,.3,-.7),(0,.04,1),(0,-1,0)),'hand.R':tgn(U,'.R',.50+.10*v,-.60,.30,(1,.3,-.7),(.25*v,.04,1),(0,-1,0)),'curl.L':.0,'curl.R':.02})
        up();w=st(t,1.7,2.5);hadap(R,-.52+.12*w,-.35+.5*w,pi-.12);ps=dict(tgnkempit(R,'.L'));ps.update(dadah(R,'.R',t,.40,7.) if t<1.9 else {'hand.R':tgn(R,'.R',.42,-.28,.42-.9*st(t,1.9,2.7),(.9,.4,-.8),(0,-.1,1) if t<2.2 else (0,-.2,-1),(0,-1,0))});pos(R,neck=(-.05,0,0),head=(-.05,0,-.10),**ps);kempit(R,B,'.L');up();geser((.12,-.75,1.28),(.0,-1.95,1.18),(.08,1.6,1.32),(-.05,2.4,1.18),st(t,0,W('L_E2')),36,mata(U),2.4,t,.006)
    return upd
@shotnya('E3')
def _():   # Tio rebahan main HP, Riki berdiri di halaman
    kampung('senja',0,1);T,R=tio(),riki();B=bola();lt=.36;box('ltr2',(0,.15,lt/2),(5,2.0,lt),mat('ltrs2',(.46,.20,.14),.35,noise=.12,scale=3,coat=.3),.01);tk=mat('tikr',(.62,.38,.16),.85,bump=.5,bscale=70);box('tkr',(.05,.15,lt+.006),(2.2,.95,.012),tk,0);[box('tkr2',(.05,.15+g*.44,lt+.008),(2.2,.05,.014),mat('tikr2',(.55,.06,.10),.85),0) for g in(-1,1)];box('tgg',(-1.18,1.0,1.6),(.13,.13,2.6),mat('ptkp',(.80,.76,.68),.6),.01);bt=box('btl',(-.47,.16,lt+.085),(.30,.44,.15),mat('bntl',(.20,.36,.62),.9),.07);hp_=hpn(None,1.25,7.);sr=light('AREA',(0,0,0),(0,0,1),5.5,.12,(.50,.72,1));muka((-1.2,-1.5,1.9),(0,.2,.5),22,1.2,(.85,.72,.9));muka((1.0,1.3,1.9),(.1,2.4,.9),20,.9,(1,.62,.4));cyl('gls',(.60,-.22,lt+.06),.034,.12,mat('tehs',(.50,.16,.03),.1,coat=.8),r2=.040,N=24);bub('prg',[(.001,.0),(.075,.0),(.115,.022),(.118,.024),(.076,.007),(.001,.006)],mat('pring',(.86,.86,.88),.2,coat=.6),None,36).location=(.88,-.16,lt+.012)
    [sph('krp',(.88+.05*cs(i*2.4),-.16+.05*sn(i*2.4),lt+.04+.008*i),.030,mat('krpk',(.82,.50,.18),.8),(1.2,.9,.3),noise=.3,seed=i) for i in range(5)]
    def upd(t):
        mt=mulut('T4')(t);mr=mulut('R5')(t);u=uk(T);T3=W('T4')+W('D_T4');T.o.location=(.74,.17,lt+.105);T.o.rotation_euler=(-pi/2,0,pi/2+.04);kj=.5+.5*sn(t*3.2);tp=.02*sn(t*23)
        c=V((0,u['s'].y-1.02*u['L'],u['s'].z+.20*u['L']));T.pose({'neck':(.34,0,0),'head':(.22,.03*sn(t*2),.0),'spine':(.05,0,0),'hand.L':((.055,c.y+.01,c.z-.13),(1,.2,-.7),(-.12,-.2,1),(-.7,.5,.1)),'hand.R':((-.055+tp*.3,c.y+.01,c.z-.13),(-1,.2,-.7),(.12,-.2,1),(.7,.5,.1)),'curl.L':(.3,.7,.8,.8,.8),'curl.R':(.3+4*tp,.7,.8,.8,.8),'foot.L':((u['hx'],-.36*u['T'],u['hz']-.66*u['T']),(.25,-1,.1),(-1.2,0,0)),'foot.R':((-u['hx']-.02,-.62*u['T'],u['hz']-.46*u['T']-.05*kj),(-.25,-1,.2),(-.4+.3*kj,0,0)),'buka':max(.08,mt*.8),'senyum':-.05,'marah':.35*abs(sn(t*2.1)),'naik':.25,'look':(.0+.10*sn(t*6),-.15),'merem':kedip(7,t)})
        up();hp_.matrix_world=T.o.matrix_world@M.Translation(c)@M.Rotation(pi,4,'Z')@M.Rotation(-.62+tp,4,'X');q=T.o.matrix_world@(c+V((0,.03,0)));sr.location=q;sr.rotation_euler=(mata(T)-q).to_track_quat('-Z','Y').to_euler();s=st(t,W('T4')+.2,T3+.2);g=st(t,T3+.25,W('L_E3')+.3)
        hadap(R,.10,2.35,-.05+.5*g);pos(R,neck=(.02+.08*s,0,0),head=(.03+.16*s,0,.05),spine=(.05+.06*s,0,0),buka=mr*.8,senyum=.35-.75*s,cemas=.45+.5*s,naik=.25,merem=max(kedip(1,t),.0),look=(-.15,-.25-.1*s),**pegangbola(R,B,(0,uk(R)['s'].y-.62*uk(R)['L'],uk(R)['s'].z-.72*uk(R)['L']),1.));B.location=R.o.matrix_world@V((0,uk(R)['s'].y-.62*uk(R)['L'],uk(R)['s'].z-.72*uk(R)['L']));up()
        w=st(t,W('T4')-.35,W('T4')-.05)*(1-st(t,T3-.05,T3+.45));geser((.10,-2.55,.88),(.05,-2.2,.90),(.02,.6,.84),(.02,.6,.86),st(t,0,W('L_E3')),34,mata(R).lerp(mata(T),w),1.4,t,.005)
    return upd
def lampunyala(l,on):
    l.data.energy=300*on
    for n_ in bpy.data.materials['bhl1'].node_tree.nodes:
        for i_ in n_.inputs:
            if i_.name in('Strength','Emission Strength'):i_.default_value=.2+26*on
@shotnya('F1')
def _():   # nunggu sampai lampu jalan nyala
    kampung('malam');mangga();h=riki(.075);B=bola();l=lampujl(1.35,2.4,1,300,-1);kn=kunang(16);gawang(1.9,.62,-1.3,k=(0,0));hadap(h,.30,1.95,-.10);B.location=(-.12,1.72,.108+tanahz(-.12,1.72));muka((-1.6,-1.2,2.),(.2,1.8,.6),20,1.6,(.62,.62,1));tl=W('lampu')
    def upd(t):
        kn(t);v=t-tl;on=0 if v<0 else (.8 if v<.07 else .05 if v<.16 else 1 if v<.22 else .25 if v<.30 else 1);lampunyala(l,on);n=sn(t*1.6);u=uk(h);a=st(t,.5,1.4)-st(t,2.0,2.8);s=st(v,.25,.75)
        duduk(h,.55,.02,spine=(.42+.012*n-.12*s,0,0),neck=(.10-.16*s,0,-.35*a+.10*s),head=(.12-.30*s,0,-.35*a+.10*s),cemas=.75,senyum=-.30,naik=.2+.4*s,buka=.10*s,merem=max(kedip(1,t),.9*math.exp(-((v-.12)/.07)**2)),look=(-.3*a+.1*s,-.15+.55*s),**{'hand.L':((.05,u['s'].y-.80*u['L'],u['fz']+.62*u['T']-.0),(1,.2,-.4),(-1,-.15,-.1),(0,.6,-1)),'hand.R':((-.05,u['s'].y-.82*u['L'],u['fz']+.62*u['T']+.02),(-1,.2,-.4),(1,-.15,-.1),(0,.6,-1)),'curl.L':.3,'curl.R':.3})
        up();geser((-.35,-2.7,.75),(-.05,-2.1,.80),(.15,2.0,1.30),(.28,2.0,1.32),st(t,0,W('L_F1')),32,mata(h),2.6,t,.005)
    return upd
@shotnya('F2')
def _():   # nendang ke gawang sendiri
    kampung('malam');mangga();h=riki();B=bola();l=lampujl(1.45,2.9,1,300,-1);lampunyala(l,1);kn=kunang(16);G=gawang(.55,.50,0,k=(0,0));muka((-1.4,-1.4,1.8),(0,1.8,.7),30,1.6,(.62,.62,1));z0=.108+tanahz(0,1.5)
    def upd(t):
        kn(t);v=max(0,t-.12);k=st(t,0,.14);hh=st(t,.25,.7);u=uk(h);q=u['T'];hadap(h,.05,2.75,0);s=st(t,.4,1.5);pos(h,neck=(.08,0,0),head=(.12+.08*s,0,0),cemas=.6,senyum=-.2,look=(0,-.3),merem=kedip(1,t),root=((0,0,0),(-.04*k*(1-hh),0,0)),**{'foot.R':((-u['hx']*.8,(-.42*k+.42*hh)*q,u['fz']+.14*k*q*(1-hh)),(-.1,-1,.1),(-.1*k*(1-hh),0,0)),'foot.L':((u['hx']+.01,0,u['fz']),(.2,-1,0),(0,0,.1))})
        d=2.45*(1-math.exp(-1.15*v));y=2.42-d;B.location=(.02+.03*v,y,.108+tanahz(.03,y));putar(B,(0,-1,0),d);up();geser((.0,-.75,.17),(.05,-.95,.24),(.0,1.6,.36),(.02,1.8,.46),st(t,0,1.7),30,B.location.copy(),2.2,t,.005)
    return upd
@shotnya('F3')
def _():   # "Gol."
    kampung('malam');h=riki();l=lampujl(1.45,3.2,1,300,-1);lampunyala(l,1);kn=kunang(20);hadap(h,0,1.7,.10);muka((-1.0,-.4,1.7),(0,1.7,1.),17,1.,(.66,.66,1));muka((1.1,2.4,1.9),(0,1.7,1.),26,.6,(1,.66,.32));air=butir(h,1);tg=W('R6')
    def upd(t):
        kn(t);m=mulut('R6')(t);a=st(t,tg-.15,tg+.1);b=st(t,tg+.65,tg+1.25);n=sn(t*2);pos(h,root=((0,0,.003*n),(0,0,0)),spine=(.08+.02*n,0,0),neck=(.06,0,-.05),head=(.10+.12*b,.03*b,-.04),buka=m*.55,o=.6*m,senyum=.28*a*(1-b)-.55*b,cemas=.6+.4*b,naik=.15,sipit=.25*b,merem=max(kedip(1,t+.8),.45*b),look=(0,-.15-.25*b));air((t-tg-.75)/1.1*1. if t>tg+.75 else 0)
        up();geser((-.10,.18,1.0),(-.03,.42,.99),(0,1.7,1.0),(0,1.7,1.005),st(t,0,W('L_F3')),46,mata(h),1.8,t,.004)
    return upd
# ---------- dewasa ----------
def tasselempang(h):
    e=emp();m=mat('tslp',(.16,.09,.05),.6,coat=.2);box('t',(0,0,0),(.10,.30,.22),m,.03,par=e);box('t2',(-.055,0,.03),(.015,.29,.15),m,.012,par=e);MV.append(e);return e
@shotnya('G1')
def _():   # pulang: lapangan sudah jadi semak
    kampung('siang',1);mangga();bb=burung(5,(-6,38,12));h=rikigede();rm=daunan([(x,-2.6,.12,.18) for x in(-.75,-.5,.55,.8)],1.3,130,daunm('rmdp',(.10,.22,.03),(.36,.42,.09)),5);muka((-1.8,-2.2,2.6),(0,1,1.2),46,1.8,(1,.86,.70))
    def upd(t):
        bb(t);T1=2.7;y=-.75+1.0*min(t,T1)*.85;b_=st(t,T1-.3,T1+.3);hadap(h,.14,y,pi+.02);k=dict(neck=(0,0,.30*b_*sn(t*.9)),head=(-.06*b_,0,.45*b_*sn(t*.9)))
        if t<T1:jalan(h,t*6.0,.24*(1-b_)+.02,**k)
        else:pos(h,**k)
        up();geser((.35,-3.1,.55),(-.10,-3.0,1.75),(.10,1.2,1.05),(.05,3.0,1.62),st(t,0,W('L_G1')),30,mata(h),3.,t,.006)
    return upd
@shotnya('G2')
def _():   # menengadah
    kampung('siang',1);h=rikigede();hadap(h,1.35,1.35,-.0);muka((.3,-.3,2.1),(1.35,1.35,1.5),26,1.1,(1,.88,.74));muka((2.7,2.3,2.2),(1.35,1.35,1.5),30,.7,(1,.72,.42));daunan([(2.05,.75,2.02,.20),(.72,.6,2.05,.16)],1.,120,daunm('dmg0',(.05,.14,.025),(.22,.40,.06)),3)
    def upd(t):
        a=st(t,.10,.85);b=st(t,.75,1.5);pos(h,neck=(-.16*a,0,.06*a),head=(-.22*a,.03,.06),buka=.05+.22*b,senyum=-.05+.15*b,naik=.75*a,belo=.45*a,cemas=.35*b,merem=kedip(1,t+.5),look=(.10,.45*a));up();geser((1.02,-.35,1.38),(1.10,-.12,1.40),(1.36,1.35,1.56),(1.36,1.35,1.60),st(t,0,W('L_G2')),40,mata(h),1.8,t,.005)
    return upd
@shotnya('G3')
def _():   # sandal di pohon, pudar
    kampung('siang',1);mangga();s=sandalj((.10,.23,.42),1.35,(.52,.50,.40),1,1);D_=V(DHN[0]);s.location=D_+V((-.02,-.05,.03));lm=mat('lmt',(.10,.20,.04),1);[sph('lm',s.location+V((.05*sn(i*2.1),-.05*cs(i*3.),.01+.02*sn(i))),.016,lm,(1.4,1.1,.5),noise=.4,seed=i) for i in range(5)];batang([D_+V((.10,.10,-.02)),D_+V((.02,.0,.05)),D_+V((-.06,-.10,.10)),D_+V((-.05,-.14,.17))],.007,.004,mat('ranb',(.16,.10,.05),.9),6);daunan([(D_.x-.04,D_.y-.13,D_.z+.17,.07)],.7,16,daunm('dmg0',(.05,.14,.025),(.22,.40,.06)),2);muka((.9,1.3,2.1),D_,20,.8);dp=daunan([(D_.x-.62,D_.y-.75,2.25,.16)],1.,70,daunm('dmg0',(.05,.14,.025),(.22,.40,.06)),12)
    def upd(t):
        w=.05*sn(t*2.1);s.rotation_euler=(.9+w,.4+w*.6,.6);geser((1.38,1.02,1.62),(1.58,1.40,1.88),D_+V((.03,0,.06)),D_+V((0,0,.02)),st(t,0,W('L_G3')),44,V((D_.x-.62,D_.y-.75,2.25)).lerp(s.location,st(t,.05,.55)),1.6,t,.005)
    return upd
@shotnya('G4')
def _():   # motret sambil ketawa, mata berkaca
    kampung('siang',1);h=rikigede();hadap(h,1.3,1.3,.10);muka((.2,-.4,2.1),(1.3,1.3,1.5),30,1.1,(1,.88,.74));muka((2.7,2.3,2.2),(1.3,1.3,1.5),30,.7,(1,.72,.42));hp_=hpn(None,1.05,1.5);air=butir(h,1)
    def upd(t):
        g=t*11;n=abs(sn(g))*(1-st(t,1.0,1.7));b=st(t,1.05,1.8);u=uk(h);c=V((-.46*u['L'],u['s'].y-.80*u['L'],u['k'][2]-.10));pos(h,root=((0,0,.005*n),(-.04,0,0)),neck=(-.10,0,-.05),head=(-.12+.05*n,.04,-.06),senyum=.85-.25*b,buka=.45*(1-b)+.2*n,cemas=.45+.55*b,naik=.3,sipit=.25+.2*b,senang=0,merem=max(kedip(1,t+.3),.2*b),look=(-.12,.25),**{'hand.R':((c.x-.030,c.y+.02,c.z-.09),(-1,.3,-.8),(.15,-.2,1),(.35,-.9,.1)),'curl.R':(.35,.6,.65,.7,.7)});air((t-1.35)/1.5)
        up();hp_.matrix_world=h.o.matrix_world@M.Translation(c)@M.Rotation(pi,4,'Z')@M.Rotation(.18,4,'X');geser((1.12,-.55,1.50),(1.16,-.25,1.52),(1.24,1.3,1.53),(1.27,1.3,1.56),st(t,0,W('L_G4')),38,mata(h),1.8,t,.005)
    return upd
HPS=dict(p=V((0,.415,1.40)),e=(-.42,0,0))   # letak HP di adegan chat
@shotnya('H1')
def _():   # layar chat; isi layar digambar di gabung.py memakai sudut.json
    kampung('siang',1);h=rikigede();hadap(h,.0,-.03,pi);hp_=hpn(None,1.,.9,(.62,.60,.56));hp_.location=HPS['p'];hp_.rotation_euler=HPS['e'];muka((-.7,-.2,2.1),HPS['p'],7,.7,(1,.88,.74));up()
    X_=hp_.matrix_world
    def upd(t):
        kt=.004*sn(t*9)*(t<W('kirim'));P0=li(h,X_@V((.012,.056,-.118)));n_=ld(h,X_.to_3x3()@V((0,-1,0)));a_=ld(h,X_.to_3x3()@V((-.10,.06,1)));pos(h,neck=(-.35,0,0),head=(-.6,0,0),**{'hand.R':(tuple(P0),(-.7,.8,-.9),tuple(a_),tuple(n_)),'curl.R':(.0,.10,.10,.10,.12)});h.headobj_=0
        up();geser((.0,.150,1.610),(.0,.162,1.602),HPS['p']+V((0,0,-.004)),HPS['p']+V((0,0,-.002)),st(t,0,W('L_H1')),52,HPS['p'],4.,t,.0015)
    return upd
@shotnya('H2')
def _():   # ketawa sambil ngusap mata
    kampung('siang',1);h=rikigede();hadap(h,.0,1.4,.12);muka((-1.1,-.4,2.1),(0,1.4,1.5),30,1.1,(1,.88,.74));muka((1.4,2.5,2.2),(0,1.4,1.5),34,.7,(1,.66,.36));hp_=hpn(None,1.05,2.);a1=butir(h,1);a2=butir(h,-1)
    def upd(t):
        g=t*15;n=abs(sn(g*.5));u=uk(h);R_=u['R'];c_=u['k'];w=st(t,1.15,1.55)*(1-st(t,2.45,2.9));c=V((.10,u['s'].y-.62*u['L'],u['s'].z-.42*u['L']));F=h.K.F;mz=c_[2]+R_*F['mz'];x=-R_*(F['mx']+.02)+.012*sn(t*13)
        hr=tgn(h,'.R',.26,-.12,-.88);he=((x-R_*.30,c_[1]-R_*1.42,mz-R_*.62),(-1,.1,-.7),(.35,.30,1),(.5,.8,-.1));k={'hand.L':((c.x+.04,c.y+.03,c.z-.08),(1,.3,-.8),(-.2,-.4,1),(-.5,.75,.2)),'curl.L':(.3,.6,.65,.7,.7),'hand.R':(lp3(hr[0],he[0],w),he[1],he[2],he[3]) if w>.05 else hr,'curl.R':.55 if w>.05 else .35}
        pos(h,root=((0,0,.006*n),(.03,0,0)),spine=(.05+.03*n,0,0),neck=(.02,0,.0),head=(-.04+.05*n-.05*w,.04*sn(t*2.2),.03),senyum=1,buka=.55+.25*n-.25*w,senang=max(.0,st(t,.25,.5)),cemas=.75,naik=.4,look=(0,-.3),**k);a1(t/1.8+.15);a2((t-.3)/1.8 if t<1.5 else 0)
        up();hp_.matrix_world=h.o.matrix_world@M.Translation(c)@M.Rotation(pi,4,'Z')@M.Rotation(.75,4,'X');geser((-.12,-.55,1.44),(-.02,-.25,1.46),(0,1.4,1.46),(0,1.4,1.48),st(t,0,W('L_H2')),40,mata(h),2.,t,.005)
    return upd
def penutup(kn):   # tempat & kamera sama dengan pembuka
    kampung('sore',0 if kn else 1);mangga();bb=burung(7,(-7,38,13));h=rikigede();hadap(h,-.18,1.55,.10);muka((-1.5,-1.0,1.9),(-.1,1.5,.7),38,1.5);muka((1.6,2.6,1.6),(-.1,1.5,.75),26,.7,(1,.48,.20));d=W('L_I1');u=uk(h);L=[]
    if kn:L=isi4();B=bola();gawang(5.2,.9,.4,k=(1,0))
    s1=sandalj((.10,.23,.42),1.35,(.52,.50,.40),1,1);s1.location=(.42,1.30,tanahz(.42,1.3)+.03);s1.rotation_euler=(0,0,.5)
    def upd(t):
        bb(t);n=sn(t*1.7);b=st(t,1.2,2.4);duduk(h,.60,.03,spine=(.34+.012*n,0,0),neck=(.02,0,.10*b),head=(-.04,.04,.18*b),senyum=.55+.15*b,cemas=.35,naik=.25,merem=kedip(1,t),look=(.2*b,.05),**{'hand.L':((.07,u['s'].y-.74*u['L'],u['fz']+.60*u['T']),(1,.2,-.4),(-1,-.15,-.1),(0,.6,-1)),'hand.R':((-.07,u['s'].y-.76*u['L'],u['fz']+.60*u['T']+.02),(-1,.2,-.4),(1,-.15,-.1),(0,.6,-1)),'curl.L':.3,'curl.R':.3})
        if kn:
            R,T,K,U=L;w=t*1.35;c=V((.75,3.1,0));pb=c+V((1.05*cs(w),.62*sn(w),.12));B.location=pb;putar(B,(-sn(w),cs(w),0),t*1.6)
            for o,ph,fr,sd in((K,-.42,14,1),(R,-.95,15.5,2),(U,-1.75,19,3)):a=w+ph;hadap(o,c.x+1.12*cs(a),c.y+.72*sn(a),math.atan2(-1.05*sn(a),-.62*cs(a)));lari(o,t*fr+sd,.8,senyum=.95,buka=.5+.2*sn(t*6+sd),naik=.4,merem=kedip(sd,t))
            hadap(T,.45+.2*sn(t*2),4.9,0);pos(T,root=((0,0,.05*abs(sn(t*7))),(0,0,0)),buka=.6,senyum=.8,naik=.5,**{'hand.L':tgn(T,'.L',.8,-.2,.3+.15*sn(t*7)),'hand.R':tgn(T,'.R',.8,-.2,.3-.15*sn(t*7))})
        up();geser((.22,-1.35,.90),(.70,-3.7,.86),(-.02,1.6,.90),(.30,1.7,1.28),st(t,0,d),36,mata(h),2.6,t,.005)
    return upd
LAPS['I1']=lambda:penutup(0)
LAPS['I1k']=lambda:penutup(1)
