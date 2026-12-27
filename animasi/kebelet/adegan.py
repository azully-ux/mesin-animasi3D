W_=json.load(open(RD+'waktu.json'));CEPAT.update(A1=[(12,44)],C1=[(0,999)],C2=[(0,999)],C3=[(0,999)],F1=[(20,60)],E2=[(30,60)],F2=[(0,14)],H2=[(28,50)])
def ML_(k,t0,d=1.8):   # gerak mulut: ikut suara asli, atau perkiraan kalau suara belum ada
    if k in _VO:return mulut((k,t0))
    return lambda t:(.35+.55*abs(sn((t-t0)*13))*(.6+.4*sn((t-t0)*5))) if 0<t-t0<d else 0
def pencet(h,W,b,q='.R'):   # telunjuk tepat di titik W (dunia)
    for _ in range(4):
        diri(h,**b);up();tp=h.o.matrix_basis@(h.pm['finger2-3'+q]@h.rest['finger2-3'+q].inverted()@V(h.TL['finger2-3'+q]));d=h.o.matrix_basis.to_3x3().inverted()@(V(W)-tp);p=list(b['hand'+q]);p[0]=tuple(V(p[0])+d);b['hand'+q]=tuple(p)
G_1=lambda t,a,b:math.exp(-((t-a)/b)**2)
def tarik(t,a,d):return ez((t-a)/d)
MKN={}
def makan(h,t,s,r,nengok=0,arah=0,henti=0,**kw):   # duduk makan; r = dict duduk; nengok 0..1 ke arah (rad)
    u=(t/2.1+s*.37)%1;m=(ez(u/.25) if u<.45 else 1-ez((u-.45)/.25))*(1-henti);kn=.10*abs(sn(t*8+s))*(1-henti)*(u>.5)
    b=dict(r);b.update(spine=(.16-.06*henti+.01*hal(s,t),0,arah*.25*nengok),neck=(.12-.06*nengok+.05*m,0,arah*.30*nengok),head=(.20-.16*nengok-.05*m+.02*hal(s+2,t),.03*hal(s+3,t),arah*.45*nengok),look=(arah*.12*nengok,-.12*(1-nengok)),jaw=.03+kn+.16*m,lid=max(.04-.25*nengok,kedip(s,t)),naik=.2+.8*nengok,cemas=.1)
    a=V((-.20,-.36,.86));q=V((-.045,-.20,1.12));b['hand.R']=(tuple(a.lerp(q,m)),(-1,.35,-.6),tuple(V((.25,-1,.0)).lerp(V((.55,.1,.9)),m)),tuple(V((.1,.0,-1)).lerp(V((.2,.9,.1)),m)));b['curl.R']=(.4,.5,.6,.75,.85);b['hand.L']=((.20,-.36,.835),(1,.35,-.5),(-.3,-1,0),(0,0,-1));b['curl.L']=.15;b.update(kw);diri(h,**b)
def keluarga(kamu_=1,adik=1,yk=-.40):
    F={};x,y=MJ
    for n,b,p,r in(('papa',lambda:bapak2(1),(x-1.16,y),pi/2),('mama',tante,(x+1.16,y),-pi/2),('teman',teman,(x-.50,y+.70),0),('kamu',kamu,(x,y+.70),0),('adik',bocah,(x+.50,y+.70),0)):
        if n=='kamu' and not kamu_ or n=='adik' and not adik:continue
        h=b();h.o.location=(*p,0);h.o.rotation_euler=(0,0,r);kursi(*p,r);F[n]=h;h.dd=duduk(h,yk)
        if n=='mama':rokduduk(h,(.02,.12,.12),.462,-.42)
        if n=='adik':h.dd=duduk(h,-.34,.455/.8,.09,.10)
    return F
def getar(G,t,k,s=1.):   # meja & isinya bergetar
    for e,j,p in G['brg']:
        if not hasattr(e,'L0') and 'L0' not in e:e['L0']=tuple(e.location)
        L=V(e['L0']);a=k*j;e.location=L+V((.004*a*sn(t*83+p),.004*a*sn(t*71+p*2),abs(.010*a*sn(t*47+p*3))));e.rotation_euler=(.05*a*sn(t*61+p),.05*a*sn(t*67+p*1.7),e.rotation_euler.z)
    me=G['kuah'].data
    if 'z0' not in G:G['z0']=[v.co.copy() for v in me.vertices]
    for v,c in zip(me.vertices,G['z0']):r=math.hypot(c.x,c.y);v.co.z=c.z+k*(.0055*sn(r*150-t*60)+.004*sn(c.x*70+t*51)*sn(c.y*80-t*43))
    me.update()
    for i,o in enumerate(G['isi']):o.location.z=.064+k*.010*abs(sn(t*39+i*2))
RP=lambda t,a,b:min(1,max(0,(t-a)/(b-a)))
if shot in('A1','A2','A3','C2','D1','D2'):
    G=ruang(wc=0);F=keluarga();K,P_,I,T_,B_=[F[n] for n in('kamu','papa','mama','teman','adik')];x,y=MJ;kr=keringat(K) if shot in('A2','A3') else None
    def semua(t,ng,tt,skip=()):   # ng: fungsi (nama)->0..1 menengok ke kamu
        for n,s,ar in(('papa',1.3,.55),('mama',2.7,-.55),('teman',4.1,1.05),('adik',5.9,-1.05)):
            if n not in skip:q=ng(n);makan(F[n],t,s,F[n].dd,q,ar,min(1,q*1.5))
if shot=='A1':   # makan bareng, perut bunyi, satu meja nengok
    tk=W_['A1']
    def upd(t):
        semua(t,lambda n:tarik(t,tk+.30+dict(papa=.10,mama=.0,teman=.16,adik=.24)[n],.16),t)
        g=ez((t-tk)/.05)*(1-ez((t-tk-.62)/.2));m=1-ez((t-tk+.05)/.1);gt=.010*sn(t*88)*g;b=dict(K.dd);r0=b['root'][0];b['root']=((r0[0]+gt,r0[1],r0[2]),(0,0,0))
        makan(K,t,.2,b,henti=1-m,spine=(.15+.12*g,0,gt),neck=(.12,0,0),head=(.16-.12*ez((t-tk)/.1),0,0),lid=-.55*ez((t-tk)/.06),naik=1.3*ez((t-tk)/.08),cemas=1.0*ez((t-tk)/.1),jaw=.05,senyum=-.4*ez((t-tk)/.1),look=(.16*sn(3.2*(t-tk-.5))*ez((t-tk-.5)/.2),0))
        q=ez((t-tk-.02)/.20);q2=ez((t-tk-.62)/2.2);p0=V((x+.10,-1.85,1.95));p1=V((x,-.02,1.30));p=p0.lerp(p1,q).lerp(V((x,.20,1.28)),q2);a=V((x,1.0,1.12)).lerp(V((x,1.45,1.18)),q);cam(p,a,24+6*q+9*q2,(V((x,1.4,1.2))-p).length,5.6);S.camera.rotation_euler.rotate_axis('Z',.05*q*(1-q2)-.02*q2)
elif shot=='A2':   # kamu nahan; temen ngintip dari samping
    def upd(t):
        semua(t,lambda n:1,t,('teman','adik'));d=ez((t-.9)/.7);b=dict(T_.dd);b['root']=((.10*d,.02,b['root'][0][2]),(0,.10*d,0));makan(T_,t,4.1,b,1,1.05,1,lid=.30*d+.02,naik=1.*(1-d)-.2*d,cemas=-1.*d,jaw=.10*(1-d));b=dict(B_.dd);makan(B_,t,5.9,b,1,-1.05,1,jaw=.30,lid=-.2)
        ey=.24*(1 if int(t*2.6)%2 else -1);j=.0025*sn(t*86);b=dict(K.dd);b['root']=((j,.02,b['root'][0][2]),(0,0,0));kp=ez((t-1.7)/.25)
        makan(K,t,0,b,henti=1,spine=(.20,0,j*2),neck=(.05,0,0),head=(.04,.03*sn(t*2),0),look=(ey,0),lid=-.45+.5*kp*0,naik=1.1,cemas=1.3,senyum=.9*ez((t-1.1)/.3)-.3,jaw=.10+.05*sn(t*30)*ez((t-1.1)/.3));kr(t,1.);p=V((x+.02,.50-.0*t,1.26)).lerp(V((x,.72,1.23)),t/3);cam(p,(x-.03*ez(t/2),1.42,1.185),34,(V((x,1.40,1.2))-p).length,4)
elif shot=='A3':   # angkat telunjuk pelan-pelan, minta izin
    k=W_['A3k'];ml=ML_('K11',k)
    def upd(t):
        a=ez((t-k+.75)/.55);wg=.35*sn(t*9)*(t>k);semua(t,lambda n:1,t,());b=dict(K.dd);b['root']=((0,.02,b['root'][0][2]+.05*a),(0,0,0));j=.002*sn(t*80)
        makan(K,t,0,b,henti=1,spine=(.10-.06*a,0,j),neck=(.04,0,-.10*a),head=(.03-.04*ml(t),.10*a,-.16*a),look=(-.10,0),lid=-.25,naik=1.0,cemas=1.3,senyum=1.3*a-.2,jaw=.06+.42*ml(t),**{'hand.R':(tuple(V((-.20,-.36,.86)).lerp(V((-.24,-.24,1.20)),a)),(-1,.3,-.8),(.05*wg,-.25,1) if a>.4 else (.2,-1,.2),(0,-1,-.2) if a>.4 else (0,0,-1)),'curl.R':(.75,.02,.85,.9,.95)});kr(t,1.)
        lk=ez((t-k-1.3)/.3);makan(I,t,2.7,I.dd,1,-.55,1,lid=.30*lk,cemas=-.9*lk,naik=.8-.4*lk);p=V((x+.55,-.55,1.45)).lerp(V((x+.42,-.25,1.38)),ez(t/3.2));cam(p,(x-.02,1.40,1.14),32,(V((x,1.4,1.2))-p).length,5)
elif shot=='C2':   # meja bergetar: teh, kuah, piring
    fk=terbang(16,(x+.02,y-.06,MZ+.07),4,(.5,.5),(.8,1.9),lambda i:sph('tts',(0,0,0),.006+.004*(i%3),mat('kuah',(.62,.30,.06),.08,coat=1)))
    def upd(t):
        k=.35+.9*RP(t,0,1.4)
        for n,s,ar in(('papa',1.3,.0),('mama',2.7,-.0),('teman',4.1,-.9),('adik',5.9,-1.)):
            g=.012*k*sn(t*77+s*3);b=dict(F[n].dd);r=b['root'][0];b['root']=((g*1.6,r[1],r[2]+.016*k*abs(sn(t*41+s))),(0,.05*k*sn(t*37+s),0));makan(F[n],t,s,b,.45,ar*.35,1,spine=(-.02,0,0),head=(-.04,.06*k*sn(t*43+s),ar*.12),look=(ar*.10,0),lid=-1.,naik=1.8,cemas=1.2,jaw=.70+.18*sn(t*60+s),senyum=-.4)
        K.o.location.x=60;getar(G,t,k);fk(t-.25);p=V((x-.30,-.62,1.36)).lerp(V((x-.05,-.30,1.24)),t/1.6);cam(p,V((x-.02,y+.20,.98))+V((0,0,.03*t)),25,(V((x,y-.1,.84))-p).length,4)
elif shot in('D1','D2'):   # hening. "Pah... di luar ada yang balapan?"
    ml=ML_('M13',W_['D1'],2.2);kp=cemilan(1);kp.scale=(1.5,)*3;MV.append(kp);K.o.location.x=60;sy=sph('ky',(0,0,0),.02,mat('kang',(.05,.20,.03),.5,noise=.4,scale=30,coat=.4),(2.2,1.2,.35),noise=.5,seed=3);MV.append(sy)
    G['foto'][1].rotation_euler=(0,.42,0);G['foto'][0].rotation_euler=(0,-.2,0)
    def upd(t):
        for n,s in(('teman',4.1),('adik',5.9)):makan(F[n],0,s,F[n].dd,.4,(-1.2 if n=='teman' else -1.),1,lid=max(-.45,kedip(s,t)),naik=1.2,cemas=.8,jaw=.25,look=(.12*sn(t*1.3+s),0))
        t+=1.4*(shot=='D2')*0;q=ez((t-W_['D1']+.35)/.3);makan(I,0,2.7,I.dd,.7,.0,1,lid=max(-.3,kedip(1.1,t)),naik=1.0,cemas=.5,jaw=.10+.42*ml(t),head=(.02,.08*q,-.05+.04*hal(2,t)),look=(.0,.0))
        ch=.12*abs(sn(t*4.6))*(t>2.2);makan(P_,0,1.3,P_.dd,.0,0,1,head=(.04,0,.02*hal(1,t)),neck=(.05,0,0),look=(0,0),lid=.12+max(0,kedip(.6,t)-.12),naik=-.1,cemas=-.5,jaw=.03+ch);up()
        z=P_.top+.022;h=kpl(P_,(.02,P_.eyeC[0].y+.09,z));u=RP(t,.35,.80);kp.location=h+V((0,0,.55*(1-u*u)));kp.rotation_euler=(.3+5*(1-u),.2,2*u);sy.location=kpl(P_,(-.035,P_.eyeC[0].y-.012,P_.eyeC[0].z+.052));sy.rotation_euler=(.9,.2,0);G['lampu'].rotation_euler=(.10*math.exp(-t*.5)*sn(t*3.6),.16*math.exp(-t*.5)*sn(t*3.3),0)
        if shot=='D1':cam((x,-1.72,1.78),(x,.9,1.02),23.0,2.7,8)
        else:p=V((x-.18,.18,1.33)).lerp(V((x-.02,.26,1.31)),ez(t/3.));q_=V((x+1.10,y+.02,1.10));cam(p,q_,33,(q_-p).length,4)
elif shot in('B1','C3'):   # penampang: WC & meja makan sebelahan
    G=ruang();F=keluarga(0,shot=='C3');K=kamu();x,y=MJ;KX,KY_=-.70,1.44;K.o.location=(KX,KY_,0);K.dd=duduk(K,-.40,.40,.10);P_,T_,I=F['papa'],F['teman'],F['mama']
    def jkw(t,g=0,**k):b=dict(K.dd);r=b['root'][0];b['root']=((g,.06,r[2]+.02),(0,0,0));b.update(dict(spine=(.34,0,0),neck=(.10,0,0),head=(-.04,0,0),**{'hand.L':((.135,-.36,.66),(1,.2,-.2),(-.1,-1,-.35),(0,.0,-1)),'hand.R':((-.135,-.36,.66),(-1,.2,-.2),(.1,-1,-.35),(0,.0,-1)),'curl.L':.5,'curl.R':.5}));b.update(k);diri(K,**b)
    if shot=='B1':
        def upd(t):
            tg=G_1((t+.1)%1.15,.35,.05);[makan(F[n],t,s,F[n].dd,0,0,0) for n,s in(('papa',1.3),('teman',4.1),('mama',2.7))];l=ez((t-1.3)/.25);jkw(t,.0,look=(.24*l,0),head=(-.04,0,.30*l),neck=(.10,0,.16*l),lid=-.35*l-.05,naik=.7+.5*l,cemas=1.2,senyum=-.4,jaw=.06)
            q=ez((t+.05)/.35);p=V((1.5,-2.5,1.45)).lerp(V((.12,-2.42,1.36)),q);p=p.lerp(V((.02,-1.60,1.22)),ez((t-.5)/3.));cam(p,(.98*(1-q)+.02*q,1.2,1.06),23,None)
    else:   # puncak ledakan: kamera mundur, semuanya terbang
        B_=F['adik'];fk=terbang(30,(x+.56,y+.10,MZ+.26),7,(1.0,.7),(1.8,3.4),lambda i:cemilan(3),1.4);fs_=terbang(18,(x+.02,y-.06,MZ+.07),9,(.9,.9),(1.2,2.6),lambda i:sph('tts',(0,0,0),.008+.005*(i%3),mat('kuah',(.62,.30,.06),.08,coat=1)));ft=terbang(10,(x-.32,y-.12,MZ+.05),11,(.9,.9),(1.4,3.0),lambda i:box('tpt',(0,0,0),(.055,.045,.014),mat('tmp',(.60,.33,.09),.7,noise=.35,scale=45,bump=.9,bscale=70),.004))
        pc=[o for o in P_.o.children if 'peci' in o.name];gy=[o for o in bpy.data.objects if o.name.startswith('gy') and o.parent is None and o.type=='EMPTY']
        def upd(t):
            k=1.+.5*RP(t,0,1.2);kr_=1-ez((t-1.72)/.05);k*=kr_
            for n,s,ar in(('papa',1.3,0),('mama',2.7,0),('teman',4.1,-.6),('adik',5.9,.5)):
                g=.016*k*sn(t*77+s*3);b=dict(F[n].dd);r=b['root'][0];b['root']=((g,r[1],r[2]+.012*k*abs(sn(t*41+s))),(0,.04*k*sn(t*37+s),0));z_=F[n].H['jaw'].z
                makan(F[n],t,s,b,.5,ar,1,spine=(-.06,0,0),lid=-.8,naik=1.6,cemas=1.,jaw=.55+.15*sn(t*60+s),senyum=-.3,**({'hand.L':((.24,-.44,1.18),(1,.2,-.3),(.2,-.3,1),(0,-1,0)),'hand.R':((-.24,-.44,1.18),(-1,.2,-.3),(-.2,-.3,1),(0,-1,0)),'curl.L':.05,'curl.R':.05} if n in('mama','teman') else {}))
            jkw(t,.016*k*sn(t*91),spine=(.30,0,.05*k*sn(t*43)),head=(-.22,.10*k*sn(t*57),.05*sn(t*49)*k),lid=1. if kr_>.5 else -.6,naik=-.4,cemas=-1.4,senyum=-.9,jaw=.42*k)
            getar(G,t,2.2*k);fk(t-.05);fs_(t);ft(t-.02);G['lampu'].rotation_euler=(.5*sn(t*8)*RP(t,0,.5),.6*sn(t*7+1)*RP(t,0,.5),0)
            for i,e in enumerate(G['foto']):e.rotation_euler=(0,(.05*sn(t*70+i)*k)+(.5*ez((t-.7)/.15) if i==1 else 0),0)
            q=min(1,max(0,t-.45)/1.0);G['foto'][2].location.z=max(1.10,2.35-4.9*max(0,t-.45)**2)
            q=RP(t,0,1.75);p=V((-.60,-.35,1.30)).lerp(V((.84,-2.05,1.55)),ez(q*1.15));cam(p,V((-.66,1.3,1.02)).lerp(V((.88,1.2,1.08)),ez(q*1.15)),22,None);S.camera.rotation_euler.rotate_axis('Z',.10*sn(q*5)*(1-q))
elif shot in('B0','B2','B3','C1','E1'):
    G=ruang(makan=0);K=kamu();KX,KY_=-.70,1.44;K.o.location=(KX,KY_,0);K.dd=duduk(K,-.40,.40,.10);kr=keringat(K) if shot!='B0' else None
    def jkw(t,g=0,**k):b=dict(K.dd);r=b['root'][0];b['root']=((g,.06,r[2]+.02),(0,0,0));b.update(dict(spine=(.34,0,0),neck=(.10,0,0),head=(-.04,0,0),**{'hand.L':((.135,-.36,.66),(1,.2,-.2),(-.1,-1,-.35),(0,.0,-1)),'hand.R':((-.135,-.36,.66),(-1,.2,-.2),(.1,-1,-.35),(0,.0,-1)),'curl.L':.5,'curl.R':.5}));b.update(k);diri(K,**b)
    if shot=='B0':   # jalan pinguin: lutut rapat, langkah semut
        K.o.rotation_euler=(0,0,-pi/2);fz=K.H['foot.L'].z;hz=K.H['upperleg01.L'].z
        def upd(t):
            f=t*3.4;a=f%1;L=int(f)%2;st=.085;X0=2.55-st*f;fl=-st*(1-a);sw=lambda on,s:((s*.045,(-.045+.09*(1-a) if not on else .045-.09*a)*1. ,fz+(.035*sn(pi*a) if on else 0)),(s*-.10,-1,0));K.o.location=(X0,1.15,0);K.o.rotation_euler=(0,0,-pi/2)
            diri(K,root=((.012*sn(pi*f),0,-.045+.006*abs(sn(pi*f))),(0,.05*sn(pi*f),0)),**{'foot.L':sw(L==1,1),'foot.R':sw(L==0,-1)},spine=(.14,.04*sn(pi*f),0),neck=(.0,0,.30*ez((t-.6)/.2)),head=(-.02,0,.45*ez((t-.6)/.2)),lid=-.45,naik=1.1,cemas=1.3,senyum=1.2*ez((t-.6)/.2)-.3,jaw=.14*ez((t-.6)/.2),**{})
            u=ez((t-.55)/.55);p=V((X0-.15,-.55,.16)).lerp(V((X0-.30,-.75,1.12)),u);cam(p,V((X0,1.15,.20)).lerp(V((X0,1.15,1.18)),u),31,(V((X0,1.1,.8))-p).length,5);S.camera.rotation_euler.rotate_axis('Z',.10*sn(pi*f*.5)*(1-u))
    elif shot=='B2':   # keran: cuma satu tetes
        dr=sph('dr',(0,0,0),.0075,mat('airt',(.72,.86,.92),.02,coat=1),(1,1,1.35));MV.append(dr);uj=V((-1.395+.172,.72,1.02-.052));K.o.rotation_euler=(0,0,-.35)
        def upd(t):
            pt=ez((t-.25)/.18)-.0+ez((t-.55)/.18)+ez((t-.85)/.18);G['keran']['putar'].rotation_euler=(0,0,pt*1.45);c=2.65;g=ez((t-1.7)/.8);u=max(0,t-c);dr.location=uj+V((0,0,-.004*g-4.9*u*u));dr.scale=(g,g,g*(1+.5*(u>0))) if u<.42 else (0,)*3
            l=ez((t-3.1)/.18);hL=V((.28,-.62,.98));jkw(t,0,look=(-.10*(1-l),-.10*(1-l)),head=(.10*(1-l)-.06,0,-.16*(1-l)+.30*l),neck=(.12,0,.10*l),lid=-.30-.45*l+max(0,kedip(.2,t-3.4) if t>3.4 else 0),naik=.9+.5*l,cemas=1.3,senyum=-.6*l,jaw=.05);kr(t,1.)
            p=V((-1.10,-.10,1.12)).lerp(V((-1.08,.02,1.10)),t/4.5);cam(p,V((-1.06,.95,1.00)),25,(uj-p).length*(1-l)+(V((KX,1.2,1.05))-p).length*l,2.8)
    elif shot=='B3':   # pelan-pelan...
        def upd(t):
            a=ez((t-.5)/.4);q=ez((t-1.6)/.8);j=.0016*sn(t*84)*q;jkw(t,j,spine=(.34+.05*q,0,0),head=(-.04-.03*q,.02*sn(t*1.4),0),lid=1.*a,naik=.6*(1-q)-.4*q,cemas=1.2-2.8*q,senyum=-1.2*q,jaw=.03+.10*q*abs(sn(t*2.2)),**{});kr(t,1.);p=V((KX+.02,-.05,1.16)).lerp(V((KX,.40,1.10)),ez(t/3.6));cam(p,(KX,1.2,1.035),36,(V((KX,1.12,1.05))-p).length,4)
    elif shot=='C1':   # brot... brot... brot...
        TB=[.0,.19,.40,.62,.80,.98,1.15,1.30,1.45,1.58,1.70,1.81,1.91,2.0]
        def upd(t):
            d=[t-q for q in TB if q<=t];p_=math.exp(-d[-1]*13) if d else 0;q=RP(t,0,2.1);n=len(d);b_=1. if n%2 else -1;h=.020*p_
            m=n%4;jkw(t,.008*p_*b_,**dict(spine=(.33-.07*p_,.05*p_*b_,0),neck=(.08,0,0),head=(-.06-.16*p_,.12*p_*b_,.06*b_*p_),lid=(1. if m in(1,3) else -.7) if t<1.3 else 1.,naik=1.3 if m in(0,2) and t<1.3 else -.5,cemas=1.2 if m in(0,2) and t<1.3 else -1.4,senyum=-.8,jaw=.08+.38*p_+.10*q));K.o.location.z=.030*p_*(1+q);kr(t*1.4,1.2)
            p=V((KX+.03,.18,1.02)).lerp(V((KX,.42,1.02)),q);cam(p,(KX,1.2,1.06+.0*q),29,(V((KX,1.12,1.05))-p).length,5);S.camera.rotation_euler.rotate_axis('Z',.05*b_*p_)
    else:   # E1 siram: tombol dipencet, bunyi, nggak turun
        KL=G['kloset'];K.o.location=(KX+.52,1.28,0);K.o.rotation_euler=(0,0,-pi/2-.25);TBL=KL['tombol']
        def upd(t):
            tg=[.45,1.75];pr=max(ez((t-a+.10)/.10)*(1-ez((t-a-.14)/.14)) for a in tg);TBL.location.z=.797-.007*pr;up();W=TBL.matrix_world.translation+V((.0,0,.030+.05*(1-pr)));lw=K.o.matrix_basis.inverted()@W;d=V((lw.x+.0,lw.y+.06,lw.z+.145));l=ez((t-.8)/.2)
            pencet(K,TBL.matrix_world.translation+V((0,0,.010+.05*(1-pr))),dict(spine=(.42+.10*l,0,.10),neck=(.12,0,.05),head=(.22+.10*l,.06*sn(t*3),.10),look=(-.05,-.18),lid=-.30*l,naik=.6+.7*l,cemas=1.2,senyum=-.4,jaw=.10+.12*l,**{'hand.R':(tuple(d),(-1,.3,.2),(.05,-.35,-1),(.1,1,-.3)),'curl.R':(.7,.05,.8,.9,.95),'hand.L':((.18,-.20,.86),(1,.5,-.3),(-.2,-1,-.2),(-1,0,0)),'curl.L':.3}));kr(t,1.);p=V((KX-.52,.10,1.28)).lerp(V((KX-.44,.25,1.24)),t/2.6);cam(p,(KX+.12,1.55,.98),29,(W-p).length,4)
elif shot=='E2':   # kamera di dalam kloset: airnya naik
    G=ruang(makan=0);KL=G['kloset'];K=kamu();KX=-.70;K.o.location=(KX,.92,0);K.o.rotation_euler=(0,0,pi);kr=keringat(K);kk=W_['E2k'];ml=ML_('K12',kk,2.0);A=KL['air'];AS=tuple(A.scale);0;C0=V((KX,1.50+.13,.262));vs=A.data.vertices
    A2=sph('gb',(0,0,-3),.01,airm());GB=[sph('gb',(0,0,-3),.006+.003*(i%3),airm()) for i in range(12)];light('AREA',(KX,1.75,1.0),(KX,1.1,1.3),16,.5,(1,.97,.9));light('POINT',(KX+.05,1.66,.44),(0,0,0),.9,.03,(.8,.95,1))
    def upd(t):
        n=RP(t,.8,kk+1.5);pn=ez((t-.9)/.3);A.location.z=.235+.150*n+.004*sn(t*9);r=1.0+.55*n;A.scale=(AS[0]*r,AS[1]*r,AS[2]);A.rotation_euler=(.03*sn(t*7),.03*sn(t*8+1),0);mj=ez((t-.1)/.4);md=ez((t-kk-.1)/.2)
        for i,o in enumerate(GB):u=(t*1.6+i*.29)%1;f=i*2.4;o.location=(KX+.085*r*cs(f),1.43+.09*r*sn(f),A.location.z+.004*sn(u*pi));o.scale=(sn(pi*u)*pn*1.2+.01,)*3
        tk=ml(t);diri(K,spine=(.80-.12*md,0,0),neck=(.30,0,0),head=(.34-.06*md,.10*sn(t*2.3)+.05*sn(t*31)*pn,.0),look=(0,-.06),lid=-.35-.45*pn,naik=.7+.8*pn,cemas=1.3,senyum=-.5,jaw=.08+.12*pn+.55*tk,**{'hand.L':((.30,-.62,1.02-.06*sn(t*14)*md),(1,.3,.2),(-.2,-.8,-.5),(0,-.5,-1)),'hand.R':((-.30,-.62,1.02+.06*sn(t*14)*md),(-1,.3,.2),(.2,-.8,-.5),(0,-.5,-1)),'curl.L':.05,'curl.R':.05});kr(t,1.);cam((KX,1.572,.325),(KX,1.272,.325+.335),16,.80,11);S.camera.rotation_euler.rotate_axis('Z',.05*sn(t*2.))
elif shot in('F1','H1'):
    G=halaman('dinding',retak=shot=='H1')
    if shot=='F1':   # keluar lewat jendela kecil, nyangkut, jatuh
        K=kamu();kr=keringat(K);x0,_,z0=G['jd'];hz=K.H['upperleg01.L'].z;box('smk',(x0+.1,.55,.10),(1.1,.5,.2),mat('krg',(.62,.50,.30),.95,noise=.2,scale=20,bump=.8,bscale=60),.06);tj=W_['F1w']+.55
        def upd(t):
            a=ez(t/.30);w=ez((t-.45)/.2)*(1-ez((t-tj+.05)/.05));f=max(0,t-tj);s=.035*sn(t*17)*w;q=.10*ez((t-.6)/.7);th=pi/2-.05+min(1.2,4.5*f*f*3.0)*.0;yy=1.52-.62*a-q-.55*min(1,f/.25);zz=z0-.03-4.9*f*f;gr=zz<.36;zz=max(.36,zz)
            K.o.rotation_euler=(th+.10*w*sn(t*9)+(-.12 if gr else 0),0,s*1.5);K.o.location=V((x0+s*.3,yy,zz))-(MX.Rotation(th,3,'X')@V((0,0,1.18)));gl=1 if gr else 0
            diri(K,spine=(-.18*w,0,.10*sn(t*17)*w),neck=(-.45,0,0),head=(-.55,.10*sn(t*13)*w,0),lid=-.6 if not gr else .2,naik=1.4,cemas=1.2,jaw=.35+.15*sn(t*21)*w,senyum=-.5,**{'hand.L':((.30,-.20+.10*sn(t*15)*w,1.52),(1,.6,.2),(.2,-.4,1),(0,-1,.2)),'hand.R':((-.30,-.20-.10*sn(t*15)*w,1.52),(-1,.6,.2),(-.2,-.4,1),(0,-1,.2)),'curl.L':.1,'curl.R':.1});kr(t,1.)
            c=ez((t-tj+.12)/.35);cam(V((-.52,-1.75,1.62)).lerp(V((-.62,-2.45,1.05)),c),V((x0,1,1.80)).lerp(V((x0,.7,1.02)),c),29-4*c,2.6,8)
    else:   # plakat 2008
        P_=bapak2(1);P_.o.location=(1.02,.40,0);P_.o.rotation_euler=(0,0,pi+.95);ml=ML_('P16',W_['H1'],2.6);light('AREA',(-.6,-1.8,2.4),(.4,1,1.5),40,1.2,(1,.93,.82))
        def upd(t):
            a=ez((t+.1)/.45);diri(P_,spine=(.0,0,.10),neck=(.0,0,.10),head=(-.02+.05*ez((t-2.2)/.5),0,.22),naik=.3,cemas=.6,lid=.14,jaw=.03+.35*ml(t),look=(.1,0),**{'hand.L':(tuple(V((.18,-.2,.95)).lerp(V((.10,-.52,1.42)),a)),(1,.2,-.6),(-.15,-1,.10),(-1,0,-.3)),'curl.L':(.7,.0,.85,.9,.95)})
            p=V((.52,-1.75,1.42)).lerp(V((.36,-1.05,1.48)),ez(t/3.0));cam(p,V((.54,1,1.44)).lerp(V((.34,1,1.47)),ez(t/3.0)),27,(V((.3,1,1.45))-p).length,5.6)
elif shot in('F2','G1','G2','H2'):
    G=halaman('warga');WG=[];pt=mat('bntm',(.85,.84,.80),.95,sheen=.3,bump=.3,bscale=20);DF=[('tw0',-1.0,-2.25,0),('tm0',-.50,-2.50,.0),('tw3',.50,-2.50,0),('pakrt',1.0,-2.25,0),('tw1',.80,-3.05,.0),('tm3',-.24,-3.0,0),('tm2',-.80,-3.05,0),('ibu',0,-2.35,0)]
    if shot!='F2':DF[7]=('ibu',.28,-3.0,0);DF[5]=('tm3',-.62,-3.5,0)
    BC=None
    for i,(n,x,y,_) in enumerate(DF):
        h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,pi+math.atan2(x,-y)*.8);b=None;e=emp((0,0,0));e.parent=h.o
        if i in(0,3):o=sph('bn',(0,0,0),.2,pt if i else mat('bntm2',(.70,.25,.30),.95,sheen=.3,bump=.3,bscale=20),(1.15,.42,.80),noise=.10,par=e);e.location=(0,-.30,1.10);b='peluk'
        elif i==1:AY_,KA_,SY_=ayam();AY_.parent=e;AY_.rotation_euler=(0,0,.5);AY_.scale=(1.25,)*3;e.location=(0,-.36,1.10);b='peluk'
        elif i==2:cyl('rc',(0,0,0),.125,.20,mat('rcm',(.88,.86,.80),.25,coat=.5),par=e);cyl('rct',(0,0,.115),.115,.04,mat('rct',(.75,.10,.14),.25,coat=.5),par=e);sph('rcp',(0,0,.14),.018,mat('hitam',(.02,.02,.022),.45),par=e);e.location=(0,-.30,1.06);b='peluk'
        elif i==5:box('tv',(0,0,0),(.62,.05,.40),mat('hitam',(.02,.02,.022),.45),.012,par=e);e.location=(0,-.02,h.top+.23);b='tv'
        elif i==6:   # lagi keramas
            z=h.top;[sph('bs',(.055*cs(q*1.9)*(1-.05*q),h.eyeC[0].y+.085+.06*sn(q*1.9),z-.012+.008*(q%4)),.036-.001*q,mat('busa',(.95,.95,.96),.6,bump=.6,bscale=200),noise=.2,seed=q,par=None) for q in range(12)];BS=[o for o in bpy.data.objects if o.name.startswith('bs')];b='gayung';gm=mat('gyg',(.85,.10,.22),.35,coat=.4);bub('gy',[(.045,0),(.062,.09),(.066,.09),(.050,-.004),(0,-.004)],gm,e,40);box('gyt',(0,.15,.080),(.028,.18,.014),gm,.005,par=e);bs=[V(o.location) for o in BS]
        elif i==7:
            pn=mat('pnc',(.70,.71,.73),.2,metal=1);z=h.top-.045;pc=emp();bub('pn',[(0,.125),(.10,.12),(.132,.10),(.136,0),(.142,0),(.140,.104),(.105,.127),(0,.132)],pn,pc,56);[box('ph',(s*.155,0,.03),(.05,.06,.012),pn,.005,par=pc) for s in(-1,1)];h.pc=(pc,V((0,h.eyeC[0].y+.085,z)));b='panci'
        WG.append((h,b,e,i))
    def warga(t,kg,lk=None,mundur=0,**kw):   # kg: seberapa panik
        for h,b,e,i in WG:
            s=i+1;gt=.012*kg*sn(t*9+s*2);k=dict(root=((gt,.10*mundur,.012*kg*abs(sn(t*8+s))),(0,0,0)),spine=(.06-.34*mundur+.01*hal(s,t),0,.04*hal(s+1,t)),neck=(.04,0,.10*hal(s+2,t)),head=(.05-.10*mundur+.03*hal(s+3,t),.05*hal(s+4,t),(.0 if lk is None else lk(h))+.05*hal(s+5,t)),look=(.05*hal(s+6,t),-.02),lid=max(-.35*kg-.35*mundur,kedip(s,t)),naik=.6+.5*kg+.5*mundur,cemas=1.*max(kg,.3),jaw=.10+.25*kg*abs(sn(t*6+s))+.25*mundur,senyum=-.4)
            if b in('peluk',):q=.13 if i!=5 else .28;z=1.06 if i!=5 else 1.08;k.update({'hand.L':((q,-.34,z),(1,.3,-.6),(-.6,-.8,.1),(-1,.3,0)),'hand.R':((-q,-.34,z),(-1,.3,-.6),(.6,-.8,.1),(1,.3,0)),'curl.L':.35,'curl.R':.35})
            elif b=='tv':k.update({'hand.L':((.29,-.05,h.top+.10),(1,.2,-.1),(-.1,0,1),(-1,0,0)),'hand.R':((-.29,-.05,h.top+.10),(-1,.2,-.1),(.1,0,1),(1,0,0)),'curl.L':.3,'curl.R':.3})
            elif b=='gayung':k.update({'hand.R':((-.20,-.34,1.20),(-1,.3,-.6),(.1,-1,.2),(1,0,0)),'curl.R':.7})
            elif b=='panci':k.update({'hand.L':((.17,.0,h.top-.02),(1,.2,-.1),(-.3,0,1),(-1,0,0)),'hand.R':((-.17,.0,h.top-.02),(-1,.2,-.1),(.3,0,1),(1,0,0)),'curl.L':.3,'curl.R':.3})
            k.update(kw);diri(h,**k);up()
            if b=='gayung':
                e.location=(-.19,-.60,1.17)
                for o,q in zip(BS,bs):o.location=kpl(h,q)
            if b=='panci':pc,q=h.pc;pc.location=kpl(h,q);pc.rotation_euler=(0,.10*sn(t*7)*kg,h.o.rotation_euler.z)
            if i==1:KA_.rotation_euler=(.25*sn(t*11)*max(.3,kg),0,.6*sn(t*3.1));[setattr(o,'rotation_euler',(0,(1 if j else -1)*-.9*abs(sn(t*24))*max(.0,kg-.2),0)) for j,o in enumerate(SY_)]
    if shot=='F2':   # kamera mendongak: satu RT
        def upd(t):
            q=ez((t-.35)/.55);warga(t,1-.75*ez((t-.9)/.5));p=V((.02,.55,.42)).lerp(V((0,.45,.95)),q);cam(p,V((-.0,-2.4,.12)).lerp(V((0,-2.6,1.16)),q),22+5*q,3.0,8);S.camera.rotation_euler.rotate_axis('Z',.10*(1-q))
    else:
        P_=bapak2(1);sy=sph('ky',(0,0,0),.02,mat('kang',(.05,.20,.03),.5,noise=.4,scale=30,coat=.4),(2.2,1.2,.35),noise=.5,seed=3);kp=cemilan(1);kp.scale=(1.5,)*3
        def kotor():sy.location=kpl(P_,(-.035,P_.eyeC[0].y-.012,P_.eyeC[0].z+.052));sy.rotation_euler=(.9,.2,P_.o.rotation_euler.z);kp.location=kpl(P_,(.02,P_.eyeC[0].y+.09,P_.top+.022));kp.rotation_euler=(.3,.2,2)
        if shot=='G1':   # jalan pelan ke arah kamu
            fz=P_.H['foot.L'].z
            def upd(t):
                f=t*1.25;a=f%1;L=int(f)%2;D=.42;Y=-2.0+D*f;sw=lambda on,s:((s*.09,-(D*(.5-(1-a)) if on else D*(.5-a)),fz+(.07*sn(pi*a) if on else 0)),(s*.12,-1,0));P_.o.location=(0,Y,0);P_.o.rotation_euler=(0,0,pi);warga(t,.12)
                diri(P_,root=((.02*sn(pi*f),0,-.03+.02*abs(cs(pi*f))),(0,0,0)),**{'foot.L':sw(L==1,1),'foot.R':sw(L==0,-1),'hand.L':((.24,-.02-.10*cs(pi*f),.86),(1,.5,0),(0,-.2,-1),(-1,0,0)),'hand.R':((-.24,-.02+.10*cs(pi*f),.86),(-1,.5,0),(0,-.2,-1),(1,0,0))},spine=(.03,0,0),neck=(.10,0,0),head=(.14,0,0),look=(0,-.06),lid=.22,naik=-.5,cemas=-1.1,senyum=-.4,jaw=.02);kotor();p=V((.05,.95,.50));cam(p,(0,Y,1.12+.10*t),27,(V((0,Y,1.3))-p).length,5)
        elif shot=='G2':   # tangan di pundak: "Om... dulu juga gitu."
            K=kamu();kr=keringat(K);K.o.location=(.29,-.62,0);K.o.rotation_euler=(0,0,-pi/2-.75);P_.o.location=(-.30,-.68,0);P_.o.rotation_euler=(0,0,pi/2+.60);ml=ML_('P15',W_['G2'],2.0);R_=(P_.o.location,)
            def upd(t):
                warga(t,.10,None);up();a=ez((t+.05)/.35);sh=K.o.matrix_world@K.pm['upperarm01.R'].translation if 'upperarm01.R' in K.pm else K.o.matrix_world@V((-.17,0,1.32));l=ez((t-W_['G2']-1.5)/.5)
                diri(K,spine=(.10-.03*G_1(t,.32,.06),0,0),neck=(.04,0,.10),head=(-.02,.10*l,.42),look=(.10,-.03),lid=-.40+max(0,kedip(.3,t)),naik=1.1,cemas=1.3,senyum=-.6+.9*l,jaw=.12,**{});kr(t,1.);W=sh+V((-.075,-.01,.075));lw=P_.o.matrix_basis.inverted()@W;lw=V((.22,-.20,.95)).lerp(lw+V((0,.10,.01)),a)
                diri(P_,spine=(.04,0,0),neck=(.05,0,-.08),head=(.05+.05*G_1(t,W_['G2']+1.9,.18),.0,-.22+.0*l),look=(-.05,-.02),lid=.22,naik=.1+.4*l,cemas=.2+.9*l,senyum=-.2+.5*l,jaw=.02+.34*ml(t),**{'hand.L':(tuple(lw),(1,.2,-.3),(.05,-1,-.10),(0,-.1,-1)),'curl.L':.25});kotor();p=V((.05,1.05,1.34)).lerp(V((.03,.72,1.36)),ez(t/3.4));cam(p,(-.02,-.66,1.27),35,(V((0,-.6,1.35))-p).length,4)
        else:   # H2: "brot" kecil; semua orang pelan-pelan nengok ke Papa
            P_.o.location=(0,-.95,0);P_.o.rotation_euler=(0,0,pi)
            def upd(t):
                r=ez((t-1.18)/.28);warga(t,.05,lambda h:-r*.0,mundur=r);g=G_1(t,.98,.05);e_=ez((t-1.55)/.12)
                diri(P_,root=((0,0,.012*g),(0,0,0)),spine=(.02-.03*g,.06*g,0),neck=(.04,0,0),head=(.03,.05*g,.0),look=(-.24*ez((t-1.6)/.08)*(1-ez((t-1.95)/.08))+.24*ez((t-1.95)/.08)*(1-ez((t-2.3)/.08)),0),lid=.16-.5*g*0,naik=.1+.9*g+.5*e_,cemas=-.3+.6*e_,senyum=-.3*(1-e_)+.1*e_,jaw=.02);kotor();p=V((0,.98,1.36)).lerp(V((0,.72,1.38)),ez(t/1.0));cam(p,(0,-.95,1.36),40,(V((0,-1.05,1.4))-p).length,5.6)
elif shot=='FK':   # foto keluarga untuk pigura
    N1['full']=1;S_=[];bg=mat('bgf',(.16,.28,.42),.95,noise=.3,scale=1.5);box('bg',(0,1.2,1.5),(5,.1,4),bg,0);box('ln',(0,0,-.03),(5,4,.06),mat('lnf',(.30,.10,.07),.9),0);light('AREA',(-1.2,-2.5,2.6),(0,0,1.2),140,1.6,(1,.94,.86));light('AREA',(1.8,-2.2,1.6),(0,0,1.2),60,1.6,(.9,.95,1));dunia((.6,.62,.7),.4)
    for b,xx,yy,r,kk in((lambda:bapak2(1),-.40,.10,.12,dict(cemas=-.6,naik=-.1,lid=.1)),(tante,.36,.05,-.12,dict(senyum=1.1,naik=.5)),(teman,-.02,.34,0,dict(senyum=1.3,naik=.6,jaw=.12)),(bocah,.0,-.36,0,dict(senyum=1.,lid=-.3,jaw=.25,naik=.8))):h=b();h.o.location=(xx,yy,0);h.o.rotation_euler=(0,0,r);diri(h,**kk)
    cam((0,-3.0,1.30),(0,0,1.15),30,None)
    def upd(t):pass
