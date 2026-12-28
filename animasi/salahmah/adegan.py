CEPAT.update(dict(A1=[(0,20)],B1=[(0,70)],D1=[(0,16)],D3=[(0,40)],E2=[(0,40)],F1=[(0,44)],F2=[(0,16)],G3=[(0,30)],H1=[(0,50)],Z1=[(0,20)],Z2=[(0,30)],Z3=[(0,70)],Z4=[(0,60)],Z5=[(0,30)]))
sh=shot;UM,US=-.46,.47;RM_,RS=.92,-.90
def putarkepala(h,p,rz,rx=0,nz=.45):p['neck']=(rx*.4,0,rz*nz);p['head']=(rx*.6,0,rz*(1-nz));return p
def lambaian(h,p,t,q='.R',v=9,k=1.,dz=0.):
    s=-1 if q=='.R' else 1;w=.10*k*sn(t*v);p['hand'+q]=((s*.36+w,-.08,h.top+.02+dz-.3*abs(w)),(s*1,.4,-.7),(w*4,-.05,1),(0,-1,0));p['curl'+q]=.08;return p
def salimi(h,p,G,u,k=None):   # menunduk, dahi ke punggung tangan G
    k=u if k is None else k;b=.92*u;v=kelokal(h,G);p['spine']=(b,0,0);p['root']=((0,.13*u,-.01),(.12*u,0,0));p['neck']=(.10*u,0,0);p['head']=(.10*u,0,0);p['hand.R']=lp(p['hand.R'],(v+V((-.02,.14,-.035)),(-.25,.4,-1),(0,-1,.18),(0,0,1)),k);p['curl.R']=lp(.4,.45,k);return p
def sodor(h,p,G,k):   # tangan kanan disodorkan buat disalimin
    v=kelokal(h,G);p['hand.R']=lp(p['hand.R'],(v+V((0,.10,0)),(-1,.4,-.7),(-.1,-1,-.12),(.35,0,-1)),k);p['curl.R']=lp(.4,.18,k);return p
def pinggang(h,p,q='.L'):s=1 if q=='.L' else -1;z=h.H['upperleg01.L'].z+.10;p['hand'+q]=((s*.17,-.05,z),(s*1,.35,.0),(-s*.55,-.75,-.25),(-s*.9,.2,0));p['curl'+q]=.5;return p
def dagu(h,p,k=1.):
    e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;p['hand.R']=lp(p['hand.R'],((-.05,e.y-.10,e.z-.225),(-1,.3,-.7),(.35,.15,.8),(.2,.9,.1)),k);p['curl.R']=(.1,.55,1.2,1.3,1.3);p['hand.L']=lp(p['hand.L'],((-.06,-.22,1.10),(1,.5,-.5),(-1,-.1,.1),(0,1,0)),k);return p
def tadah(h,p,G,k,q='.R'):raih(h,p,q,G,(1,-.1,.05),(0,-.05,1),k,.18,.08);return p
IST=None
def antre(t,geser=0.,bpk=1,nengok=.0):   # orang di belakang kamu
    if bpk:
        taruh(B_,-1.10+geser,.34,1.05);p=dasarp(B_);putarkepala(B_,p,nengok+.05*sn(t*1.6),0);B_.pose(p)
    if I_:taruh(I_,-1.66+geser,.16,1.0);p=dasarp(I_);p['hand.L']=((.10,-.20,1.02),(1,.5,-.5),(-1,-.2,0),(0,1,0));p['hand.R']=((-.10,-.21,1.0),(-1,.5,-.5),(1,-.2,0),(0,1,0));putarkepala(I_,p,nengok*.8+.05*sn(t*1.3+1),0);I_.pose(p)
TOKO=('A1','A2','A3','B1','C2','D1','D2','D3','E1','E2','E3','F1','F2','F3','G1','G2','G3','T1')
if sh in TOKO:
    toko(lalu=[('angkot',(.05,.32,.62),1.55,11.,-3.4),('mobil',(.75,.76,.78),-1.75,-9.,4.5)] if sh[0] in 'ABCF' else [('mobil',(.85,.60,.08),1.55,9.,-3.6)],dekat=sh[0] in 'ABCDE')
    S_=kasir();P_=mc();B_=bapak(0) if sh not in('E2','F2') else None;I_=istri() if sh in('A1','A3','B1','G1','G2','G3') else None
if sh=='A1':
    st=emp();box('st',(0,0,0),(.055,.13,.001),mat('strk',(.95,.95,.93),.8),0,par=st);[box('sg',(0,.04-.012*i,.0008),(.038,.003,.0004),mat('strk2',(.2,.2,.22),.8),0,par=st) for i in range(7)]
    def upd(t):
        antre(t);k=ez((t-.10)/.45);j=ez((t-.75)/.40);b=ez((t-1.25)/.35);G=(.05-.16*b,-.02,1.17)
        taruh(S_,US,0,RS);p=dasarp(S_);raih(S_,p,'.R',(G[0]+.04,G[1],G[2]),(-1,-.05,.05),(0,-.6,-.6),k*(1-b),.45,.10);putarkepala(S_,p,.12,.03);p['head']=(p['head'][0],.08*sn(t*2),p['head'][2]);S_.pose(p);S_.eks('datar')
        taruh(P_,UM,0,RM_);p=dasarp(P_);raih(P_,p,'.R',(G[0]-.03,G[1]+.01,G[2]-.03),(1,-.05,.1),(0,-.6,.6),j,.45,.10);p['spine']=(.05,0,.32*j);putarkepala(P_,p,-.10-.35*j,.02);P_.pose(p);eksp(P_,t,[(0,'datar'),(.8,'senyum')]);B_.eks('lesu');st.location=W(*G);st.rotation_euler=(.35,0,TP['r']);kam((-.10+.05*t,-3.0,1.54),(-.08,.1,1.30),41)
if sh=='A2':
    def upd(t):
        antre(t);B_.eks('lesu');taruh(S_,US,0,RS);S_.pose(dasarp(S_));S_.eks('datar');taruh(P_,UM,0,RM_-.15);k=ez(t/.10);p=dasarp(P_);p['spine']=(.10*k,0,0);putarkepala(P_,p,.05,-.08*k);P_.pose(p);P_.eks('girang');kam((.12,-1.28,1.56),(-.42,.0,1.47),40)
if sh=='A3':
    def upd(t):
        k=ez((t-.12)/.22);antre(t*.2,0,1,-.55*k);eksp(B_,t,[(0,'lesu'),(.2,'melotot')]);taruh(S_,US,0,RS);p=dasarp(S_);p['spine']=(-.06*k,0,0);putarkepala(S_,p,.15,-.03);p['hand.R']=((-.20,-.24,1.18),(-1,.4,-.6),(.1,-.4,1),(.1,-1,0));p['curl.R']=.2;S_.pose(p);S_.eks('kaget')
        taruh(P_,UM,0,RM_);p=dasarp(P_);putarkepala(P_,p,-.62*ez((t-.45)/.3),.02);P_.pose(p);eksp(P_,t,[(0,'girang'),(.18,'kaku')]);kam((-.12,-2.75,1.56),(-.16,.1,1.38),37)
if sh in('B1','C2'):
    def upd(t):
        antre(t);B_.eks('lesu');taruh(S_,US,0,RS);p=dasarp(S_);putarkepala(S_,p,.10,.04);S_.pose(p);taruh(P_,UM-.04,-.02,RM_-.10);p=dasarp(P_)
        if sh=='B1':
            a=1-ez((t-1.25)/.2);b=(.32+.26*sn((t-1.3)*8.5-1.2))*(1-a);n=.03*abs(sn(t*15))*a;p['spine']=(-.10*a+n+b,0,0);putarkepala(P_,p,0,-.10*a-.35*b);p['root']=((0,0,-.01+n*.4),(0,0,0))
            if a>.5:p['hand.R']=((-.15,-.18,1.60),(-1,.4,-.4),(-.5,.35,.8),(.2,1,0));p['curl.R']=.4
            else:s_=sn(b);z=(0,-.33-.24*s_,1.30-.30*s_);p['hand.L']=((.022,z[1],z[2]),(1,.3,-.5),(-.05,-.35,1),(-1,0,0));p['hand.R']=((-.022,z[1],z[2]),(-1,.3,-.5),(.05,-.35,1),(1,0,0));p['curl.L']=p['curl.R']=.03
            P_.pose(p);eksp(P_,t,[(0,'girang'),(1.3,'sedih')]);eksp(S_,t,[(0,'girang')]);kam((-.06,-2.9,1.54),(-.04,.1,1.30),41)
        else:
            k=ez((t-.08)/.35);p['spine']=(-.04,0,.10*k);p['hand.L']=lp(p['hand.L'],((.20,-.16,1.42),(1,.4,-.8),(-.55,-.1,.75),(-.3,.95,0)),k);p['curl.L']=.5;putarkepala(P_,p,-.62*k,-.04);P_.pose(p);eksp(P_,t,[(0,'datar'),(.22,'sok')]);S_.eks('datar');kam((-.22,-1.75,1.60),(-.34,.0,1.45),41)
GS=(.0,-.06,1.10)
if sh=='D1':
    def upd(t):
        antre(t);B_.eks('lesu');taruh(S_,US,0,RS);p=dasarp(S_);putarkepala(S_,p,.10,.18*ez((t-.45)/.3));S_.pose(p);eksp(S_,t,[(0,'datar'),(.55,'kaget')]);taruh(P_,UM,0,RM_);k=ez((t-.12)/.28);p=dasarp(P_);p['spine']=(.12*k,0,.32*k);raih(P_,p,'.R',(.04,-.06,1.14),(1,-.05,.06),(0,-.25,1),k,.15,.08);putarkepala(P_,p,-.15-.35*k,.03);P_.pose(p);P_.eks('senyum');kam((-.02,-2.6,1.54),(.0,.0,1.33),39)
if sh=='D2':
    def upd(t):
        taruh(B_,-1.3,.4,1.);B_.pose(dasarp(B_));taruh(S_,US,0,RS);p=dasarp(S_);k=ez(t/.3);putarkepala(S_,p,.30,.06);p['head']=(p['head'][0],.20*k+.03*sn(t*5),p['head'][2]);p['neck']=(p['neck'][0],.05*k,p['neck'][2]);S_.pose(p);eksp(S_,t,[(0,'kaget'),(.25,'mikir')]);taruh(P_,UM,0,RM_);p=dasarp(P_);raih(P_,p,'.R',(.04,-.06,1.14),(1,-.05,.06),(0,-.25,1),1,.15,.08);P_.pose(p);kam((.02,-1.50,1.52),(.46,.0,1.42),41)
if sh=='D3':
    def upd(t):
        antre(t);eksp(B_,t,[(0,'lesu'),(.9,'mikir')]);a=ez((t-.10)/.40);b=ez((t-.72)/.42);G=(GS[0],GS[1],GS[2]+.10*b);taruh(S_,US,0,RS);p=dasarp(S_);p['spine']=(.05+.02*sn(t*30)*(a<1),0,0);sodor(S_,p,G,a);putarkepala(S_,p,.10,.20);S_.pose(p);eksp(S_,t,[(0,'lirik'),(1.0,'kaget')])
        taruh(P_,UM,0,RM_+.2);p=dasarp(P_);salimi(P_,p,G,b,1.);P_.pose(p);P_.eks('datar');kam((-.02,-2.75,1.52),(.0,.0,1.26),42)
if sh=='E1':
    def upd(t):
        antre(t);B_.eks('mikir');taruh(S_,US,0,RS);p=dasarp(S_);putarkepala(S_,p,.10,.10+.05*sn(t*3));S_.pose(p);eksp(S_,t,[(0,'datar'),(.75,'kaget')]);taruh(P_,UM,0,RM_-.10);k=ez((t-.15)/.3);w=.018*sn(t*11)*ez((t-.6)/.2);p=dasarp(P_);p['spine']=(.06,0,.32*k);tadah(P_,p,(.0,-.10,1.15+w),k);p['hand.L']=lp(p['hand.L'],((.10,.17,1.02),(1,.6,-.2),(-.8,.1,-.3),(0,1,0)),k);putarkepala(P_,p,-.30-.32*k,.02);p['head']=(p['head'][0],-.14*k,p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'datar'),(.35,'senyum')]);kam((.02,-2.5,1.54),(-.02,.0,1.35),38)
if sh=='E2':
    KN=koin(1.5)
    def upd(t):
        taruh(S_,US,0,RS);taruh(P_,UM,0,RM_-.1);p=dasarp(P_);tadah(P_,p,(.0,-.08,1.10),1);P_.pose(p);j=ez(t/.35);b=ez((t-.62)/.3);p=dasarp(S_);raih(S_,p,'.R',(.015+.10*b,-.08,1.235+.04*(1-j)),(-.75,-.05,-.62),(-.62,0,.60) if 0 else (-.5,.1,-.6),1,.62,.12);S_.pose(p);up()
        g=lambda n:(S_.o.matrix_world@S_.pm[n+'.R']).translation;a=(g('finger2-3')+g('finger1-3'))/2+V((0,0,-.022));tl=.55;z1=TP["o"].z+1.10+.018;c=W(-.026,-.082,0);q=max(0,t-tl);z=a.z-4.9*q*q
        if q<=0:KN.location=a;KN.rotation_euler=(1.1,.3,0)
        else:zz=max(z1,z);m=min(1,(a.z-zz)/max(1e-3,a.z-z1));KN.location=V((a.x+(c.x-a.x)*m,a.y+(c.y-a.y)*m,zz));KN.rotation_euler=(1.1*(1-m),.3*(1-m),TP['r'])
        P_.eks('datar');kam((-.03,-.62,1.62),(.0,-.05,1.13),44)
if sh=='E3':
    KN=koin(1.7)
    def upd(t):
        antre(t);B_.eks('mikir');taruh(S_,US,0,RS);p=dasarp(S_);putarkepala(S_,p,.15,.05);pinggang(S_,p,'.L');S_.pose(p);S_.eks('lirik');taruh(P_,UM,0,RM_-.35);k=ez(t/.3);p=dasarp(P_);raih(P_,p,'.R',(-.10,-.20,1.33+.03*abs(sn(t*9))),(.05,-.1,1),(-.9,.4,0),k,(.2,.6,1.,1.1,1.1),.10);p['spine']=(-.05,0,0);putarkepala(P_,p,-.15,-.02);P_.pose(p);P_.eks('girang');up();g=lambda n:(P_.o.matrix_world@P_.pm[n+'.R']).translation;a=(g('finger2-3')+g('finger1-3'))/2;KN.location=a+V((-.012,0,.040));KN.rotation_euler=(pi/2,0,TP['r']);kam((.0,-2.25,1.56),(-.02,.0,1.42),38)
if sh in('F1','F3'):
    def upd(t):
        taruh(S_,US,0,-1.6);p=dasarp(S_);p['hand.R']=((-.10,-.40,1.55),(-1,.3,-.4),(.1,-.2,1),(-.3,-.9,0));p['curl.R']=(1.,.0,1.2,1.3,1.3);S_.pose(p);S_.eks('galak');taruh(B_,-.95,.30,1.0);B_.pose(dasarp(B_));B_.eks('mikir')
        if sh=='F1':x=-1.78-.50*ez(t/.7);y=.85+.50*ez(t/.7);taruh(P_,x,y,.62);p=jalankaki(P_,2*pi*t*1.7,.18*(1-ez((t-.5)/.25))) if t<.75 else dasarp(P_);lambaian(P_,p,t,'.R',13,1.);putarkepala(P_,p,.05,-.03);P_.pose(p);P_.eks('girang');kam((-1.45,-2.05,1.45),(-2.05,1.1,1.22),36)
        else:
            taruh(P_,-2.28,1.35,.55);k=ez((t-.45)/.18);p=dasarp(P_);e=(V(P_.eyeC[0])+V(P_.eyeC[1]))/2;p['hand.R']=lp(p['hand.R'],((-.165,e.y-.02,e.z+.045),(-1,.2,-.1),(.75,-.25,.42),(.3,-.5,-.8)),k);p['curl.R']=.05;p['spine']=(-.06*k,0,0);putarkepala(P_,p,.05,.02);P_.pose(p);eksp(P_,t,[(0,'takut'),(1.15,'kaku')]);kam((-1.75,-.55,1.52),(-2.25,1.3,1.42),39)
if sh=='F2':
    def upd(t):
        k=ez((t-.12)/.22);taruh(S_,.50,.05,-.38);p=dasarp(S_);pinggang(S_,p,'.L' if 0 else '.R');raih(S_,p,'.L',(.92,.30,1.83+.012*sn(t*14)),(.55,.45,.62),(.4,-.6,-.3),k,(1.,.0,1.25,1.3,1.3),.12,(.9,.3,-.6));putarkepala(S_,p,-.18,-.02);p['head']=(p['head'][0],-.10*k,p['head'][2]);S_.pose(p);S_.eks('galak');taruh(P_,-3,1.6,0);P_.pose(dasarp(P_));kam((-.05,-2.35,1.45),(.80,.6,1.60),34)
if sh in('G1','G2'):
    def upd(t):
        taruh(S_,US,0,RS);p=dasarp(S_);putarkepala(S_,p,.1,0);S_.pose(p);S_.eks('datar');taruh(P_,-2.6,1.4,.4);P_.pose(dasarp(P_));antre(t,.12,0);taruh(B_,-.98,.10,.72);p=dasarp(B_)
        if sh=='G1':dagu(B_,p,ez(t/.35));putarkepala(B_,p,.28+.10*sn(t*2.4),-.05);p['head']=(p['head'][0],.13,p['head'][2]);B_.pose(p);eksp(B_,t,[(0,'kaget'),(.45,'mikir')]);I_.eks('senyum');kam((-.72,-2.05,1.56),(-1.02,.1,1.42),38)
        else:n=.5-.5*cs(max(0,t-.15)*2*pi/.42);p['spine']=(.03,0,0);p['hand.R']=((-.10,-.27,1.30),(-1,.4,-.5),(.35,-.15,.9),(.6,.7,0));p['curl.R']=(.8,.0,1.2,1.3,1.3);putarkepala(B_,p,.10,.02+.20*n*(t<1.1));B_.pose(p);eksp(B_,t,[(0,'mikir'),(.22,'senyum')]);I_.eks('senyum');kam((-.80,-1.55,1.60),(-.98,.1,1.52),41)
if sh=='G3':
    def upd(t):
        b=ez((t-.12)/.38);G=(GS[0],GS[1],GS[2]+.10*b);taruh(S_,US,0,RS);p=dasarp(S_);sodor(S_,p,G,1.);putarkepala(S_,p,.45*ez((t-.6)/.3)+.05,.10);S_.pose(p);eksp(S_,t,[(0,'kaget'),(.55,'maksa')]);taruh(B_,UM,0,RM_+.2);p=dasarp(B_);salimi(B_,p,G,b,1.);B_.pose(p);B_.eks('haru');taruh(P_,-3,1.6,0);P_.pose(dasarp(P_));antre(t,.45,0);I_.eks('senyum');kam((-.05,-2.75,1.52),(-.05,.0,1.26),40)
if sh=='T1':   # gambar thumbnail
    light('AREA',tuple(W(-.2,-2.3,2.2)),tuple(W(0,-.6,1.45)),9,1.2,(1,.95,.88))
    def upd(t):
        B_.o.location=(0,0,-20);B_.pose(dasarp(B_));taruh(P_,-.20,-.70,.30);p=dasarp(P_);e=(V(P_.eyeC[0])+V(P_.eyeC[1]))/2;p['spine']=(-.04,0,0);p['hand.R']=((-.155,e.y-.02,e.z-.02),(-1,.2,-.6),(.12,-.1,1),(.95,.3,0));p['hand.L']=((.155,e.y-.02,e.z-.02),(1,.2,-.6),(-.12,-.1,1),(-.95,.3,0));p['curl.R']=p['curl.L']=.12;putarkepala(P_,p,-.12,.0);p['head']=(p['head'][0],.10,p['head'][2]);P_.pose(p);P_.eks('takut')
        taruh(S_,.22,-.98,-.25);p=dasarp(S_);p['hand.R']=((-.07,-.19,1.17),(-1,.3,-.7),(.50,.45,.55),(0,1,-.2));p['curl.R']=(.6,.05,1.2,1.3,1.3);putarkepala(S_,p,.05,.02);p['head']=(p['head'][0],-.10,p['head'][2]);S_.pose(p);S_.eks('kaget');kam((.0,-2.75,1.50),(.01,-.6,1.52),62)
# ---------- kelas ----------
KM_,KK_,KG=(-.88,.46),(-.38,-.06),(.80,.0)
KELAS=('H1','H2','Z1','Z2','Z3','Z4','Z5')
if sh in KELAS:
    PTU=kelas5();S_=kasir();P_=mc();Q_=guru();KA=kursi(KM_[0]-.02,KM_[1],.95);KB=kursi(KK_[0]-.02,KK_[1],.95);KC=kursi(KG[0]+.02,KG[1],-.95)
    if sh[0]=='Z':M_=mamah();SP=sapu()
    BK_=rapor()
    def dgk(t=0,rz=0,rx=0,h=None,pos=None,r=.92,**k):h=h or P_;x,y=pos or KM_;taruh(h,x,y,r);p=dudukk(h,**k);p.update({} if h is not P_ else {'hand.L':((.10,-.27,.655),(1,.55,.1),(-.12,-1,-.12),(0,.1,-1)),'hand.R':((-.10,-.27,.655),(-1,.55,.1),(.12,-1,-.12),(0,.1,-1))});putarkepala(h,p,rz,rx);return p
    def lepas(h):taruh(h,0,30,0);h.pose(dasarp(h))
    PTU.rotation_euler=(0,0,1.75)
    if sh=='Z1':light('AREA',(-.7,.5,1.9),(-1.13,2.2,1.35),20,.9,(1,.95,.88))
    if sh=='Z2':light('AREA',(-.3,2.1,2.3),(-.55,.2,1.2),32,1.0,(1,.95,.88))
    if sh=='H1':light('AREA',(-.1,.3,2.2),(-1.0,1.8,1.3),18,.9,(1,.95,.88))
def larian(h,w,laju,tg):   # tg: dict tangan tambahan
    lari2(h,w,laju,**tg)
def garisedar(a,A=1.36,B=1.12,c=(.0,.04)):x,y=c[0]+A*cs(a),c[1]+B*sn(a);dx,dy=-A*sn(a),B*cs(a);return x,y,math.atan2(dx,-dy)
if sh=='H1':
    def upd(t):
        p=dgk(t,-.2+1.15*ez((t-.55)/.35),0);p['neck']=(0,0,p['neck'][2]);P_.pose(p);eksp(P_,t,[(0,'datar'),(.85,'kaku')]);p=dgk(t,.25,0,Q_,KG,-.92);Q_.pose(p);Q_.eks('datar');v=2.95-1.25*min(1,t/1.7);taruh(S_,-1.14+.10*ez(t/1.7),v,.12);p=jalankaki(S_,2*pi*t*1.75,.20);lambaian(S_,p,t,'.R',11,.9);putarkepala(S_,p,.12,0);S_.pose(p);S_.eks('girang' if t>.5 else 'datar');BK_.location=W(.30,-.10,.785);kam((.42,-1.75,1.52),(-.84,1.15,1.16),33)
if sh=='H2':
    def upd(t):
        k=ez((t-.10)/.35);b=ez((t-.62)/.30);G=(.26-.20*b,-.16,1.0+.03*sn(pi*k));p=dgk(t,-.25,0,Q_,KG,-.92);p['spine']=(.12*k,0,0);raih(Q_,p,'.R',(G[0]+.10,G[1],G[2]),(-1,-.1,.05),(0,-.1,1),k*(1-b),.35,.08);Q_.pose(p);eksp(Q_,t,[(0,'datar'),(.5,'bingung')])
        p=dgk(t,.05,.03,S_,KK_,.92);raih(S_,p,'.R',(G[0]-.08,G[1],G[2]),(1,-.1,.05),(0,-.1,1),ez((t-.30)/.3),.35,.08);p['head']=(p['head'][0],.10*k,p['head'][2]);S_.pose(p);eksp(S_,t,[(0,'datar'),(.62,'luluh')]);p=dgk(t,-.35,0);P_.pose(p);P_.eks('senyum');BK_.location=W(G[0],G[1],G[2]);BK_.rotation_euler=(.45,0,.1);kam((.0,-3.05,1.50),(.0,.1,1.12),36)
if sh=='Z1':
    def upd(t):
        k=ez(t/.16);PTU.rotation_euler=(0,0,.15+1.75*k+.10*sn((t-.16)*22)*math.exp(-7*max(0,t-.16))*(t>.16));lepas(Q_);lepas(P_);lepas(S_);taruh(M_,-1.14,3.15-.95*ez((t-.13)/.45),.22);p=dasarp(M_);pinggang(M_,p,'.L');p['hand.R']=((-.32,-.16,1.12),(-1,.4,-.5),(.45,-.85,.0),(.8,.4,0));p['curl.R']=1.05;b=.02*sn(t*9);p['spine']=(.04+b*.5,0,0);p['root']=((0,0,b*.2),(0,0,0));putarkepala(M_,p,.18,.02);M_.pose(p);eksp(M_,t,[(0,'lirik'),(.62,'marah')]);pegangsapu(M_,SP,(.02,-.03,-1),.88);kam((-.42,-.45,1.40),(-1.12,2.2,1.20),35)
if sh=='Z2':
    def upd(t):
        lepas(M_);SP.location=(0,40,0);k=ez((t-.05)/.28);p=dgk(t,1.20*k,0);p['spine']=(0,0,.50*k);P_.pose(p);eksp(P_,t,[(0,'senyum'),(.30,'takut')]);p=dgk(t,1.20*k,0,S_,KK_,.92);p['spine']=(0,0,.60*k);b=ez((t-.55)/.2);p['hand.R']=lp(p['hand.R'],((-.22,-.22,1.02),(-1,.4,-.5),(.1,-.3,1),(.1,-1,0)),b);p['hand.L']=lp(p['hand.L'],((.22,-.22,1.02),(1,.4,-.5),(-.1,-.3,1),(-.1,-1,0)),b);p['curl.R']=p['curl.L']=.1;r=p['root'];p['root']=((r[0][0],r[0][1],r[0][2]+.05*b),r[1]);S_.pose(p);eksp(S_,t,[(0,'luluh'),(.32,'kaget'),(.62,'panik')]);p=dgk(t,.45,0,Q_,KG,-.92);Q_.pose(p);Q_.eks('bingung');BK_.location=W(.12,-.2,.785);kam((-.52,2.12,1.50),(-.52,.15,1.20),33)
def angkatsapu(h,t,q='.R'):   # sapu diangkat di atas kepala, diayun
    w=.5+.5*sn(t*13);return {'hand.R':((-.24,-.14-.10*w,h.top+.06),(-1,.2,-.2),(.75,-.55,.25),(0,-.5,-1)),'curl.R':1.05,'hand.L':((.30,-.34,1.28),(1,.3,-.6),(.1,-.6,.8),(-.2,-1,.2)),'curl.L':.25},w
if sh=='Z3':
    KB.location=W(-.96,-.52,.20);KB.rotation_euler=(-1.50,0,-1.35)
    def upd(t):
        a=-2.75+3.35*t;x,y,r=garisedar(a);taruh(S_,x,y,r);larian(S_,2*pi*2.35*t,.80,{'hand.R':((-.26,-.12+.06*sn(t*17),S_.top+.10),(-1,.2,-.2),(.25*sn(t*21),-.1,1),(.1,-1,0)),'hand.L':((.26,-.12-.06*sn(t*17),S_.top+.10),(1,.2,-.2),(.25*sn(t*21+1),-.1,1),(-.1,-1,0)),'curl.R':.1,'curl.L':.1});S_.eks('panik')
        x,y,r=garisedar(a-1.02);taruh(M_,x,y,r);g,w=angkatsapu(M_,t);larian(M_,2*pi*3.1*t,.36,g);M_.eks('marah');d=Wd(sn(r),-cs(r));f=.15+.75*w;pegangsapu(M_,SP,Wi(TP['o']+V((d.x*f,d.y*f,1.0))),.80)
        k=math.atan2(sn(a-pi/2-.4),cs(a-pi/2-.4));p=dgk(t,.35*sn(a*1.),0);p['root']=((p['root'][0][0],p['root'][0][1],p['root'][0][2]),(0,0,0));P_.pose(p);P_.eks('takut');p=dgk(t,.40*sn(a+1),0,Q_,KG,-.92);Q_.pose(p);Q_.eks('bingung');BK_.location=W(.12,-.2,.785);kam((.02+.05*sn(t*9),-4.05,1.42),(.0,.15,1.02),30)
if sh=='Z4':
    KB.location=W(-.96,-.52,.20);KB.rotation_euler=(-1.50,0,-1.35)
    def upd(t):
        u=-1.25+2.05*t;taruh(S_,u,2.95,pi/2,.12);larian(S_,2*pi*2.35*t,.80,{'hand.R':((-.26,-.12,S_.top+.10),(-1,.2,-.2),(.25*sn(t*21),-.1,1),(.1,-1,0)),'hand.L':((.26,-.12,S_.top+.10),(1,.2,-.2),(.25*sn(t*21+1),-.1,1),(-.1,-1,0)),'curl.R':.1,'curl.L':.1});S_.eks('panik')
        taruh(M_,u-1.0,2.95,pi/2,.12);g,w=angkatsapu(M_,t);larian(M_,2*pi*3.1*t,.36,g);M_.eks('marah');pegangsapu(M_,SP,(.15+.75*w,0,.7),.80)
        P_.pose(dgk(t,-.30,.02));eksp(P_,t,[(0,'datar'),(1.0,'lirik')]);p=dgk(t,.20-.35*ez((t-1.25)/.3),0,Q_,KG,-.92);Q_.pose(p);Q_.eks('datar');BK_.location=W(.12,-.2,.785);kam((.0,-2.85,1.42),(.0,.5,1.28),33)
if sh=='Z5':
    KB.location=W(-.90,-.45,.20);KB.rotation_euler=(-1.50,0,2.0)
    def upd(t):
        lepas(S_);lepas(M_);SP.location=(0,40,0);b=ez((t-.42)/.5);G=(.30,-.12,1.03+.06*b);p=dgk(t,-.05,.12,Q_,KG,-.92);p['spine']=(.10,0,0);sodor(Q_,p,G,ez((t-.05)/.4));Q_.pose(p);eksp(Q_,t,[(0,'datar'),(1.0,'bingung')]);taruh(P_,-.16,-.12,1.45);p=dasarp(P_);salimi(P_,p,G,b,ez((t-.05)/.35));P_.pose(p);P_.eks('datar');BK_.location=W(.12,.2,.785);kam((.12,-2.9,1.44),(.26,.0,1.14),40)
