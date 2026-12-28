CEPAT.update(dict(A2=[(0,14)],A3=[(18,54)],B1=[(0,16)],C2=[(0,12)],D1=[(24,63)],E2=[(0,61)],E3=[(0,38)],F1=[(12,45)],F2=[(0,36)],G1=[(0,64)],H1=[(8,30)],H2=[(8,26)],I2=[(18,55)],J1=[(0,39)],L1=[(0,41)]))
sh=shot;TG=1.12   # tinggi salaman
def putarkepala(h,p,rz,rx=0,nz=.45):p['neck']=(rx*.4,0,rz*nz);p['head']=(rx*.6,0,rz*(1-nz));return p
def ngunyah(h,p,t,k=1.):p['head']=(p['head'][0]+.05*k*sn(t*13),p['head'][1]+.03*k*sn(t*6.5),p['head'][2]);return p
def kemulut(h,p,k,q='.R'):   # bakwan ke mulut
    e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;s=-1 if q=='.R' else 1;p['hand'+q]=lp(p['hand'+q],((s*.105,e.y-.115,e.z-.175),(s*1,.3,-.8),(-s*.55,.12,.75),(-s*.35,.9,-.2)),k);p['curl'+q]=lp(p['curl'+q],.62,k);return p
def garuk(h,p,t,k,q='.R'):
    s=-1 if q=='.R' else 1;w=.022*sn(t*17);z=h.top;p['hand'+q]=lp(p['hand'+q],((s*(.185+w),-.02,z+.015+w*.6),(s*1,.25,.1),(-s*.85,-.10,.30),(-s*.35,0,-1)),k);p['curl'+q]=lp(p['curl'+q],.55,k);return p
def salam(a,pa,b,pb,G,k=1.,kb=None):   # a di kiri layar, b di kanan
    d=(V((b.uv[0],b.uv[1],0))-V((a.uv[0],a.uv[1],0))).normalized();n=V((-d.y,d.x,0));raih(a,pa,'.R',G,d+V((0,0,.05)),n,k,.38,.075);raih(b,pb,'.R',G,-d+V((0,0,.05)),-n,k if kb is None else kb,.38,.075)
UM,UB=-.56,.56;RM_,RB=1.16,-1.12   # tempat & hadap kamu / bapak
NGG=(.02,-.03,TG)   # tangan kamu menggantung di sini
def majukan(p,k=1.,G=NGG,h=None):return raih(h or P_,p,'.R',G,(1,-.05,.06),(0,1,.1),k,.10)
if sh[0] in 'ABC' or sh=='D1':
    panggung(0,orang=1);P_=mc();taruh(P_,UM,0,RM_)
    if sh[0] in 'AD':B_=bapakg(0);taruh(B_,UB,.02,RB);BK=bw()
if sh=='D1':M_=mashp();hp=hape(1.2)
AMB=(.10,.52,.95)   # bakwan di tampah
if sh in('A1','A2'):
    def upd(t):
        kb=ez((t-.45)/.55) if sh=='A1' else 1.;p=dasarp(B_);p['spine']=(.03+.05*kb,0,0);raih(B_,p,'.R',(.13,.10,TG-.02),(-1,.10,.05),(0,-1,.0),kb,.14);putarkepala(B_,p,.55,.02);B_.pose(p)
        k=0 if sh=='A1' else ez((t-.12)/.40);p=dasarp(P_);p['spine']=(.02+.06*k,0,0);majukan(p,k,(-.10,-.05,TG));putarkepala(P_,p,-.50+.05*k,.04*kb-.03);P_.pose(p);BK.location=(0,0,-9)
        kam((-.10,-3.05,1.42),(0,.1,1.12),39) if sh=='A1' else kam((-.75,-2.15,1.60),(-.05,.12,1.24),38)
if sh in('A3','A4'):
    TA=WK.get('A3',1.)
    def upd(t):
        p=dasarp(P_);p['spine']=(.08,0,0);majukan(p,1,(-.10,-.05,TG+.004*sn(t*5)));BK.scale=(1.35,)*3
        if sh=='A3':
            a=ez((t-TA+.30)/.35);b=ez((t-TA-.15)/.50);q=dasarp(B_);q['spine']=(.08+.10*a*(1-b),0,.10*a*(1-b));raih(B_,q,'.R',(.13,.10,TG-.02),(-1,.10,.05),(0,-1,0),1,.14);raih(B_,q,'.R',AMB,(-.55,.65,-.55),(-.3,-.2,-1),a,.45);kemulut(B_,q,b);putarkepala(B_,q,.52+.10*a*(1-b),.05+.12*a*(1-b));b>=1 and ngunyah(B_,q,t);B_.pose(q)
            putarkepala(P_,p,-.42,.08*a);P_.pose(p);BK.location=ujungjari(B_) if t>TA+.05 else W(*AMB);kam((.05,-2.65,1.50),(.05,.15,1.16),38)
        else:
            q=dasarp(B_);kemulut(B_,q,1);putarkepala(B_,q,.3);B_.pose(q);BK.location=ujungjari(B_);k=ez((t-.15)/.35);putarkepala(P_,p,-.95*k-.15*(1-k),.02);P_.pose(p);kam((-.10,-1.62,1.52),(-.36,.0,1.36),42)
if sh=='B1':
    def upd(t):
        p=dasarp(P_);k=ez((t-.12)/.42);p['spine']=(.08*(1-k),0,-.10*k);majukan(p,1,(-.10,-.05,TG));garuk(P_,p,t,k);putarkepala(P_,p,-.75*k+.10*sn(t*2.2)*k,-.06*k);p['head']=(p['head'][0],.10*k,p['head'][2]);P_.pose(p);kam((-.35,-2.35,1.50),(-.46,0,1.30),40)
if sh=='C2':   # tangan ke arah kamera
    def upd(t):
        taruh(P_,-.10,.10,.0);p=dasarp(P_);k=ez(t/.30);p['spine']=(.05,0,0);raih(P_,p,'.R',(-.17,-.58,1.20),(.08,-1,.05),(1,.1,0),k,.08);putarkepala(P_,p,.0,.03);P_.pose(p);kam((-.46,-1.50,1.38),(-.10,.10,1.34),23)
if sh=='D1':   # badan memutar seperti menara, tangan tetap lurus
    TD_=WK.get('D1',1.1)
    def upd(t):
        k=ez((t-TD_+.05)/1.15);r=RM_-(RM_+1.30)*k;taruh(P_,UM-.12*k,0,r);p=dasarp(P_);d=V((sn(r-.02),-cs(r-.02),0));p['spine']=(.05,0,0);raih(P_,p,'.R',(P_.uv[0]+d.x*.52+d.y*.10,P_.uv[1]+d.y*.52-d.x*.10,TG+.02),d,V((-d.y,d.x,.1)),1,.08);putarkepala(P_,p,-.10*(1-k),.02);P_.pose(p)
        q=dasarp(B_);kemulut(B_,q,1);putarkepala(B_,q,.35+.2*k,.02);ngunyah(B_,q,t);B_.pose(q);BK.location=ujungjari(B_)
        taruh(M_,-1.68,.12,.75);q=dasarp(M_);q['hand.L']=((.09,-.31,1.16),(1,.4,-.5),(-.25,-.45,.75),(-.1,1,.45));q['curl.L']=.45;putarkepala(M_,q,.0,.42);M_.pose(q);up();pghp(M_,hp,'.L');kam((-.55-.25*k,-3.45,1.60),(-.25-.75*k,.1,1.12),37)
if sh[0] in 'EF':
    panggung(0,orang=1);P_=mc();M_=mashp() if sh[0]=='E' or sh=='F1' else None;hp=hape(1.2) if M_ else None
    if sh[0]=='F':I_=istri();S_=satpam()
if sh[0]=='E':
    def upd(t):
        taruh(P_,-.92,0,-1.18);taruh(M_,-1.90,.04,1.14);n={'E1':0,'E2':.045*sn(t*8.5),'E3':.075*sn(t*13)}[sh];G=(-1.41,.0,TG+n);p=dasarp(P_);p['spine']=(.06,0,0);putarkepala(P_,p,.25,.04+n*.5);q=dasarp(M_);salam(M_,q,P_,p,G)
        if sh!='E3':q['hand.L']=((.16,-.33,1.10),(1,.4,-.5),(-.25,-.6,.65),(-.1,1,.45));q['curl.L']=.45
        if sh=='E1':a=ez((t-.12)/.3);b=ez((t-.75)/.35);putarkepala(M_,q,-.55*a+.75*b*a*.5,.34*(1-a)+.18*b);q['head']=(q['head'][0],.16*b,q['head'][2])
        if sh=='E2':putarkepala(M_,q,-.35+.10*sn(t*3),.02);q['head']=(q['head'][0],.10,q['head'][2])
        if sh=='E3':
            b=.16+.13*sn(t*6.5-1);q['spine']=(b,0,0);putarkepala(M_,q,-.30,-.10);raih(M_,q,'.L',(-1.375,-.075,TG+n+.005),(1,.05,.05),(0,1,0),1,.40,.07);p['spine']=(.10+.05*sn(t*6.5),0,0)
        M_.pose(q);P_.pose(p);up();pghp(M_,hp,'.L') if sh!='E3' else setattr(hp,'location',(0,0,-9))
        {'E1':lambda:kam((-1.05,-1.95,1.56),(-1.62,.05,1.34),40),'E2':lambda:kam((-1.40,-2.75,1.42),(-1.41,.05,1.16),38),'E3':lambda:kam((-1.20,-2.45,1.48),(-1.42,.05,1.20),37)}[sh]()
if sh=='F1':   # geser ke ibu
    TF1=WK.get('F1',.6)
    def upd(t):
        k=ez((t-TF1+.35)/.45);taruh(P_,-.92-1.30*k,-.02-.30*sn(pi*k),-1.18);taruh(M_,-1.90,.55,.25);taruh(I_,-3.10,.04,1.14);n=.05*sn((t-TF1)*11)*ez((t-TF1-.15)/.1);G=(-2.66,.0,1.08+n);p=dasarp(P_)
        if 0<k<1:w=jalankaki(P_,2*pi*t*1.6,.16);p['foot.L']=w['foot.L'];p['foot.R']=w['foot.R']
        raih(P_,p,'.R',(P_.uv[0]-.50,P_.uv[1]+.02,1.10),(-1,.0,.05),(0,-1,0),1,.12);g=ez((t-TF1-.02)/.16);q=dasarp(I_);salam(I_,q,P_,p,G,ez((t-TF1+.15)/.25),g);putarkepala(P_,p,.25,.05);putarkepala(I_,q,-.35,.04);I_.pose(q);P_.pose(p);m=dasarp(M_);putarkepala(M_,m,-.55*k,.02);garuk(M_,m,t,ez((t-.7)/.4));M_.pose(m);hp.location=(0,0,-9);kam((-1.75-.35*k,-3.0,1.46),(-1.62-.72*k,.1,1.12),37)
if sh=='F2':   # satpam hormat, tangannya disalamin
    def upd(t):
        taruh(P_,-3.30,.0,-1.18);taruh(S_,-4.22,.04,1.10);taruh(I_,-2.62,.55,-.45);q=dasarp(S_);k=ez((t-.22)/.22);n=.055*sn((t-.4)*12)*ez((t-.4)/.1);e=S_.eyeC[0].z
        q['hand.R']=((-.150,-.115,e+.035),(-1,.1,-.15),(.75,.05,.45),(.2,.6,-.75));q['curl.R']=.04;p=dasarp(P_);G=(-3.76,.0,TG+n);raih(P_,p,'.R',(-3.80,.0,TG),(-1,0,.05),(0,-1,0),1,.12);salam(S_,q,P_,p,G,k,ez((t-.36)/.1));p['spine']=(.06,0,0);putarkepala(P_,p,.25,.04);putarkepala(S_,q,-.30,.04*k);S_.pose(q);P_.pose(p);i=dasarp(I_);putarkepala(I_,i,-.40,.03);I_.pose(i);kam((-3.55,-2.65,1.48),(-3.68,.1,1.20),39)
if sh[0] in 'GHJ':TN_=panggung(1 if sh!='G1' and sh!='G2' else 0,orang=1);P_=mc();taruh(P_,UM,0,RM_)
if sh=='G1':
    antrean(26)
    def upd(t):
        majuantre(t);n=.05*sn(t*13);p=dasarp(P_);p['spine']=(.06,0,0);raih(P_,p,'.R',(-.04,-.03,TG+n),(1,0,.05),(0,1,0),1,.30);putarkepala(P_,p,-1.0,.03);P_.pose(p);kam((-2.75+.08*t,-2.25,1.80),(.95,.0,1.10),29)
if sh=='G2':
    antrean(20);[bpy.data.batch_remove([a[0],*a[0].children_recursive]) for a in AT[4:7]];AT[:]=AT[:4]+AT[7:];Q1=ibuhijab(1);Q2=mashp();Q3=satpam()
    def upd(t):
        majuantre(t);k=ez((t-WK.get('G2',1.)+.1)/.3)
        for i,(h,u) in enumerate(((Q1,3.62),(Q2,4.34),(Q3,5.06))):
            taruh(h,u,-.18,(-.75,-.55,-.62)[i]);p=dasarp(h);putarkepala(h,p,(-.35,.45,-.45)[i]*(1-k)+(.45,-.40,.50)[i]*k,.02);p['head']=(p['head'][0],(.10,-.12,.12)[i]*k,p['head'][2])
            if i==1:   # angkat bahu
                for q,s in(('.L',1),('.R',-1)):p['hand'+q]=lp(p['hand'+q],((s*.36,-.24,1.16),(s*.6,.5,-.8),(s*.75,-.6,.12),(0,.1,1)),k);p['curl'+q]=.15
                p['spine']=(-.02*k,0,0)
            h.pose(p)
        kam((3.95,-3.05,1.56),(4.33,-.1,1.26),32)
if sh=='H1':   # tenda + pelaminan jatuh dari langit
    antrean(9);PLM=[o for o in bpy.data.objects if o.name.startswith('pp') and abs(o.dimensions.x-3.)<.01 and o.parent][0].parent;MV.append(PLM);ZH=WK.get('H1',.6)+.10;zt,zp=TN_.location.z,PLM.location.z
    def jtuh(t,t0):
        if t<t0:return 6.*max(0,1-(1-(t0-t)/.30)) if t0-t<.30 else 9.
        return .10*abs(sn((t-t0)*11))*math.exp(-6*(t-t0))
    def upd(t):
        majuantre(t);TN_.location.z=zt+jtuh(t,ZH);PLM.location.z=zp+jtuh(t,ZH+.22);n=.05*sn(t*12);p=dasarp(P_);p['spine']=(.06,0,0);raih(P_,p,'.R',(-.04,-.03,TG+n),(1,0,.05),(0,1,0),1,.30);putarkepala(P_,p,-.75,-.10*ez((t-ZH-.1)/.2)*(1-ez((t-ZH-.5)/.3)));P_.pose(p);kam((-.75,-5.2,1.75),(.35,.3,1.55),32)
if sh=='H2':
    antrean(8,u0=1.32);I_=ibuhijab(0);AM=[amplop() for _ in range(5)];TH_=WK.get('H2',.5)
    def upd(t):
        majuantre(t);taruh(I_,.42,.02,-1.10);k=ez((t-TH_+.25)/.35);u=ez((t-TH_-.18)/.35);p=dasarp(P_);raih(P_,p,'.L',(-.36,-.27,1.13),(.75,-.35,.35),(-.2,-.2,1),1,.45,.09);A_=V((.02,-.05,1.18)).lerp(V((-.30,-.24,1.25)),u);raih(P_,p,'.R',A_+V((-.05,0,-.02)),(.8,.1,.25),(0,1,.3),ez((t-.1)/.3),.45);putarkepala(P_,p,-.55,.05);P_.pose(p)
        q=dasarp(I_);raih(I_,q,'.R',(.10,.0,1.16),(-1,-.1,.15),(0,-.6,-.6),k*(1-ez((t-TH_-.35)/.4)),.45);putarkepala(I_,q,.35,.03);I_.pose(q);up();c=(P_.o.matrix_world@P_.pm['finger3-1.L']).translation
        for i,a in enumerate(AM[:4]):a.location=c+Wd(.015*i-.01,-.02-.008*i,.085+.006*i);a.rotation_mode='XYZ';a.rotation_euler=(.0,-.30+.20*i,-pi/2+.15)
        a=AM[4];a.location=W(*A_)+Wd(.02,-.02,.03) if t>TH_ else ujungjari(I_)+Wd(-.05,-.02,.02);a.rotation_euler=(0,.05,-pi/2);kam((-.10,-2.30,1.52),(-.06,.1,1.26),39)
if sh[0]=='I':
    AIRB=mat('airb',(.22,.58,.95),.05,coat=1,emit=.25);panggung(1);P_=mc();I_=istri();ARM=[sph('airm',(0,0,-5),.0075,AIRB,(.8,.55,1.7)) for _ in range(4)]
    def nangis(t):
        up()
        for i,a in enumerate(ARM):s=1 if i%2 else -1;e=V(I_.eyeC[0]) if V(I_.eyeC[0]).x*s>0 else V(I_.eyeC[1]);q=((t*.9+i*.27)%1.);r=muka_r(I_,e.x+s*(.006+.008*q),e.z-.020-.055*q);a.location=I_.o.matrix_world@(I_.pm['head']@I_.rest['head'].inverted()@r);a.scale=(min(1,q*6),)*3
if sh=='I1':
    def upd(t):
        taruh(P_,UM,0,RM_);taruh(I_,.36,.02,-.72);p=dasarp(P_);raih(P_,p,'.R',(-.10,-.05,TG),(1,0,.05),(0,1,0),1,.12);putarkepala(P_,p,-.2,.03);P_.pose(p);q=dasarp(I_);s=.03*abs(sn(t*9));e=I_.eyeC[0].z;q['spine']=(.08+s,0,0);putarkepala(I_,q,.38,.06+s);q['head']=(q['head'][0],.10,q['head'][2]);q['hand.L']=((.165,-.15,e-.15+.012*sn(t*9)),(1,.4,-.7),(-.35,.15,.8),(-.7,.7,0));q['curl.L']=.75;q['hand.R']=((-.10,-.21,1.10),(-1,.5,-.5),(1,-.1,.2),(0,1,0));I_.pose(q);nangis(t);kam((.0,-1.45,1.46),(.27,.0,1.37),42)
if sh=='I2':
    T2=WK.get('I2',1.17)
    def upd(t):
        k=ez((t-.05)/.42);taruh(P_,-.20,.0,1.45);taruh(I_,.62-.50*k,.10,-1.55);p=dasarp(P_);n=max(0,sn((t-T2)*2*pi/.34+pi/2)) if t>T2-.17 else 0;p['spine']=(.05,0,0);c=ez((t-.25)/.35);raih(P_,p,'.R',(.26+.05*n,-.03,1.23),(-.05,1,-.12),(-1,.1,0),c,.10,.07,(-.9,-.3,-.5));raih(P_,p,'.L',(.27,.14,1.08),(.10,-1,.1),(-1,0,0),c,.12,.07);putarkepala(P_,p,-.45,.0);p['head']=(p['head'][0],-.04,p['head'][2]);P_.pose(p)
        q=dasarp(I_);s=.02*sn(t*10);q['spine']=(.14*k+s,0,0);putarkepala(I_,q,-.25*k,.20*k);raih(I_,q,'.R',(-.33,.12,1.14),(-.1,-1,.1),(1,0,0),k,.15,.07);raih(I_,q,'.L',(-.33,-.04,1.24),(-.1,1,.1),(1,0,0),k,.15,.07);I_.pose(q);nangis(t);kam((1.15,-1.85,1.62),(-.10,.03,1.33),42)
if sh[0]=='J':
    antrean(9,u0=2.05 if sh=='J1' else 1.55);B_=bapakg(0);O2=satpam() if sh=='J1' else None
    def upd(t):
        majuantre(t);k=ez((t-.45)/.75);p=dasarp(P_);n=.05*sn(t*12)*(1-ez((t-.35)/.15)) if sh=='J1' else 0;p['spine']=(.05,0,0);raih(P_,p,'.R',(-.05,-.03,TG+n),(1,0,.05),(0,1,0),1,.25);putarkepala(P_,p,-.45+.25*k,.02);P_.pose(p)
        q=dasarp(B_);taruh(B_,1.30 if sh=='J1' else .75,.02,RB+.15)
        if sh=='J2':a=ez((t-1.25)/.4);putarkepala(B_,q,.35-.0*a,.02);q['head']=(q['head'][0],.0,q['head'][2]);B_.pose(q);kam((.02,-1.95,1.52),(.62,.05,1.33),42)
        else:
            putarkepala(B_,q,.30,.02);B_.pose(q);taruh(O2,.44+.25*k,.0-1.55*k,RB+(1.9)*ez((t-.40)/.25)*0+(-.35)*k);r=jalankaki(O2,2*pi*t*1.7,.24*k) if k>0 else dasarp(O2);raih(O2,r,'.R',(-.04,-.03,TG+n),(-1,0,.05),(0,-1,0),1-ez((t-.32)/.25),.3);putarkepala(O2,r,.2);O2.pose(r);kam((-.25,-3.6,1.52),(.35,.1,1.20),37)
if sh[0] in 'KL':
    panggung(1);P_=mc();B_=bapakg(1);BK=bw();taruh(P_,UM,0,RM_);taruh(B_,UB,.02,RB)
    if sh in('K1','L1','L4'):antrean(9,u0=1.42)
    def bapakulur(t,k=1.,rz=.30,ln=0.):q=dasarp(B_);q['spine']=(.03+.06*k,0,0);raih(B_,q,'.R',(.09,.02,TG+.004*sn(t*4)),(-1,0,.05),(0,-1,0),k,.10);putarkepala(B_,q,rz,.03);q['head']=(q['head'][0],ln,q['head'][2]);B_.pose(q)
    AMK=(-.14,.42,.95)
if sh=='K1':
    def upd(t):majuantre(t);bapakulur(t,ez((t-.35)/.55));p=dasarp(P_);putarkepala(P_,p,-.30,.03);P_.pose(p);BK.location=(0,0,-9);kam((-.10,-3.05,1.42),(0,.1,1.12),39)
if sh=='K2':
    def upd(t):bapakulur(t,1,.10-.10*0,.05*sn(t*1.2));p=dasarp(P_);putarkepala(P_,p,-.30,.10);P_.pose(p);BK.location=(0,0,-9);kam((-.42,-1.55,1.50),(.36,.03,1.33),40)
if sh=='L1':
    def upd(t):
        majuantre(t);B_.ganti(0);bapakulur(t);a=ez((t-.10)/.40);b=ez((t-.62)/.40);c=ez((t-1.12)/.45);p=dasarp(P_);m=b*(1-c);taruh(P_,UM+.14*m,.06*m,RM_+.80*m);p['spine']=(.04+.05*a+.20*m,0,0);raih(P_,p,'.R',(-.16,-.10,TG+.02),(1,0,.05),(0,1,0),a,.12);raih(P_,p,'.R',AMK,(.55,.65,-.55),(.3,-.2,-1),b,.45);kemulut(P_,p,c);putarkepala(P_,p,-.35-.55*m,.03+.10*m);P_.pose(p);BK.location=ujungjari(P_) if t>1.05 else W(*AMK);kam((-.05,-2.75,1.48),(0,.12,1.15),38)
if sh=='L2':
    def upd(t):bapakulur(t);p=dasarp(P_);kemulut(P_,p,1-.35*ez((t-.45)/.4));putarkepala(P_,p,-.70,.0);ngunyah(P_,p,t,1.2);P_.pose(p);BK.location=ujungjari(P_);kam((-.16,-1.50,1.52),(-.42,.0,1.38),42)
if sh=='L3':
    def upd(t):B_.ganti(1);bapakulur(t,1,.55);p=dasarp(P_);kemulut(P_,p,.65);P_.pose(p);BK.location=ujungjari(P_);kam((.02,-1.62,1.52),(.36,.02,1.38),42)
if sh=='L4':
    def upd(t):majuantre(t*.3);B_.ganti(1);bapakulur(t,1,.30);p=dasarp(P_);k=.5+.5*ez((t-.45)/.25);kemulut(P_,p,k);putarkepala(P_,p,-.25,.0);ngunyah(P_,p,t,.8*(t>.7));P_.pose(p);BK.location=ujungjari(P_);kam((-.10,-3.45,1.46),(.15,.1,1.20),37)
if sh=='TH':   # gambar thumbnail: tangan menggantung, bapaknya makan bakwan
    panggung(0,orang=0);P_=mc();B_=bapakg(0);BK=bw(1.9);taruh(P_,-.31,.0,.62);taruh(B_,.33,.12,-.40)
    def upd(t):
        p=dasarp(P_);p['spine']=(.05,0,0);raih(P_,p,'.R',(-.10,-.52,1.17),(.75,-.55,.10),(.5,.8,.1),1,.08);putarkepala(P_,p,-.42,.0);P_.pose(p);q=dasarp(B_);kemulut(B_,q,1);q['hand.R']=(V(q['hand.R'][0])+V((-.05,-.04,-.05)),*q['hand.R'][1:]);putarkepala(B_,q,.28,.0);B_.pose(q);BK.location=ujungjari(B_)+Wd(0,-.02,.02);kam((.0,-1.95,1.46),(.02,.0,1.475),48)
