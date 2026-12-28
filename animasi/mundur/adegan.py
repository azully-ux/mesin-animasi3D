CEPAT.update(dict(A1=[(0,41)],A2=[(0,34)],B1=[(36,66)],C2=[(0,34)],D1=[(0,66)],E1=[(0,27)],F1=[(0,62)],F2=[(8,24)],G1=[(0,52)],G2=[(0,33)],H1=[(0,42)],I1=[(0,45)],I2=[(0,30)],I3=[(0,31)],L1=[(0,12)],L4=[(0,31)],L5=[(0,40)]))
sh=shot;VM=.95;RK=1.45
def putarkepala(h,p,rz,rx=0,nz=.45):p['neck']=(rx*.4,0,rz*nz);p['head']=(rx*.6,0,rz*(1-nz));return p
def miring(p,a):p['head']=(p['head'][0],a,p['head'][2]);return p
def tukarduduk():pass
def lambai(h,p,t,q='.R',v=11,k=1.,x=0.,z=0.):
    s=-1 if q=='.R' else 1;w=.075*sn(t*v);b=((s*(.37+x)+s*w,-.13,1.56+z-.4*abs(w)),(s*1,.4,-.7),(s*w*5,-.05,1),(0,-1,0));p['hand'+q]=lp(p['hand'+q],b,k);p['curl'+q]=lp(p['curl'+q],.12,k);return p
def topeng(h,on):
    for o in h.helm:o.hide_render=not on
    for o in h.o.children:
        if any(q in o.name for q in RBT):o.hide_render=on
UJ=(-.80,.02,.80)
if sh in('A1','A2','A3','B1','C2','D1','E1','E2','TH'):
    tempat([('mart',0,1)],orang=1);J_=tukangjoget();P_=mc();KR=emp();kresek(KR,.92);MV.append(KR)
    if sh not in('A3','E2','TH'):TP=tripod(0,-.62)
    def jogets(t,k=1.,lihat=None,vs=(.85,.95,.85)):   # lihat: (u,v) yang ditatap
        for i,(h,u) in enumerate(zip(J_,UJ)):
            taruh(h,u,vs[i],0);p=joget(h,t,.035*i,k)
            if lihat:
                a=math.atan2(lihat[0]-u,-(lihat[1]-vs[i]));m=lihat[2] if len(lihat)>2 else 1.;putarkepala(h,p,max(-1.25,min(1.25,a))*m,.02);p['spine']=lp(p['spine'],(.03,0,.25*a),m)
            h.pose(p)
if sh in('A1','A2'):
    def upd(t):
        T=t+(1.66 if sh=='A2' else 0);jogets(T);u=-2.35+1.15*T;ub=.02;st=(ub+2.35)/1.15;k=ez((T-st+.12)/.25);u=min(u,ub);taruh(P_,u,.05,RK-.35*k);w=2*pi*min(T,st)*1.15*.55/.42+1.;p=campur(jalankaki(P_,w,.21),dasarp(P_),k)
        if sh=='A1':putarkepala(P_,p,-.35,.02)
        else:g=ez((T-st-.30)/.28);putarkepala(P_,p,-.35*(1-g)-1.0*g,.02);p['root']=(p['root'][0],p['root'][1])
        P_.pose(p);bawakresek(P_,KR);kam((-.62,-4.3,1.58),(-.20,.3,1.12),37) if sh=='A1' else kam((1.0-.10*t,-3.35,1.70),(.02,.25,1.14),35)
if sh=='A3':
    def upd(t):jogets(t+4.5);taruh(P_,.0,-.02,.62);p=dasarp(P_);putarkepala(P_,p,-.62,.0);p['neck']=(p['neck'][0],.05*ez(t/.4),p['neck'][2]);P_.pose(p);bawakresek(P_,KR);kam((.05,-1.32,1.46),(.03,.0,1.43),27)
if sh=='B1':   # nunduk permisi, terus lari
    TB=WK.get('B1',1.7)
    def upd(t):
        r=max(0,t-TB+.12);jogets(t+5.8,1,(.0+3.2*r,.05,.6*ez((t-.3)/.4)));k=ez((t-.15)/.40);b=.80+.16*sn(t*7.5);u=.02+.22*ez((t-.6)/1.)+1.5*r+1.5*r*r;taruh(P_,u,.05,1.10+.35*ez(r/.2));p=dasarp(P_)
        if t>.55:q=jalankaki(P_,2*pi*(1.2*t+3.4*r),.16+.14*ez(r/.3));p['foot.L']=q['foot.L'];p['foot.R']=q['foot.R']
        p['spine']=(b*k,0,0);p['neck']=(-.10*k,0,-.10*k);p['head']=(-.30*k,0,-.25*k);p['root']=((0,.10*k,-.05*k),(.05*k,0,0));a=.72*k;p['hand.L']=lp(p['hand.L'],((.07,-.62,.80+.03*sn(t*7.5)),(1,.3,-.4),(-.05,-1,-.10),(-1,0,0)),k);p['curl.L']=.1;p['hand.R']=lp(p['hand.R'],((-.33,-.20,.70),(-.8,.8,.1),(-.05,-.15,-1),(1,0,0)),k);P_.pose(p);bawakresek(P_,KR);kam((1.10+.25*ez((t-TB)/.7),-3.65,1.62),(.12+.55*ez((t-TB)/.7),.2,1.05),36)
if sh=='C2':
    def upd(t):
        jogets(t+9.8,1);k=ez((t-.42)/.2);d=max(0,t-.42);taruh(P_,.02-VM*d,.05,1.10+.35*k);p=campur(dasarp(P_),mundurkaki(P_,d),k);putarkepala(P_,p,-.75,.0);P_.pose(p);bawakresek(P_,KR);kam((-.20-.4*d,-2.85,1.52),(-.18-.55*d,.1,1.16),37)
if sh=='D1':
    def upd(t):
        u=.75-VM*t;k=1-.85*ez((t-.9)/.5);jogets(t+11.1,k,(u,.05,ez((t-.5)/.5)));taruh(P_,u,.05,RK);p=mundurkaki(P_,t+.9);putarkepala(P_,p,-.40,.0);P_.pose(p);bawakresek(P_,KR);kam((-.55-.20*t,-4.35,1.55),(-.25-.28*t,.3,1.12),38)
if sh=='E1':
    def upd(t):
        u=-1.6-VM*t;jogets(t+13.8,.1,(u,.05,1.));taruh(P_,u,.05,RK);p=mundurkaki(P_,t+.3);putarkepala(P_,p,-.45+.10*sn(t*7),.02);P_.pose(p);bawakresek(P_,KR);kam((u+1.55,-1.25,1.56),(u+.02,.05,1.38),40)
if sh=='E2':   # tiga kepala nengok berjejer
    HPJ=hape(1.2)
    def upd(t):
        P_.o.location=(0,0,-9);KR.location=(0,0,-9);P_.pose(dasarp(P_))
        for i,(h,u,v,r) in enumerate(zip(J_,(-.62,.0,.62),(.0,.10,.20),(-.62,-.72,-.80))):
            k=ez((t-.04-.13*i)/.30);taruh(h,u,v-.0+.10*(1-k),r);p=dasarp(h);p['spine']=(.10,(.16,.02,-.14)[i]*k,0);p['root']=((0,0,(-.10,0,.0)[i]),(0,0,0));putarkepala(h,p,-.25*k+(.35)*(1-k),(.02,.0,.04)[i]);miring(p,(.26,-.12,-.24)[i]*k)
            if i==2:p['hand.R']=((-.13,-.36,1.28),(-1,.4,-.5),(.15,-.35,.9),(.2,1,.2));p['curl.R']=.45
            h.pose(p)
        up();pghp(J_[2],HPJ);kam((-1.35,-2.05,1.46),(-.10,.08,1.30),33)
if sh[0]=='F':
    tempat();gerobak(UO);S_=sayur();P_=mc();KR=emp();kresek(KR,.92);MV.append(KR);UG=uang();TF_=WK.get(sh,1.7)
    def upd(t):
        us=UO-1.18
        if sh=='F1':
            st=1.05;u=UO+1.02-VM*min(t,st);d=ez((t-st+.05)/.30);taruh(P_,u,-.22,RK-2.60*d);taruh(S_,us,-.16,1.12);p=campur(mundurkaki(P_,min(t,st)),dasarp(P_),ez((t-st+.1)/.2));putarkepala(P_,p,-.40*(1-d)+.28*d,.02);q=dasarp(S_);putarkepala(S_,q,-.25-.25*(1-d),.03);m=(P_.uv[0]+us)/2-.02
            k=ez((t-TF_+.30)/.32);G=(m,-.24,1.06);raih(P_,p,'.R',G,(-1,-.1,-.25),(0,-1,.0),k*(1-ez((t-TF_-.12)/.25)),.8,.02);raih(S_,q,'.R',(m-.03,-.20,1.05),(1,-.1,-.2),(0,1,.2),ez((t-TF_+.22)/.25),.75 if t>TF_ else .15,.04);P_.pose(p);S_.pose(q);bawakresek(S_ if t>TF_ else P_,KR);UG.location=(0,0,-9);kam((UO-.30,-3.75,1.52),(UO-.25,.1,1.14),33)
        else:
            taruh(P_,UO-.10,-.22,-1.12);taruh(S_,us+.08,-.16,.95);m=(P_.uv[0]+us)/2+.05;p=dasarp(P_);q=dasarp(S_);a=ez((t-TF_+.28)/.24);b=ez((t-TF_-.08)/.35);raih(S_,q,'.L',(m-.04,-.22,1.18),(1,-.15,.10),(0,.2,1),1,.35);q['hand.R']=((-.30,-.10,.86),(-.6,1,.1),(-.05,-.15,-1),(1,0,0));putarkepala(S_,q,-.18-.20*b,.12*(1-b));miring(q,.14*b);S_.pose(q)
            raih(P_,p,'.R',(m+.07,-.24,1.22),(-1,.05,.05),(0,.3,-1),a*(1-b),.45);p['hand.R']=lp(p['hand.R'],((-.10,-.24,1.18),(-1,.4,-.6),(.5,-.3,.6),(.3,.6,0)),b);putarkepala(P_,p,.45,.10*(1-b)+.05);P_.pose(p);bawakresek(S_,KR);up()
            if t<TF_:UG.location=W(m+.03,-.23,1.225);UG.rotation_euler=(.9,0,-pi/2)
            else:UG.location=ujungjari(P_)+Wd(-.03,-.01,.02);UG.rotation_euler=(.9*(1-b),-.15*b,-pi/2)
            kam((UO-.60,-2.25,1.50),(UO-.60,-.1,1.28),34)
if sh[0]=='G':
    tempat(sd=7);R_=ibuhijab(0);P_=mc();TG_=WK.get('G1',1.1);UG0=UO
    def upd(t):
        T=t if sh=='G1' else t+2.09;u=UG0+1.75-VM*T*.95;taruh(P_,u,-.32,RK);p=mundurkaki(P_,T);a=math.atan2(u-UG0,.42)
        if sh=='G1':
            lambai(P_,p,t,'.R',12,ez((t-TG_+.25)/.25));putarkepala(P_,p,-.50,.02);taruh(R_,UG0-.05,.12,.30);q=dasarp(R_);q['hand.L']=((.15,-.26,1.02),(1,.5,-.5),(-1,-.2,0),(0,1,0));q['hand.R']=((-.12,-.27,1.0),(-1,.5,-.5),(1,-.2,0),(0,1,0));putarkepala(R_,q,max(-1.1,min(1.1,a-.30)),.04);R_.pose(q);P_.pose(p);kam((UG0+.15,-3.35,1.50),(UG0+.22,.0,1.16),37)
        else:   # baru nyapa: nunduk sopan sambil terus mundur
            u=UG0-.42-VM*.6*t;taruh(P_,u,-.32,RK-.15);b=.42*sn(pi*min(1,max(0,(t-.10)/.75)));p=mundurkaki(P_,t,.6);p['spine']=(b+.03,0,0);raih(P_,p,'.R',(u+.16,-.44,1.18-.10*b),(-.2,.6,.6),(-1,.2,0),1,.12,.06);putarkepala(P_,p,-.25,.05);P_.pose(p);taruh(R_,UG0+.08,.12,-.12);q=dasarp(R_);a=math.atan2(u-UG0,.42);k=ez((t-.30)/.35);putarkepala(R_,q,-.45,.05);miring(q,.22*k);q['hand.L']=((.15,-.26,1.02),(1,.5,-.5),(-1,-.2,0),(0,1,0));q['hand.R']=((-.12,-.27,1.0),(-1,.5,-.5),(1,-.2,0),(0,1,0));R_.pose(q);kam((UG0-.36,-2.60,1.52),(UG0-.36,.0,1.24),35)
if sh[0]=='H':
    tempat([('mart',.8,1)] if sh=='H2' else [],orang=1,lalu=[('mobil',(.75,.76,.78),-1.75,-6.,5.)] if sh=='H1' else ());mt=motors(HJ2,plat='B 5 TAR');D_=bapak(1,1,1);P_=mc();helm_(P_,HMC,sembunyi=0);topeng(P_,1);HP_=hape(1.2)
    def upd(t):
        if sh=='H1':
            y=-5+3.0*t;rombongan(mt,D_,P_,y,t,v=1.3);p=supir(D_);putarkepala(D_,p,-.10+.45*ez((t-.7)/.4)*0,.02);D_.pose(p);p=boncengan(P_);putarkepala(P_,p,-.15,.0);P_.pose(p);HP_.location=(0,0,-9);cam((.35,y-3.5,1.62),(1.68,y+.25,1.12),35)
        else:
            D_.ganti(0 if t<WK.get('H2',.8)+.5 else 1);rombongan(mt,D_,P_,0,t,2.2,.3);p=supir(D_);k=ez((t-WK.get('H2',.8)-.3)/.5);p['hand.R']=((-.12,-.33,1.14),(-1,.4,-.5),(.25,-.55,.65),(.1,1,.45));p['curl.R']=.45;putarkepala(D_,p,-.08,.24-.20*k);miring(p,.10*k);D_.pose(p);p=boncengan(P_);p['root']=((-.24,.46,p['root'][0][2]+.03),(0,0,0));p['spine']=(.12,-.06,.0);putarkepala(P_,p,.10,.04);P_.pose(p);up();pghp(D_,HP_);cam((1.50,-1.95,1.60),(2.03,.10,1.44),39)
if sh[0] in 'IL':
    UL=0.
    tempat([(WR[1],0,1)],sd=8);P_=mc()
    if sh!='I2' or 1:B_=bapakg(1);KR=emp();kresek(KR,.92);MV.append(KR)
    V0=-.42;SB=.165
    def diam(h,p,ln=0.):return p
if sh=='I1':
    def upd(t):u=2.1-VM*t;taruh(P_,u,V0,RK+.10);p=mundurkaki(P_,t);putarkepala(P_,p,-.12+.08*sn(t*3),.02);P_.pose(p);taruh(B_,-9,V0,-RK);B_.pose(dasarp(B_));KR.location=(0,0,-9);kam((4.55-.45*t,-1.15,1.58),(u-.15,-.25,1.14),36)
if sh=='I2':
    def upd(t):
        u=.4-VM*.8*t+1.6;taruh(P_,u,V0,RK);p=mundurkaki(P_,t,.76);putarkepala(P_,p,-.42,-.02-.05*ez((t-.3)/.4));P_.pose(p);ub=u-3.9+1.0*t;taruh(B_,ub,V0+.25,-RK);q=mundurkaki(B_,t,.95);B_.pose(q);bawakresek(B_,KR);kam((u+1.42,-1.42,1.55),(u-.02,V0,1.40),43)
if sh=='I3':
    def upd(t):
        r=1.23-t;taruh(P_,SB+VM*r,V0,RK);p=mundurkaki(P_,t);putarkepala(P_,p,-.35,.0);P_.pose(p);taruh(B_,-SB-VM*r,V0,-RK);q=mundurkaki(B_,t+.4);putarkepala(B_,q,.35,.0);B_.pose(q);bawakresek(B_,KR);kam((0,-4.0,1.45),(0,.0,1.12),37)
def tatap(p,s,k,m=0.):   # nengok ke belakang lewat sisi kamera; s=-1 kamu, +1 bapak
    p['spine']=(p['spine'][0]+.0,0,s*.42*k);putarkepala(P_,p,s*(.35+.82*k),.02+m);return p
if sh=='L1':
    def upd(t):
        k=math.exp(-9*t)*cs(22*t)*(1-ez((t-.5)/.2));taruh(P_,SB+.05*abs(k)*(t<.5),V0,RK);p=dasarp(P_);p['spine']=(.02+.16*k,0,0);putarkepala(P_,p,-.35,.18*k);P_.pose(p);taruh(B_,-SB-.05*abs(k)*(t<.5),V0,-RK);q=dasarp(B_);q['spine']=(.02+.16*k,0,0);putarkepala(B_,q,.35,.18*k);B_.pose(q);bawakresek(B_,KR);B_.ganti(1);kam((0,-4.0,1.45),(0,.0,1.12),37)
if sh in('L2','L3'):
    def upd(t):
        k=ez((t-.20)/.95) if sh=='L2' else 1.;m=.16*sn(pi*min(1,max(0,(t-.12)/.42))) if sh=='L3' else 0;taruh(P_,SB,V0,RK);P_.pose(tatap(dasarp(P_),-1,k,m));taruh(B_,-SB,V0,-RK);B_.pose(tatap(dasarp(B_),1,k,m));bawakresek(B_,KR);B_.ganti(1);kam((0,-2.15,1.56),(0,V0,1.36),39)
if sh in('L4','L5'):
    def upd(t):
        if sh=='L4':a=pi*ez((t-.10)/1.05);R__=SB+.10*sn(a)+.095*a/pi;k=1-ez((t-.05)/.3);g=ez((t-.08)/.1)*(1-ez((t-1.05)/.12));d=(R__*cs(a),V0-R__*1.25*sn(a));b=(-R__*cs(a),V0+R__*1.25*sn(a))
        else:r=max(0,t-.18);d=(-SB-.095-VM*r,V0);b=(SB+.095+VM*r,V0);k=0;g=ez((t-.15)/.12)
        taruh(P_,*d,RK);p=campur(tatap(dasarp(P_),-1,k),mundurkaki(P_,t,.95,.21 if sh=='L5' else .10),0 if g==0 else g);p2=tatap(dasarp(P_),-1,k);p['spine']=p2['spine'];p['neck']=p2['neck'];p['head']=p2['head'];P_.pose(p)
        taruh(B_,*b,-RK);q=campur(tatap(dasarp(B_),1,k),mundurkaki(B_,t+.4,.95,.21 if sh=='L5' else .10),0 if g==0 else g);q2=tatap(dasarp(B_),1,k);q['spine']=q2['spine'];q['neck']=q2['neck'];q['head']=q2['head'];B_.pose(q);bawakresek(B_,KR);B_.ganti(1);kam((0,-4.0,1.45),(0,.0,1.12),37 if sh=='L4' else 36)
if sh=='TH':   # gambar thumbnail: kamu mundur di depan, tiga orang bengong di belakang, satu ngerekam
    HPJ=hape(1.2)
    def upd(t):
        taruh(P_,-.06,-1.50,1.0);p=mundurkaki(P_,.55,.95,.26);putarkepala(P_,p,-.88,.0);P_.pose(p);bawakresek(P_,KR)
        for i,(h,u,v,r) in enumerate(zip(J_,(.34,.74,1.13),(.45,.10,.45),(-.42,-.50,-.62))):
            taruh(h,u,v,r);p=dasarp(h);p['spine']=(.10,0,0);putarkepala(h,p,-.12,.02);miring(p,(.14,-.10,-.12)[i])
            if i==1:p['hand.R']=((-.16,-.40,1.16),(-1,.4,-.5),(.15,-.35,.9),(.2,1,.2));p['curl.R']=.45
            h.pose(p)
        up();pghp(J_[1],HPJ);kam((.16,-3.32,1.46),(.24,.0,1.40),40)
