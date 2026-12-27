exec(compile(open(RD+'alat.py').read(),'alat','exec'));exec(compile(open(RD+'lokasi.py').read(),'lokasi','exec'))
W_=json.load(open(RD+'waktu.json'));CEPAT.update(A1=[(70,104)],C1=[(0,42)],D1=[(52,90)],D4=[(0,44)],D5=[(6,30)],F1=[(0,40)],F2=[(56,66)],G1=[(0,56)],G6=[(6,34)],E1=[(44,56)],E2=[(54,64)],E3=[(48,66)])
def ML_(k,t0,d=1.8):
    if k in _VO:return mulut((k,t0))
    return lambda t:(.35+.55*abs(sn((t-t0)*13))*(.6+.4*sn((t-t0)*5))) if 0<t-t0<d else 0
RP=lambda t,a,b:min(1,max(0,(t-a)/(b-a)))
if shot.startswith('CAST'):
    H=[lambda:herlambang(0),lambda:herlambang(1),lambda:herlambang(1,1),rendi,codet,kepsek,bimo][int(shot[4:])]();dunia((.5,.52,.58),.5);N1['full']=1;box('bg',(0,1.5,1.5),(6,.1,4),mat('bg',(.10,.13,.17),.9),0);light('AREA',(-1.1,-1.6,2.3),(0,0,1.5),42,.7,(1,.93,.85));light('AREA',(1.4,-1.0,1.6),(0,0,1.5),16,.8,(.75,.87,1));light('AREA',(.6,1.0,2.4),(0,0,1.5),40,.5,(1,1,1))
    diri(H,head=(0,0,.12));shot=='CAST6' and namabimo(H);up();e=H.eyeC[0];cam((.0,-1.05,e.z-.03),(0,0,e.z-.05),50,None)
    def upd(t):pass
elif shot=='A0':   # pagi di sekolah: kamera turun dari langit
    F=sekolah();M=[murid(i) for i in range(3)];[taruhs(h,x,y,pi+r) for h,(x,y,r) in zip(M,((-1.2,3.4,.1),(-.6,4.2,-.05),(1.1,3.9,.15)))]
    def upd(t):
        berkibar(F,t);q=ez(t/3.4);cam(V((.3,-6.5,5.6)).lerp(V((0,-3.2,1.7)),q),V((0,10,6.5)).lerp(V((0,10,2.35)),q),30,12,8)
        for i,h in enumerate(M):
            f=t*1.7+i*.6;a=f%1;L=int(f)%2;D=.55;h.o.location.y=[3.4,4.2,3.9][i]+D*f*.62;fz=h.H['foot.L'].z;sw=lambda on,s:((s*.085,-(D*(.5-(1-a)) if on else D*(.5-a)),fz+(.08*sn(pi*a) if on else 0)),(s*.12,-1,0));diri(h,root=((0,0,-.03+.02*abs(cs(pi*f))),(0,0,0)),**{'foot.L':sw(L==1,1),'foot.R':sw(L==0,-1)},spine=(.04,0,0))
elif shot=='A1':   # menulis di papan; penghapus melayang: PLUK
    kelas();H=taruhs(herlambang(0),-.30,1.78,pi);MR=[taruhs(murid(i),x,y,pi) for i,(x,y) in enumerate(((-.80,-.60),(.62,-.55),(-.05,.25)))];DD=[duduk(h,-.36) for h in MR];[mejas(x,y+.44,0,1,i) for i,(x,y) in enumerate(((-.80,-.60),(.62,-.55),(-.05,.25)))];[kursi(h.o.location.x,h.o.location.y,pi) for h in MR]
    ph=box('ph',(0,0,0),(.15,.055,.045),mat('phk',(.45,.24,.10),.6),.006);pb=box('phb',(0,0,-.028),(.15,.055,.018),mat('phb',(.10,.10,.11),.95),.004,par=ph);kpr=cyl('kp',(0,0,0),.006,.06,mat('kpr',(.82,.84,.80),.9));db=debu(90,(0,0,0),3,1.2);TK=W_['A1']
    def upd(t):
        im=t-TK;hit=math.exp(-((im-.05)/.07)**2) if im>-.05 else 0;d=ez((im-.55)/.45);w=.5+.5*sn(t*8);dp=1-ez((im+.02)/.08)
        diri(H,**hdp(1,t,spine=(.03+.10*hit,0,0),neck=(.03,0,0),head=(-.10*dp+.42*hit+.10*ez(im/.3),0,.0),lid=.1,naik=.2,**{'hand.R':((-.20+.05*sn(t*8)*dp,-.36,1.52+.02*cs(t*16)*dp-.10*d),(-1,.2,-.6),(.1,-1,.35),(1,0,-.2)),'curl.R':(.5,.5,.6,.8,.9)}));up()
        hw=H.o.matrix_world@kpl(H,V((0,0,0))) if 0 else kpl(H,V((0,H.headP[:,1].max(),H.top-.055)));s=V((.75,-1.6,1.45))
        if im<0:u=max(0,1+im/.42);ph.location=s.lerp(hw+V((0,-.03,0)),u)+V((0,0,.30*4*u*(1-u)*.8));ph.rotation_euler=(9*u,5*u,3*u)
        else:ph.location=hw+V((.10*im*3,-.03-.9*im,.45*im-4.9*im*im*1.0));ph.location.z=max(.03,ph.location.z);ph.rotation_euler=(9+8*min(im,.55),5,3)
        if t<TK-.42:ph.location=(0,0,-3)
        db(im,hw+V((0,-.02,0)));k=H.o.matrix_world@H.pm['wrist.R'].translation;kpr.location=k+V((-.02,.14,.06));kpr.rotation_euler=(1.2,0,.3)
        for i,h in enumerate(MR):
            a=ez((im-.20-.08*i)/.2);diri(h,**DD[i],**{**hdp(i+3,t,spine=(.14-.20*a+.03*a*abs(sn(t*17+i)),.05*a*sn(t*9+i),0),neck=(.05,0,0),head=(.02-.12*a+.05*a*sn(t*17+i),.08*a*sn(t*7+i*2),.25*a*(1 if i%2 else -1))),'hand.L':((.17,-.38,.80),(1,.35,-.5),(-.3,-1,0),(0,0,-1)),'hand.R':((-.17,-.38,.80),(-1,.35,-.5),(.3,-1,0),(0,0,-1))})
        q=ez((im+.02)/.16);r=ez((im-.4)/1.6);p=V((.32,-2.35,1.62)).lerp(V((.02,-.10,1.62)),q).lerp(V((-.10,.12,1.60)),r);cam(p,V((-.05,2,1.52)).lerp(V((-.28,1.8,1.50)),q),27+7*q,(V((-.3,1.75,1.5))-p).length,4);S.camera.rotation_euler.rotate_axis('Z',.07*q*(1-r)*sn(im*30)*math.exp(-6*max(0,im)))
elif shot=='A2':   # muka Herlambang: kapur nempel di kumis, tetap sabar
    kelas();H=taruhs(herlambang(0),-.25,1.45,0);ml=ML_('H1',W_['A2'],1.6);kp=mat('kpd2',(.93,.93,.90),.95,bump=.6,bscale=300);e=H.eyeC[0];r=random.Random(5);vs=[];fs=[]
    mc=H.P[:13380][H.L[:13380]>.6].mean(0)
    for i in range(1500):   # serbuk kapur: kumis paling tebal
        m=i%5;x,z=((r.uniform(-.029,.029),mc[2]+.0140+r.gauss(0,.0035)) if m<3 else (r.gauss(.008,.022),e.z+.056+r.gauss(0,.013)) if m==3 else (r.gauss(-.028,.013),e.z-.034+r.gauss(0,.010)));q=H.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))
        if not q[0]:continue
        s=r.uniform(.0004,.0013)*(1.25 if m<3 else 1);c=q[0]+V((0,-r.uniform(.0018,.0040) if m<3 else -.0002,0));b=len(vs);vs+=[c+V((s,0,0)),c+V((0,0,s)),c+V((-s,0,0)),c+V((0,0,-s)),c+V((0,-s*.6,0))];fs+=[(b,b+1,b+4),(b+1,b+2,b+4),(b+2,b+3,b+4),(b+3,b,b+4)]
    H.headobj('kapur',vs,fs,kp,0)
    db=debu(26,(0,0,0),6,.5)
    def upd(t):
        b=ez((t-.35)/.1)*(1-ez((t-.50)/.12))+ez((t-.62)/.08)*(1-ez((t-.74)/.12));s=ez((t-W_['A2']+.25)/.3);n=.4*ez((t-W_['A2']-1.5)/.4)
        diri(H,**hdp(1,t,spine=(.02,0,0),head=(.03+.03*n,.05*s,-.10),look=(.02,.0),lid=max(b,.14),naik=.75-.2*n,cemas=1.2,senyum=.15*s-.45,jaw=.03+.40*ml(t),**{'hand.L':((.13,-.27,1.08),(1,.3,-.5),(-.7,-.6,.2),(-.3,.2,-1)),'hand.R':((-.12,-.29,1.06),(-1,.3,-.5),(.7,-.6,.2),(.3,.2,-1)),'curl.L':.5,'curl.R':.55}));up()
        db(t+.25,kpl(H,V((0,-.05,H.top))));p=V((-.10,.33,1.50)).lerp(V((-.18,.62,1.52)),ez(t/3));cam(p,(-.25,1.45,1.50),46,(V((-.25,1.34,1.55))-p).length,3.2)
elif shot=='A3':   # Rendi: kaki di meja, bosan. sekelas ketawa di belakang
    kelas(0);R=taruhs(rendi(),0,.10,0);dd=duduk(R,-.36);kursi(0,.10,0);mejas(0,-.42,0,0);MR=[taruhs(murid(i),x,y,r) for i,(x,y,r) in enumerate(((-.70,1.10,.12),(.66,1.15,-.12),(-.05,1.75,0)))];ml=ML_('R1',W_['A3'],1.2)
    R.o.location=(0,.05,0)
    for h in MR:h.dd=duduk(h,-.36);kursi(h.o.location.x,h.o.location.y,h.o.rotation_euler.z);a=h.o.rotation_euler.z;mejas(h.o.location.x+.46*sn(a),h.o.location.y-.46*cs(a),a,1,int(h.o.location.x*10))
    def upd(t):
        d=dict(dd);d['root']=((0,.06,dd['root'][0][2]),(-.10,0,0));l=ez((t-W_['A3']+.2)/.3)
        diri(R,**d,**hdp(5,t,spine=(-.05,.06,.05),neck=(.06,0,0),head=(-.06-.05*l,.18-.10*l,.06),look=(.02,-.05),lid=.34,naik=.15+.5*l,cemas=-.3,senyum=-.4+1.0*ez((t-W_['A3']-1.2)/.3),jaw=.03+.45*ml(t),**{'hand.R':((-.13,-.40,.80),(-1,.3,-.5),(.3,-1,0),(0,0,-1)),'hand.L':((.13,-.40,.80),(1,.3,-.5),(-.6,-1,0),(0,0,-1)),'curl.L':.3}))
        for i,h in enumerate(MR):a=abs(sn(t*15+i*1.3));diri(h,**h.dd,**{**hdp(i+7,t,spine=(.10-.05*a,.06*sn(t*6+i),0),neck=(0,0,0),head=(-.14+.07*a,.10*sn(t*5+i*2),.15*sn(t*2+i)),lid=.55,naik=.8,cemas=.3,senyum=1.7,jaw=.42+.20*a),'hand.L':((.17,-.38,.80),(1,.35,-.5),(-.3,-1,0),(0,0,-1)),'hand.R':((-.17,-.38,.80),(-1,.35,-.5),(.3,-1,0),(0,0,-1))})
        p=V((.30,-1.55,1.18)).lerp(V((.16,-1.30,1.20)),ez(t/2.6));cam(p,(0,.05,1.13),41,(V((0,-.02,1.2))-p).length,3.6)
elif shot=='B1':   # gaji: amplop kosong; kepsek buka HP baru
    kantor();P=taruhs(kepsek(),.32,1.22,0);dd=duduk(P,-.36,.47);H=taruhs(herlambang(0),-.62,.32,pi/2+.75);ml=ML_('K1',W_['B1'],2.2);w=mat('krts',(.86,.85,.80),.8);am=emp((0,0,0));box('am',(0,0,0),(.20,.003,.11),mat('ampl',(.70,.56,.34),.8),.001,par=am);teks('GAJI',(0,-.003,0),.045,mat('hitam',(.02,.02,.022),.45),par=am);kd=emp((.30,.68,.79));box('kd',(0,0,.02),(.13,.20,.04),w,.004,par=kd);hp=box('hp',(0,0,.045),(.078,.162,.009),mat('hpn',(.03,.03,.035),.12,coat=1,metal=.4),.006,par=kd);box('hps',(0,0,.0502),(.070,.150,.0012),NS('hpl',(.35,.65,1),1.6),0,par=kd);tt=box('tt',(0,0,0),(.136,.206,.045),mat('ttp',(.80,.05,.06),.4),.004);ntg=lambda:0
    def upd(t):
        o=ez((t-.25)/.55);tt.location=V((.30,.68,.835)).lerp(V((.62,.62,.90)),o);tt.rotation_euler=(0,.5*o,.4*o);u=ez((t-1.0)/.5);kd.location=(.30,.68,.79);hp.location=(0,0,.045)
        q=ez((t-W_['B1']-1.0)/.4)
        diri(P,**dd,**{**hdp(4,t,spine=(.10,0,.0),neck=(.10,0,.0),head=(.16-.18*q,.04*sn(t*1.3),-.34*q),look=(-.05*q,-.16*(1-q)),lid=.16+.10*q,naik=.55*(1-q)+.2,cemas=.2,senyum=.75,jaw=.03+.42*ml(t)),'hand.L':(tuple(V((.0,-.52,.90)).lerp(V((.33,-.50,.95)),o)),(1,.3,-.4),(-.2,-1,0),(0,0,-1)),'hand.R':((-.11,-.50,.86),(-1,.3,-.4),(.3,-1,-.1),(0,.2,-1)),'curl.L':.45,'curl.R':.4})
        s=ez((t-W_['B1']-1.7)/.5);diri(H,**hdp(1,t,spine=(.08+.10*s,0,0),neck=(.06+.08*s,0,0),head=(.02+.20*s,.0,.20-.1*s),look=(.02,-.05),lid=.08+.12*s,naik=.9,cemas=1.5,senyum=-.8-.5*s,jaw=.05,**{'hand.L':((.10,-.30,1.10),(1,.3,-.5),(-.8,-.6,.1),(-.3,.2,-1)),'hand.R':((-.10,-.30,1.10),(-1,.3,-.5),(.8,-.6,.1),(.3,.2,-1)),'curl.L':.5,'curl.R':.5}));up();M=H.o.matrix_world;am.location=M@V((0,-.37,1.13));am.rotation_euler=(-.25,0,H.o.rotation_euler.z);am.location+=V((0,0,.0))
        p=V((-.16,-1.45,1.42)).lerp(V((.10,-.62,1.36)),ez((t-.2)/2.2));cam(p,V((-.06,.9,1.18)).lerp(V((.14,1.1,1.14)),ez((t-.2)/2.2)),30,(V((.2,1.1,1.2))-p).length,5)
elif shot in('C1','C2','C3'):
    cucian();light('AREA',(.7,-2.0,1.0),(-.1,.1,.8),46,1.1,(1,.94,.86));H=taruhs(herlambang(0),-.04,.20,0);R=taruhs(rendi(),-.50,-.40,pi-.60);U=uang(.25,.110);hz=H.H['upperleg01.L'].z;fz=H.H['foot.L'].z;rz=R.H['foot.L'].z;TI=.95;UP=V((-.20,-.16,.014))
    ml=ML_('R2',W_['C2'],1.9)
    lp=box('lp',(0,0,0),(.16,.12,.03),mat('spns',(.85,.60,.08),.95,bump=1,bscale=90),.014)
    def jongkok(t,a,**k):   # a: 0 berdiri .. 1 jongkok
        b=hdp(1,t,root=((0,.10*a,(.30-hz)*a),(0,0,0)),spine=(.05+.61*a,0,-.06*a),neck=(.03-.13*a,0,-.10*a),head=(-.42*a,0,-.26*a));b['foot.L']=((.13,-.12*a,fz),(.15,-1,.1));b['foot.R']=((-.13,.02*a,fz),(-.15,-1,.1));b.update(k);diri(H,**b)
    if shot=='C1':   # uang dilempar, mau diambil, DIINJEK
        db=debu(26,(0,0,0),4,.22)
        def upd(t):
            a=ez((t-.45)/.45);f=min(1,max(0,t-.12)/.5);U.location=V((-.42,-.36,1.15)).lerp(UP,f)+V((.12*sn(f*9)*(1-f),0,0));U.rotation_euler=(1.3*(1-f)*sn(f*11),1.2*(1-f)*cs(f*9),.5+2*(1-f))
            jongkok(t,a,lid=0,naik=.7,cemas=1.1,senyum=-.5,jaw=.06,look=(-.10,-.05),**{'hand.R':(tuple(V((-.26,-.20,.95)).lerp(V((-.19,-.38,.09)),a)),(-1,.2,.3),(-.1,-1,-.35),(0,0,-1)),'hand.L':(tuple(V((.26,-.05,.90)).lerp(V((.24,-.30,.42)),a)),(1,.3,0),(-.3,-1,-.2),(0,0,-1)),'curl.R':.3,'curl.L':.4});up();lp.location=H.o.matrix_world@H.pm['wrist.L'].translation+V((.02,-.08,-.05))
            s=ez((t-TI+.32)/.20);d=ez((t-TI+.03)/.07);ft=(R.o.matrix_world.inverted()@(UP+V((-.04,.0,0))));x0=V((-.12,-.05,rz));x1=V((ft.x,ft.y+.14,rz+.015));z=x0.lerp(x1,s)+V((0,0,.16*s*(1-d)))
            th=1-ez((t-.0)/.2);diri(R,**hdp(5,t,spine=(.04,0,-.05*s),neck=(.12,0,0),head=(.24,0,0),lid=.2,senyum=.9,**{'foot.R':(tuple(z),(-.15,-1,.1),(-.30*s*(1-d),0,0)),'foot.L':((.12,.06,rz),(.2,-1,0)),'hand.R':lh(((-.18,-.30-.12*(1-th),1.10-.05*(1-th)),(-1,.3,-.6),(.0,-1,-.2),(0,0,-1)),SMP('.R'),ez((t-.4)/.4)),'hand.L':SMP('.L')}))
            db(t-TI,UP);j=math.exp(-9*max(0,t-TI))*(t>TI);q=ez((t-.6)/.5);p=V((.55,-2.1,1.0)).lerp(V((.34,-1.22,.24)),q)+V((0,0,.02*j*sn(t*90)));cam(p,V((-.2,.2,.95)).lerp(V((-.16,.1,.36)),q),29+4*q,(V((-.2,-.05,.2))-p).length,5)
    elif shot=='C2':   # Rendi dari sudut pandang orang yang jongkok
        taruhs(R,-.50,-.40,pi+.10);UP=V((-.42,-.12,.014));light('AREA',(.4,1.2,.5),(-.5,-.4,1.5),50,1.,(1,.93,.84))
        def upd(t):
            U.location=UP;U.rotation_euler=(0,0,.5);H.o.location=(0,30,0);ft=(R.o.matrix_world.inverted()@UP);e_=ez((t-W_['C2']-1.0)/.3);diri(R,**hdp(5,t,spine=(.16,0,.05),neck=(.12,0,0),head=(.22,.10*e_,.04),look=(0,-.10),lid=.30,naik=.3+.5*e_,cemas=-.5,senyum=1.2,jaw=.03+.45*ml(t),**{'foot.R':((ft.x,ft.y+.14,rz+.015+.010*max(0,sn(t*7))),(-.15,-1,.1),(0,0,.10*sn(t*3.5))),'foot.L':((.12,.06,rz),(.2,-1,0)),'hand.L':((.19,-.02,1.0),(1,.7,-.1),(-.7,.3,-.5),(-1,.3,0)),'hand.R':((-.19,-.02,1.0),(-1,.7,-.1),(.7,.3,-.5),(1,.3,0)),'curl.L':.4,'curl.R':.4}));p=V((-.30,.62,.42)).lerp(V((-.36,.46,.62)),ez(t/3));cam(p,V((-.47,-.35,.95)).lerp(V((-.48,-.38,1.28)),ez((t-.2)/1.2)),27,None);S.camera.data.dof.use_dof=False
    else:   # Herlambang mendongak dari bawah; Rendi cuma kelihatan kakinya
        def upd(t):
            U.location=UP;U.rotation_euler=(0,0,.5);tk=ez((t-.7)/.5);g=.006*sn(t*40)*tk
            jongkok(t,1,lid=.0+.10*tk,naik=1.0-.9*tk,cemas=1.7-1.9*tk,senyum=-1.2,jaw=.05*(1-tk)+.01,look=(-.09,.17-.05*tk),head=(-.44+.10*tk,.03,-.26),**{'hand.R':((-.20,-.42,.075),(-1,.2,.3),(-.1,-1,-.35),(0,0,-1)),'hand.L':((.24+g,-.30,.42),(1,.3,0),(-.3,-1,-.2),(0,0,-1)),'curl.R':.30+.45*tk,'curl.L':.4+.4*tk});up();lp.location=H.o.matrix_world@H.pm['wrist.L'].translation+V((.02,-.08,-.05))
            ft=(R.o.matrix_world.inverted()@UP);diri(R,**hdp(5,t,spine=(-.06,0,-.05),neck=(-.05,0,0),head=(0,0,0),lid=.2,senyum=1.2,jaw=.4*ml(t),**{'hand.R':((-.10,.16,1.0),(-1,.6,-.2),(.5,0,-1),(0,1,0)),'hand.L':((.10,.16,1.0),(1,.6,-.2),(-.5,0,-1),(0,1,0))},**{'foot.R':((ft.x,ft.y+.14,rz+.015+.012*max(0,sn(t*7))),(-.15,-1,.1),(0,0,.10*sn(t*3.5))),'foot.L':((.12,.06,rz),(.2,-1,0))}))
            p=V((.30,-1.15,.34)).lerp(V((.10,-.80,.52)),ez(t/2.4));cam(p,V((-.12,.12,.62)).lerp(V((-.07,.12,.84)),ez(t/2.2)),36,(V((-.06,.0,.85))-p).length,4)

def apibesar():   # lidah api biru meliuk di kiri-kanan, tepinya memudar
    r=random.Random(7);F=[]
    for e,(c,s,al) in enumerate((((.0,.10,1.),1.6,.55),((.12,.50,1.),3.6,.75))):
        m=mat(f'lidah{e}',c,1,emit=s);N=m.node_tree.nodes;K=m.node_tree.links;w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.45;q=N.new('ShaderNodeMapRange');q.inputs[1].default_value=.15;q.inputs[2].default_value=.80;q.inputs[3].default_value=al;q.inputs[4].default_value=0;K.new(w.outputs['Facing'],q.inputs[0]);K.new(q.outputs[0],bsdf(m).inputs['Alpha'])
        for sd in(-1,1):
            for i in range(9):
                NZ,NA=26,16;x=sd*(.27+.065*i*.9+r.uniform(-.02,.02));y=1.25+r.uniform(-.12,.12);h=(.95-.07*abs(i-2))*r.uniform(.65,1.05)*(1 if e==0 else .55);b=r.uniform(.055,.085)*(1 if e==0 else .55);vs=[V((0,0,0))]*((NZ+1)*NA);fs=[(j*NA+k,j*NA+(k+1)%NA,(j+1)*NA+(k+1)%NA,(j+1)*NA+k) for j in range(NZ) for k in range(NA)];F.append((ob('lidah',vs,fs,m),x,y,h,b,r.random()*9,NZ,NA))
    def f(t,k):
        for o,x,y,h,b,s,NZ,NA in F:
            hh=h*k*(1+.28*sn(t*11+s*5)*.6+.2*sn(t*19+s*3));co=[]
            for j in range(NZ+1):
                q=j/NZ;rr=b*(sn(pi*q**.55)**.9*(1-.35*q))*max(.02,k)+.0004;dx=.10*q**1.3*nz.noise(V((q*2.2-t*3.6,s,1)))*2;dy=.05*q*nz.noise(V((q*2.2-t*3.6,s,7)))*2
                for a_ in range(NA):f_=2*pi*a_/NA;co+=[x+dx+rr*cs(f_),y+dy+rr*sn(f_),.70+hh*q]
            o.data.vertices.foreach_set('co',co);o.data.update();o.hide_render=k<.02
    return f
W0=lambda d=.9:W_.get(shot,d)
def bumbu():e=emp((0,0,-5));box('bb',(0,0,0),(.055,.006,.075),mat('bbm',(.85,.12,.05),.35,coat=.4),.002,par=e);teks('BUMBU',(0,-.0045,.008),.015,mat('gnt',(.98,.86,.25),.5),par=e);return e
def cairan(k):   # warna larutan: kuning keruh -> biru menyala
    m=[o for o in bpy.data.materials if o.name.startswith('cr')][0];B=bsdf(m);c=V((.45,.34,.10)).lerp(V((.01,.18,1.)),k);B.inputs['Base Color'].default_value=(*c,1)
    for n in('Emission Color','Emission'):
        if n in B.inputs:B.inputs[n].default_value=(*c,1)
    B.inputs['Emission Strength'].default_value=.12+1.4*k
if shot=='D1':   # masak permen sambil makan mi; bumbu kecemplung: BLUP
    lab(.22);H=taruhs(herlambang(0),0,.80,0);labu((0,-.02,.885),.095,(.45,.34,.10),.6,.2);light('AREA',(.6,-1.2,1.9),(0,.6,1.3),26,.8,(1,.88,.74));[tabungr((.42+.05*i,.05,.885),(.35,.10,.03),.15) for i in range(4)];cp=emp((-.30,-.06,.885));bub('cp',[(0,0),(.042,0),(.056,.105),(.058,.105),(.0,.09)],mat('cpm',(.92,.90,.84),.5),cp,40);bub('cp2',[(.0475,.03),(.0545,.082)],mat('cpr',(.80,.10,.05),.45),cp,40);mm=mat('mie',(.85,.62,.18),.6,bump=1,bscale=60);sph('mi',(0,0,.098),.048,mm,(1,1,.35),par=cp,noise=.35);bb=bumbu();TB=W0(2.2);bl=[sph('bl',(0,0,-5),.012,kaca('gls_',(.75,.9,1),.16)) for _ in range(26)];r=random.Random(3);BL=[(r.gauss(0,.022),r.gauss(0,.022),r.random(),r.uniform(.4,1.2)) for _ in bl];gl=light('POINT',(0,-.12,1.02),(0,0,0),0,.05,(.10,.42,1));light('AREA',(-1.0,-1.3,2.2),(0,.7,1.3),24,.7,(1,.80,.58));light('AREA',(.0,.75,2.5),(0,.6,1.2),10,.4,(1,.84,.62));api((.0,.0,.60),.01)
    fk=emp((0,0,-5));cyl('gp',(0,0,0),.003,.17,mat('krom',(.80,.81,.83),.12,metal=1),par=fk,bev=0);sph('gpm',(0,0,-.09),.020,mm,(1,.8,1.3),par=fk,noise=.5)
    def upd(t):
        k=ez((t-TB-.12)/.55);cairan(k);gl.data.energy=5.5*k*(.85+.15*sn(t*17));j=math.exp(-6*max(0,t-TB-.1))*(t>TB+.1);S0=ez((t-TB-.15)/.18)
        m=ez(t/.5)*(1-ez((t-1.1)/.4));diri(H,**hdp(1,t,spine=(.13-.13*S0,0,0),neck=(.08-.05*S0,0,0),head=(.12-.14*S0+.03*sn(t*9)*(1-S0),0,-.08*(1-S0)),look=(-.05*(1-S0),-.14),lid=.16*(1-S0)-.35*S0,naik=.2+1.1*S0,cemas=.6*S0,senyum=-.2,jaw=.05+.12*abs(sn(t*9))*(1-S0)*(t>1.0)+.32*S0,**{'hand.R':((-.12,-.33-.02*m,1.06+.24*m),(-1,.3,-.6),(.5,-.3,.8),(.4,.6,.1)),'hand.L':((.17+.07*S0,-.42+.12*S0,1.12+.16*S0),(1,.3,-.5),(-.4,-1,.1+.9*S0),(0,-.5*S0,-1)),'curl.R':(.4,.5,.6,.75,.85),'curl.L':.5-.4*S0}));up()
        w=H.o.matrix_world@H.pm['finger2-2.R'].translation;fk.location=w+V((.03,-.02,-.02));fk.rotation_euler=(.2,-.7+.5*m,0);w=H.o.matrix_world@H.pm['finger2-3.L'].translation;f=max(0,(t-TB+.30)/.42);bb.location=(w+V((0,-.03,-.03))).lerp(V((0,-.02,1.10)),min(1,f*1.2)) if 0<f<=1 else w+V((0,-.03,-.03)) if f<=0 else (0,0,-5);bb.rotation_euler=(2.2*min(f,1),1.2*min(f,1),0)
        if .5<f<=1:bb.location.z=1.12-.16*(2*f-1)
        for o,(x,y,p,s) in zip(bl,BL):q=(t*s*1.1+p)%1;o.location=(x*(1-.5*q),-.02+y*(1-.5*q),.90+.14*q+(.12*q*k)) if q<.97 else (0,0,-5);g=s*(.3+.6*q)*(.5+1.3*k);o.scale=(g,g,g)
        q=ez((t-TB+.45)/.5);p=V((.18,-1.55,1.42)).lerp(V((.12,-.92,1.13)),q);cam(p+V((0,0,.012*j*sn(t*80))),V((0,.55,1.20)).lerp(V((0,.25,1.13)),q),38-7*q,None);S.camera.data.dof.use_dof=False
elif shot=='D2':   # dicicipi -> keceplosan -> nutup mulut
    lab(.20);H=taruhs(herlambang(0),0,.80,0);kristal((.0,-.05,.885),22,.017,3,.085);labu((.42,-.02,.885),.085,(.02,.20,.9),.6,.9);ml=ML_('H2',W0(1.6),1.8);light('AREA',(-1.0,-1.1,2.1),(0,.7,1.45),44,.7,(1,.84,.66));light('AREA',(.35,-.35,1.0),(0,.7,1.5),9,.4,(.15,.42,1));pm=permen();B=hdp(1,0);HK=kemulut(H,dict(spine=(.06,0,0),neck=(.05,0,0),head=(.06,0,0)));TM=tutupmulut(H,'.L');RT=W0(1.6);RE=W_.get('D2e',RT+1.75)
    def upd(t):
        m=ez((t-.05)/.5);d=ez((t-.95)/.35);c=ez((t-RE)/.16);kr=(.10+.10*sn(t*24))*(.62<t<1.35);s=ez((t-RT+.2)/.4)
        b=hdp(1,t,spine=(.06+.03*s-.09*c,0,0),neck=(.05,0,0),head=(.06+.10*s*(1-c)-.10*c,.04*s*(1-c),0),look=((-.02+.13*sn((t-RE-.25)*9)*c) if c else 0,-.05*(1-s)),lid=.05+.22*s*(1-c)-.40*c,naik=.4-.9*s*(1-c)+1.0*c,cemas=.4-1.2*s*(1-c)+1.1*c,senyum=-.6*s,jaw=.03+.20*(.3<t<.62)+kr+.42*ml(t)*(1-c));b['hand.R']=lh(HK,((-.20,-.30,1.02),(-1,.3,-.5),(.2,-1,-.1),(0,0,-1)),d) if d else lh(((-.18,-.36,1.02),(-1,.3,-.5),(.2,-1,-.1),(0,0,-1)),HK,m);b['curl.R']=(.35,.45,.6,.75,.85);b['hand.L']=lh(((.20,-.34,.96),(1,.3,-.4),(-.3,-1,0),(0,0,-1)),TM,c);b['curl.L']=.25-.10*c;diri(H,**b)
        if t<.62:jepit(H,pm)
        else:pm.location=(0,0,-5)
        q=ez((t-RE)/.2);p=V((.14,-.55,1.50)).lerp(V((.05,-.22,1.52)),ez(t/3));cam(p,(0,.80,1.475),45+6*q,None);S.camera.data.dof.use_dof=False
elif shot=='D3':   # permen biru: pajangan
    lab(.20);H=taruhs(herlambang(0),0,.95,0);pr=mat('piring',(.90,.89,.85),.15,coat=.7);bub('pr',[(0,.004),(.07,.004),(.115,.018),(.119,.016),(.07,-.001),(0,-.001)],pr,emp((0,-.10,.887)),64);kristal((0,-.10,.892),46,.017,3,.075);light('AREA',(-.8,-.9,1.9),(0,.5,1.1),34,.6,(1,.84,.66));light('AREA',(.5,.4,1.6),(0,-.1,.9),9,.3,(.6,.8,1));light('POINT',(0,-.18,1.06),(0,0,0),1.3,.04,(.10,.42,1))
    def upd(t):
        diri(H,**hdp(1,t,spine=(.34,0,0),neck=(.10,0,0),head=(.04,.04*sn(t),0),look=(0,-.10),lid=-.25,naik=.7,cemas=.3,senyum=.3*ez(t/2.5),jaw=.06,**{'hand.L':((.24,-.62,.925),(1,.3,-.2),(-.4,-1,0),(0,0,-1)),'hand.R':((-.24,-.62,.925),(-1,.3,-.2),(.4,-1,0),(0,0,-1)),'curl.L':.2,'curl.R':.2}));a=-.35+.5*t/3.2;p=V((.62*sn(a),-.10-.62*cs(a),1.12-.03*t/3));cam(p,(0,.15,1.08),35,(V((0,-.10,.92))-p).length,3.5)
elif shot in('D4','D5'):   # ngaca: cukur, lalu botak + topi
    bt=shot=='D5';N1['full']=1;tl=tile('kwc',(.20,.32,.33),(.17,.28,.30),(.30,.33,.33),.2,.12);box('db',(0,1.5,1.4),(4,.1,3),mat('dbk',(.10,.15,.16),.8),0);[box('kr',(-1.4+.2*i,1.44,.1+.2*j),(.194,.02,.194),mat(f'kr{(i+j)%2}',[(.20,.32,.33),(.17,.28,.30)][(i+j)%2],.12,coat=.6),.004) for i in range(15) for j in range(14)];dunia((.14,.20,.26),.35);light('AREA',(0,-.55,2.35),(0,.6,1.5),14,.5,(1,.90,.74));light('AREA',(.15,-.7,1.35),(0,.6,1.55),13,.6,(1,.90,.78));light('AREA',(-1.1,.9,2.0),(0,.6,1.5),16,.5,(.30,.52,1));light('AREA',(1.1,.2,1.6),(0,.6,1.5),7,.5,(.30,.52,1))
    H=taruhs(herlambang(1 if bt else 0),0,.60,0);md=H.P[:,2].max()
    if bt:
        tp=emp((0,0,0));n0=set(H.o.children);topi(H);TP=[o for o in H.o.children if o not in n0]
        def upd(t):
            f=ez((t-.35)/.55)
            for o in TP:o.location=(0,-.10*(1-f),.30*(1-f))
            u=ez((t-1.0)/.4);hz=H.eyeC[0].z+.065+.30*(1-f);g=1-ez((t-1.0)/.35);b=hdp(1,t,spine=(.05,0,0),neck=(.05,0,0),head=(.26-.24*u,0,0),look=(0,.10*u),lid=.40-.12*u,naik=-1.3,cemas=-1.6,senyum=-.3+.5*ez((t-1.5)/.5),jaw=.02,**{'hand.R':lh(SMP('.R'),((-.16,-.15,hz-.10),(-1,.0,-.5),(.35,-.1,.9),(1,.1,0)),g),'hand.L':lh(SMP('.L'),((.16,-.15,hz-.10),(1,.0,-.5),(-.35,-.1,.9),(-1,.1,0)),g),'curl.R':.35,'curl.L':.35});diri(H,**b);p=V((0,-.62,1.50)).lerp(V((0,-.34,1.50)),ez(t/2.4));cam(p,(0,.6,1.545),40,None);S.camera.data.dof.use_dof=False
    else:
        cl=emp((0,0,-5));box('cl',(0,0,-.05),(.035,.03,.13),mat('hitam',(.02,.02,.022),.45),.008,par=cl);box('clm',(0,0,.022),(.038,.022,.016),mat('krom',(.80,.81,.83),.12,metal=1),.002,par=cl);r=random.Random(4);HR=[(cyl('hr',(0,0,-5),.0007,r.uniform(.012,.024),mat('hrm',(.05,.045,.042),.6),bev=0,N=5),r.uniform(-.05,.05),r.random(),r.uniform(-3,3)) for _ in range(150)]
        def upd(t):
            m=ez(t/.6);z=H.eyeC[0].z;v=.0012*sn(t*170);b=hdp(1,t,spine=(.05,0,0),neck=(.04,0,0),head=(.10,.0,.10),look=(0,.02),lid=.18,naik=-.6,cemas=-.9,senyum=-.6,jaw=.02,**{'hand.R':lh(SMP('.R'),((-.105+v,-.135-.0*m,z+.055+.02*ez((t-.7)/.6)),(-1,.0,-.4),(.55,.35,.75),(.7,.6,-.3)),m),'hand.L':SMP('.L'),'curl.R':(.5,.6,.7,.8,.85)});diri(H,**b);up();w=H.o.matrix_world@H.pm['finger2-2.R'].translation;cl.location=w+V((.012,-.018,.02));cl.rotation_euler=(-.35,.45,.2)
            for o,x,p,s in HR:
                q=t-.75-p*.9
                if q<0 or q>.8:o.location=(0,0,-5);continue
                o.location=w+V((x+.03,-.03-.05*q,.02-.2*q-4.*q*q));o.rotation_euler=(s*q*4,s+q*5,s)
            cam(V((0,-.52,1.50)).lerp(V((-.05,-.36,1.54)),ez(t/1.8)),(0,.6,1.56),38,None);S.camera.data.dof.use_dof=False
elif shot=='E0':   # gang malam: transaksi permen
    gang();light('AREA',(-.1,-.6,2.2),(0,1.6,1.4),34,.8,(.55,.70,1));light('AREA',(.1,3.2,2.8),(0,1.5,1.4),60,.6,(1,.72,.40));H=taruhs(herlambang(1,1),.27,1.6,-pi/2-.25);T_=taruhs(tm0(),-.36,1.55,pi/2+.25);kt=emp((0,0,0));bsk=mat('plk',(.75,.88,1),.08,coat=1);bsdf(bsk).inputs['Alpha'].default_value=.22;box('plk',(0,0,0),(.09,.025,.12),bsk,.01,par=kt);kristal((0,0,-.045),12,.014,3,.03,par=kt);light('POINT',(-.03,1.35,1.18),(0,0,0),1.6,.03,(.10,.42,1))
    def upd(t):
        g=ez((t-.3)/.6);n=ez((t-1.5)/.5);diri(H,**hdp(1,t,spine=(.03,0,0),neck=(.05,0,0),head=(.16-.05*n,0,0),lid=.3,naik=-1.,cemas=-1.4,**{'hand.R':((-.10,-.22-.12*g,1.10+.02*g),(-1,.3,-.5),(.1,-1,.1),(1,0,.2)),'hand.L':SMP('.L'),'curl.R':(.5,.6,.7,.8,.85)}));diri(T_,**hdp(3,t,spine=(.10,0,0),neck=(.05,0,0),head=(.05,.10*sn(t*2.2),.5*sn(t*2.6)*(1-n)),look=(.1*sn(t*3),0),lid=-.25,naik=1.,cemas=1.3,senyum=-.5,jaw=.1,**{'hand.R':((-.05,-.18-.10*g,1.06),(-1,.3,-.5),(.3,-1,.1),(0,0,1)),'hand.L':((.08,-.18-.08*g,1.06),(1,.3,-.5),(-.3,-1,.1),(0,0,1)),'curl.R':.35,'curl.L':.35}));up();w=H.o.matrix_world@H.pm['finger2-2.R'].translation;kt.location=w+V((-.03,-.01,-.06));p=V((-.05,-1.25,1.10)).lerp(V((-.03,-.75,1.22)),ez(t/3));cam(p,(-.03,1.6,1.30),34,None);S.camera.data.dof.use_dof=False
elif shot=='E1':   # tukang bakso keceplosan, pembeli berhenti ngunyah
    warung();SPT[0]=1;T_=taruhs(tm3(),-.20,.92,0);P_=taruhs(murid(1),.44,.04,-1.75);[setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(('kc','mi'))];ml=ML_('T1',W0(.7),1.4);mb=mangkokb();TM=tutupmulut(T_);R1=W0(.7);RE=W_.get('E1e',R1+1.35);cc=permen(.010)
    def upd(t):
        c=ez((t-RE)/.15);s=ez((t-R1+.1)/.15);k=ez((t-RE+.35)/.25);diri(T_,**hdp(2,t,spine=(.10-.05*c,0,0),neck=(.06,0,.05),head=(.04-.08*c,0,.18),look=(.05,0),lid=-.10*s-.35*c,naik=.3+.9*c,cemas=1.4*c+.3*s,senyum=.9*(1-s)-.4*c,jaw=.03+.50*ml(t)*(1-c),**{'hand.R':lh(((-.18,-.40,1.02),(-1,.3,-.5),(.3,-1,0),(0,0,-1)),TM,c),'hand.L':((.24,-.36,1.0),(1,.3,-.5),(-.3,-1,0),(0,0,-1)),'curl.R':.2,'curl.L':.3}));y=.10*abs(sn(t*8))*(1-k);diri(P_,**hdp(6,t,spine=(.05,0,0),neck=(.05,0,0),head=(.16-.20*k+y*.2,0,-.10-.25*k),look=(-.12,-.12*(1-k)),lid=.1-.4*k,naik=.2+1.1*k,cemas=.8*k,senyum=-.4,jaw=.08+y+.12*k,**{'hand.L':((.07,-.30,1.16),(1,.3,-.5),(-.5,-.8,.2),(-.3,.2,1)),'hand.R':((-.12,-.27,1.22),(-1,.3,-.5),(.6,-.4,.5),(.5,.6,0)),'curl.L':.3,'curl.R':(.4,.5,.6,.75,.85)}));up();mb.location=P_.o.matrix_world@V((.0,-.37,1.17));p=V((.18,-1.75,1.45)).lerp(V((.10,-1.45,1.46)),ez(t/2));cam(p,(.07,.6,1.38),34,None);S.camera.data.dof.use_dof=False
elif shot=='E2':   # anak ngaku ke ibunya
    SPT[0]=0;ruang(wc=0,makan=0,foto=0);[setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(('ftk','ft','bk')) and o.location.z<0 and 0];A=taruhs(murid(2),1.28,.80,.55);I=taruhs(tw0(),1.92,.95,-.60);ml=ML_('M1',W0(.6),1.8);R1=W0(.6);RE=W_.get('E2e',R1+1.7);TM=tutupmulut(A);sp=emp();box('sp',(0,0,0),(.05,.012,.20),mat('spk',(.45,.24,.10),.5),.004,par=sp)
    def upd(t):
        c=ez((t-RE)/.15);k=ez((t-RE+.5)/.35);s=ez((t-R1+.1)/.15);diri(A,**hdp(4,t,spine=(.03,0,0),neck=(.03,0,.1),head=(.02-.06*c,0,.32),look=(.10,.02),lid=-.05-.35*c,naik=.4+.9*c,cemas=.6*s+1.*c,senyum=.7*(1-s)-.5*c,jaw=.03+.5*ml(t)*(1-c),**{'hand.R':lh(SMP('.R'),TM,c),'hand.L':SMP('.L'),'curl.R':.18}));diri(I,**hdp(7,t,spine=(.05*k,0,0),neck=(.04,0,-.1),head=(.03+.05*k,-.08*k,-.36),look=(-.10,.02),lid=.10-.35*k*(1-ez((t-RE-.2)/.3)),naik=.6-1.7*k,cemas=.2-1.7*k,senyum=.7-1.5*k,jaw=.03+.06*k,**{'hand.L':((.20,-.22,1.12),(1,.4,-.3),(-.2,-.3,1),(-1,.2,0)),'hand.R':((-.19,-.02,.98),(-1,.7,-.1),(.7,.3,-.5),(1,.3,0)),'curl.L':.7,'curl.R':.4}));up();sp.location=I.o.matrix_world@I.pm['finger2-1.L'].translation+V((0,-.02,.06));sp.rotation_euler=(.2,.1,0);p=V((1.60,-1.20,1.45)).lerp(V((1.60,-.88,1.47)),ez(t/2.4));cam(p,(1.60,.9,1.38),40,None);S.camera.data.dof.use_dof=False
elif shot=='E3':   # arisan: semua nengok barengan
    SPT[0]=0;ruang(wc=0,foto=0);x,y=MJ;L=[(tw3(),x-.52,y+.56,.40),(tante(),x,y+.66,0),(tw2(),x+.52,y+.56,-.40)];D=[]
    for h,a,b,r in L:taruhs(h,a,b,r);kursi(a,b,r);D.append(duduk(h,-.38))
    ml=ML_('I1',W0(.7),1.9);R1=W0(.7);RE=W_.get('E3e',R1+1.8);H=L[1][0];up();TM=tutupmulut(H)
    # badan duduk lebih rendah: geser tangan mengikuti pinggul
    dz=D[1]['root'][0][2];TM=((TM[0][0],TM[0][1]+.02,TM[0][2]+dz),)+TM[1:]
    def upd(t):
        c=ez((t-RE)/.15);k=ez((t-RE+.35)/.14);s=ez((t-R1+.1)/.15);HM=lambda q,sg:((sg*.17,-.36,.835),(sg,.35,-.5),(-sg*.3,-1,0),(0,0,-1))
        diri(H,**D[1],**hdp(3,t,spine=(.10,0,0),neck=(.05,0,0),head=(.02-.06*c,0,0),look=(.12*sn((t-RE-.2)*8)*c,0),lid=-.05-.3*c,naik=.5+.8*c,cemas=.4*s+1.1*c,senyum=1.0*(1-s)-.4*c,jaw=.03+.5*ml(t)*(1-c),**{'hand.R':lh(HM('.R',-1),TM,c),'hand.L':HM('.L',1),'curl.R':.2,'curl.L':.3}))
        for i,sg in((0,1),(2,-1)):h=L[i][0];tw=.03*sn(t*9+i)*(1-k);diri(h,**D[i],**hdp(i+5,t,spine=(.10,0,.12*sg*k),neck=(.05,0,.15*sg*k),head=(.02+tw,0,sg*(-.18*(1-k)+.62*k)),look=(sg*.12*k,0),lid=.25*(1-k)-.30*k,naik=.5-1.4*k,cemas=-1.5*k,senyum=1.4*(1-k)-1.2*k,jaw=.20*(1-k)+.02,**{'hand.L':HM('.L',1),'hand.R':HM('.R',-1),'curl.L':.3,'curl.R':.3}))
        p=V((x,y-1.30,1.42)).lerp(V((x,y-.92,1.32)),ez(t/2.8));cam(p,(x,y+.62,1.12),31,None);S.camera.data.dof.use_dof=False
elif shot in('F1','F2','F3'):
    pv=labpintu();C_=taruhs(codet(),0,.62,0);R=taruhs(rendi(),.42,.86,-.10);ASP=asap(34,(0,1.6,.5),4)
    if shot=='F1':   # BRAK: pintu roboh
        TK=W0(.5);K=[(box('sr',(0,0,-5),(.04*(1+i%3),.012,.02),mat('rk2',(.12,.075,.04),.55,noise=.4,scale=12),.002),random.Random(i)) for i in range(26)];K=[(o,V((r.gauss(0,.4),1.9,r.uniform(.6,1.8))),V((r.gauss(0,1.),-r.uniform(.8,3),r.uniform(0,2.2))),r.uniform(-9,9)) for o,r in K]
        def upd(t):
            u=max(0,t-TK);pv.rotation_euler=(min(pi/2-.03,1.0*u+9.*u*u),0,.02*sn(u*20)*(u>0)*math.exp(-3*u));ASP(u);w=ez((t-TK-.28)/1.15);st=1-w;ph=u*7
            for h,y0,x0,s in((C_,2.66,0,0),(R,3.0,.36,.6)):h.o.location=(x0,y0-(1.62 if s==0 else 1.50)*w,h.sol+.012*abs(sn(ph+s))*st);fz=h.H['foot.L'].z;q=.16*sn(ph+s)*st*(u>.2);kk=(1-ez(u/.35)) if s==0 and t>TK-.25 else 0;diri(h,**hdp(2+s,t,spine=(.05,0,0),neck=(.05,0,0),head=(.08,0,0),lid=.25 if s==0 else .1,naik=-1.4 if s==0 else .3,cemas=-1.6 if s==0 else 0,senyum=-.8 if s==0 else .9,**{'foot.L':((.11,q,fz),(.2,-1,0)),'foot.R':((-.11,-q-.52*kk,fz+.62*kk),(-.2,-1,0),(-1.0*kk,0,0)),'hand.L':SMP('.L'),'hand.R':SMP('.R')}))
            for o,p,v,w_ in K:o.location=(p+v*u+V((0,0,-4.9*u*u))) if u>0 else (0,0,-5);o.location.z=max(.01,o.location.z) if u>0 else -5;o.rotation_euler=(w_*min(u,.6),w_*min(u,.6)*.7,w_)
            j=math.exp(-7*u)*(u>0);cam(V((-.25,-1.60,1.02+.03*j*sn(t*75))),(0,1.4,1.22+.02*j*sn(t*60)),31,None);S.camera.data.dof.use_dof=False;S.camera.rotation_euler.rotate_axis('Z',.05*j*sn(t*50))
    elif shot=='F2':   # Rendi ngadu, Bos Codet ngancem
        mr=ML_('R3',W_.get('F2',.4),1.8);mc=ML_('C1',W_.get('F2b',2.4),2.0);T2=W_.get('F2b',2.4)
        def upd(t):
            g=ez((t-T2+.3)/.3);q=ez((t-.2)/.3)*(1-ez((t-T2+.5)/.4));diri(R,**hdp(5,t,spine=(.05,0,.10),neck=(.05,0,.1),head=(.02,.05,.42*(1-g)),look=(.05,0),lid=.22,naik=.5,cemas=-.2,senyum=1.3-.3*g,jaw=.03+.45*mr(t),**{'hand.L':SMP('.L'),'hand.R':lh(SMP('.R'),((-.16,-.42,1.32),(-1,.3,-.6),(.15,-1,.05),(.6,0,-.7)),q),'curl.R':(.5,.05*q+.3*(1-q),.8*q+.2,.85*q+.1,.9*q+.1)}))
            n=.05*ml_(t) if 0 else 0;diri(C_,**hdp(2,t,spine=(.04+.10*g,0,0),neck=(.05+.04*g,0,0),head=(.06,.06*g,-.28*(1-g)*q),look=(0,-.02),lid=.26,naik=-1.3,cemas=-1.7,senyum=-.8,jaw=.03+.46*mc(t),**{'hand.L':((.22,-.40,.93),(1,.3,-.3),(-.2,-1,0),(0,0,-1)),'hand.R':lh(SMP('.R'),((-.10,-.44,1.20),(-1,.3,-.6),(.1,-1,.1),(.5,0,-.8)),g),'curl.R':(.6,.05*g+.3*(1-g),.9*g,.95*g,.95*g),'curl.L':.3}));p=V((.14,-1.02,1.40)).lerp(V((.04,-.62,1.36)),g);cam(p+V((0,0,.02*sn(t*.9))),V((.20,.7,1.42)).lerp(V((.10,.65,1.46)),g),33,None);S.camera.data.dof.use_dof=False
    else:   # nyomot permen: KRIUK -> keceplosan -> anaknya nengok pelan
        mc=ML_('C2',W0(1.7),2.8);T2=W0(1.7);T3=W_.get('F3b',4.9);RE=W_.get('F3e',T2+2.75);mr=ML_('R4',T3,.8);pm=permen(.015);HK=kemulut(C_,dict(spine=(.10,0,0),neck=(.06,0,0),head=(.02,0,0)));TM=tutupmulut(C_,'.L')
        def upd(t):
            m=ez((t-.1)/.55);d=ez((t-1.0)/.35);kr=(.12+.12*sn(t*24))*(.75<t<1.45);s=ez((t-T2+.05)/.12);c=ez((t-RE)/.15);k=ez((t-RE+.15)/.9);b=hdp(2,t,spine=(.10-.08*c,0,0),neck=(.06,0,0),head=(.02-.05*s,.0,0),look=(.13*sn((t-RE-.15)*7)*c,0),lid=.22*(1-s)-.30*s-.15*c,naik=-1.0*(1-s)+1.1*s,cemas=-1.4*(1-s)+1.5*s,senyum=-.3-.5*s,jaw=.03+.18*(.35<t<.75)+kr+.46*mc(t)*(1-c));b['hand.R']=lh(HK,((-.20,-.36,.98),(-1,.3,-.4),(.2,-1,-.1),(0,0,-1)),d) if d else lh(((-.05,-.72,.95),(-1,.3,-.4),(.2,-1,-.1),(0,0,-1)),HK,m);b['curl.R']=(.35,.45,.6,.75,.85);b['hand.L']=lh(((.22,-.40,.93),(1,.3,-.3),(-.2,-1,0),(0,0,-1)),TM,c);b['curl.L']=.25;diri(C_,**b)
            if .3<t<.75:jepit(C_,pm)
            else:pm.location=(0,0,-5)
            diri(R,**hdp(5,t,spine=(.05,0,-.06*k),neck=(.04,0,-.15*k),head=(.02+.02*k,-.08*k,-.20-.38*k),look=(-.12*k,.01),lid=.20*(1-k)-.35*k,naik=.4+.8*k,cemas=.9*k,senyum=1.1*(1-s)-.7*k,jaw=.03+.10*k+.4*mr(t),**{'hand.L':SMP('.L'),'hand.R':SMP('.R')}));p=V((.02,-.62,1.36)).lerp(V((.12,-.52,1.42)),ez((t-T2)/2));cam(p,V((.02,.65,1.46)).lerp(V((.19,.7,1.47)),ez((t-RE+.55)/.6)),36,None);S.camera.data.dof.use_dof=False
elif shot in('G1','G2','G4'):   # Herlambang meledak / dingin
    lab(.24);H=taruhs(herlambang(1,1),0,.80,0);kristal((.0,-.02,.885),30,.017,3,.10);labu((-.58,.05,.885),.09,(.02,.20,.9),.6,.6);labu((.60,.0,.885),.10,(.02,.20,.9),.7,.6);light('AREA',(-1.0,-1.1,2.1),(0,.7,1.45),52,.7,(1,.88,.74));light('AREA',(.3,-.45,1.05),(0,.7,1.5),12,.5,(.15,.42,1))
    PO=lambda q,s:((s*.30,-.42,.925),(s,.4,.1),(-s*.15,-1,0),(0,0,-1))
    if shot=='G1':
        TS=W0(.45);ml=ML_('H3',W_.get('G1b',.55),2.4);AP=apibesar();tb=terbang(46,(0,-.05,.93),6,(.9,.8),(1.4,3.2),lambda i:permen(.011,i),.12);fl=light('POINT',(0,-.1,1.25),(0,0,0),0,.1,(.12,.45,1))
        def upd(t):
            u=t-TS;a=ez((t-.05)/.22)*(1-ez((u+.10)/.10));k=ez((u+.02)/.08);j=math.exp(-5*max(0,u))*(u>0);fw=k*(6+3*sn(t*31)+2*sn(t*47));tb(u,.89)
            AP(t,k*(.80+.30*math.exp(-3*max(0,u))))
            fl.data.energy=26*k*(.8+.2*sn(t*29))*math.exp(-.5*max(0,u))+0;g=.03*sn(t*31)*k;diri(H,**hdp(1,t,spine=(.10-.06*a+.30*k,0,0),neck=(.04,0,0),head=(.02-.14*k+g*.6,g*.5,.03*sn(t*13)*k),look=(0,.03),lid=.25*(1-k)-.10*k,naik=-1.5-.6*k,cemas=-2.0,senyum=-1.0,jaw=.04+.70*ml(t),**{'hand.L':((.30-.04*a,-.42+.10*a,.925+.42*a),(1,.4,.1),(-.15,-1,.6*a),(0,0,-1)),'hand.R':((-.30+.04*a,-.42+.10*a,.925+.42*a),(-1,.4,.1),(.15,-1,.6*a),(0,0,-1)),'curl.L':.25,'curl.R':.25}));p=V((0,-1.05,1.30)).lerp(V((0,-.62,1.22)),ez((t-TS)/2.6));q=.035*j+.004*k;cam(p+V((q*sn(t*83),0,q*sn(t*71))),(0,.62,1.36),36,None);S.camera.data.dof.use_dof=False;S.camera.rotation_euler.rotate_axis('Z',.05*j*sn(t*57))
    else:
        nm='H4' if shot=='G2' else 'H5';ml=ML_(nm,W0(.7),1.3)
        def upd(t):
            z=ez(t/2.4);diri(H,**hdp(1,t*.5,spine=(.28,0,0),neck=(.05,0,0),head=(.10-.20*ez((t-.1)/.6)*(shot=='G2')-.05,.04 if shot=='G2' else -.10,.0),look=(0,.04),lid=.30,naik=-1.6,cemas=-1.9,senyum=-.4,jaw=.02+.36*ml(t),**{'hand.L':PO('.L',1),'hand.R':PO('.R',-1),'curl.L':.25,'curl.R':.25}));cam(V((.10,-.42,1.33)).lerp(V((.06,-.24,1.36)),z) if shot=='G2' else V((-.12,-.22,1.35)).lerp(V((-.08,-.10,1.37)),z),(0,.55,1.42),40 if shot=='G2' else 44,None);S.camera.data.dof.use_dof=False
elif shot in('G3','G5'):   # Bos Codet ciut
    labpintu();C_=taruhs(codet(),0,.62,0);R=taruhs(rendi(),.40,.90,-.10);kg=keringat(C_);ml=ML_('C3' if shot=='G3' else 'C4',W0(.4),1.3 if shot=='G3' else 2.2);T2=W0(.4)
    def upd(t):
        x=1 if shot=='G5' else .75;g=.012*sn(t*43)*x;n=ez((t-T2-1.0)/.3)*(shot=='G5');diri(C_,**hdp(2,t,spine=(-.04+.10*n,0,g*.6),neck=(.02+.06*n,0,0),head=(-.02+.12*n+g*.5,g,.0),look=(.02,.03),lid=-.35,naik=1.4,cemas=1.8,senyum=-1.2,jaw=.05+.05*abs(sn(t*21))*x+.38*ml(t),**{'hand.L':((.06,-.24,1.20+g),(1,.4,-.5),(-.6,-.2,.7),(-.4,.8,.2)),'hand.R':((-.06,-.25,1.17+g),(-1,.4,-.5),(.6,-.2,.7),(.4,.8,.2)),'curl.L':.75,'curl.R':.75}));kg(t,1.);diri(R,**hdp(5,t,spine=(.02,0,0),neck=(.03,0,0),head=(-.02,0,g),look=(-.04,.03),lid=-.35,naik=1.4,cemas=1.7,senyum=-.9,jaw=.22,**{'hand.L':SMP('.L'),'hand.R':SMP('.R')}));p=V((.10,-.58,1.52)).lerp(V((.08,-.40,1.52)),ez(t/2.5));cam(p,(.10,.65,1.47),35 if shot=='G3' else 38,None);S.camera.data.dof.use_dof=False
elif shot=='G6':   # uang becek dijatuhkan di depan sepatu Rendi (dilihat dari lantai)
    lab(.24);[setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(('ml','mlb'))];H=taruhs(herlambang(1,1),-.06,.72,0);R=taruhs(rendi(),.40,-.16,pi-.25);U=uang(.25,.110);ml=ML_('H6',W0(1.0),1.9);TJ=.40;SR=V((.16,.22,.010));light('AREA',(-1.0,-.8,1.9),(0,.7,1.3),105,.7,(1,.88,.74));light('AREA',(-.5,-1.1,.6),(0,.3,.5),30,.6,(.75,.85,1))
    def upd(t):
        k=ez((t-TJ)/.12);f=min(1,max(0,t-TJ)/.70);diri(H,**hdp(1,t,spine=(.14,0,0),neck=(.08,0,0),head=(.10,.05,.10),look=(.04,-.02),lid=.32,naik=-1.4,cemas=-1.7,senyum=.1,jaw=.02+.40*ml(t),**{'hand.R':((-.22,-.40,1.02),(-1,.3,-.5),(.25,-1,-.1),(0,0,-1)),'hand.L':SMP('.L'),'curl.R':(.5-.3*k,.5-.4*k,.6-.4*k,.7-.4*k,.8-.5*k)}));up();w=H.o.matrix_world@H.pm['finger2-3.R'].translation+V((0,0,-.03));U.location=w.lerp(SR,f)+V((.10*sn(f*10)*(1-f),.04*cs(f*8)*(1-f),0)) if f>0 else w;U.rotation_euler=(1.2*(1-f)*sn(f*11),1.0*(1-f)*cs(f*9),.4+2.2*(1-f))
        b=ez((t-TJ-.75)/.3);diri(R,**hdp(5,t,root=((0,.04*b,0),(0,0,0)),**{'hand.L':SMP('.L'),'hand.R':SMP('.R'),'curl.L':.3+.5*b,'curl.R':.3+.5*b}));q=ez((t-TJ)/.6);p=V((-.10,-1.05,.62)).lerp(V((-.16,-1.0,.30)),q);cam(p,V((.02,.6,1.12)).lerp(V((.05,.6,.80)),q),27,None);S.camera.data.dof.use_dof=False
elif shot[0]=='H':   # makan malam
    SPT[0]=0;G=ruang(wc=0,foto=0);x,y=MJ;H=herlambang(1,0,(.035,.085,.095));B=bimo();I=tante();L=[(B,x-.50,y+.58,.45),(H,x,y+.70,0),(I,x+(.62 if shot=='H3' else .50),y+.58,-.45)];D=[]
    for h,a,b,r in L:taruhs(h,a,b,r);kursi(a,b,r);D.append(duduk(h,-.40))
    TG=lambda s:((s*.17,-.38,.835),(s,.35,-.5),(-s*.3,-1,0),(0,0,-1));pm=permen(.023,2);light('AREA',(x,y-1.4,1.9),(x,y+.6,1.2),12,.9,(1,.90,.78))
    if shot=='H1':
        mb=ML_('B1',W0(2.6),1.1);T1=W0(2.6);T2=W_.get('H1b',4.1);mh=ML_('H7',T2,.7);BT=[sph('nsk',(0,0,-5),.012,mat('nasi',(.93,.92,.87),.7,noise=.05,scale=90,bump=1.,bscale=130)) for _ in range(1)]
        def upd(t):
            q=ez((t-T1+.35)/.25);u=ez((t-T1-.15)/.4)*(1-ez((t-T1-1.2)/.3));g=ez((t-T1-.4)/.3)*(1-ez((t-T2-1.0)/.4));diri(B,**D[0],**hdp(3,t,spine=(.10,0,.04*q),neck=(.05,0,.15*q),head=(.02-.04*u,.0,.50*q),look=(.10*q,.06*u),lid=.10-.2*u,naik=.3+.7*u,cemas=.2,senyum=.6,jaw=.03+.10*abs(sn(t*8))*(1-q)+.42*mb(t),**{'hand.L':TG(1),'hand.R':TG(-1),'curl.L':.3,'curl.R':.3}));diri(H,**D[1],**hdp(1,t,spine=(.12,0,0),neck=(.06,0,-.05*g),head=(.10-.08*g,0,-.42*g),look=(-.13*g,-.08*(1-g)),lid=.18-.35*g*(t<T2-.2)+.14*(t>=T2-.2),naik=.2+.5*g,cemas=.4*g,senyum=-.2,jaw=.03+.12*abs(sn(t*7))*(1-q)+.35*mh(t),**{'hand.L':TG(1),'hand.R':TG(-1),'curl.L':.3,'curl.R':.3}));diri(I,**D[2],**hdp(6,t,spine=(.10,0,0),neck=(.05,0,-.1*q),head=(.04,0,-.40*q),look=(-.08*q,0),lid=.05,naik=.4,senyum=.8,jaw=.03+.08*abs(sn(t*6))*(1-q),**{'hand.L':TG(1),'hand.R':TG(-1),'curl.L':.3,'curl.R':.3}));pm.location=(0,0,-5);w=ez(t/2.4);p=V((x+.55,y-1.75,1.62)).lerp(V((x-.05,y-1.10,1.34)),w);cam(p,(x-.02,y+.66,1.11),33,None);S.camera.data.dof.use_dof=False
    elif shot=='H2':   # Bimo menyodorkan permen
        mb=ML_('B2',W0(.7),3.6);T1=W0(.7);TE=T1+3.0
        def upd(t):
            g=ez((t-.15)/.5);e=ez((t-T1-2.3)/.35);diri(B,**D[0],**hdp(3,t,spine=(.13,0,.10),neck=(.05,0,.12),head=(.03,-.07*e,.42),look=(.12,0),lid=.16+.08*e,naik=.4+.4*e,cemas=-.3,senyum=.9+.5*e,jaw=.03+.42*mb(t),**{'hand.R':TG(-1),'hand.L':((.16,-.40-.10*g,.90+.03*g),(1,.35,-.5),(.15,-1,0),(0,0,1)),'curl.R':.3,'curl.L':.25}));diri(H,**D[1],**hdp(1,t,spine=(.12-.10*g,0,0),neck=(.05,0,-.05),head=(.10-.02*g,0,-.36),look=(-.10,-.12+.10*e),lid=.05-.42*g,naik=.3+1.0*g,cemas=1.4*g,senyum=-.9*g,jaw=.05+.08*g,**{'hand.L':TG(1),'hand.R':TG(-1),'curl.L':.3+.4*g,'curl.R':.3+.4*g}));diri(I,**D[2],**hdp(6,t,spine=(.10,0,0),neck=(.05,0,-.1),head=(.04,0,-.45),look=(-.1,0),naik=.6,senyum=.9,**{'hand.L':TG(1),'hand.R':TG(-1),'curl.L':.3,'curl.R':.3}));up();w=B.o.matrix_world@(B.pm['finger3-1.L'].translation);pm.location=w+V((.0,-.02,.028));p=V((x-.10,y-1.0,1.32)).lerp(V((x-.17,y-.62,1.24)),ez(t/3.6));cam(p,(x-.22,y+.62,1.12),30,None);S.camera.data.dof.use_dof=False
    else:   # H3: permen di depan mulut, keringat, mata kanan-kiri
        kg=keringat(H);up();b0=dict(D[1],spine=(.12,0,0),neck=(.06,0,0),head=(.04,0,0));HK=kemulut(H,b0);HK=((HK[0][0],HK[0][1]-.05,HK[0][2]-.045),)+HK[1:];TE=json.load(open(RD+'jumlah.json'))['H3']/24
        def upd(t):
            m=ez((t-.1)/1.6);z=ez((t-TE+.9)/.8);g=.004*sn(t*41)*m;lx=.15*sn(min(6,t*1.9))*(1-z);h_=lh(TG(-1),HK,m);h_=((h_[0][0]+g,h_[0][1]+.045*z,h_[0][2]+g+.015*z),)+h_[1:];diri(H,**D[1],**hdp(1,t,spine=(.12,0,0),neck=(.06,0,0),head=(.04,0,lx*.5),look=(lx,0),lid=-.28+.45*z,naik=1.2,cemas=1.6,senyum=-.8,jaw=.04+.24*ez((t-TE+1.2)/.6),**{'hand.R':h_,'hand.L':TG(1),'curl.R':(.35,.45,.6,.75,.85),'curl.L':.75}));kg(t,1.);jepit(H,pm);diri(B,**D[0],**hdp(3,t*.6,spine=(.15,0,.10),neck=(.05,0,.12),head=(.03,0,.42),look=(.12,0),lid=.18,naik=.5,cemas=-.5,senyum=1.5,**{'hand.R':TG(-1),'hand.L':TG(1),'curl.R':.3,'curl.L':.3}));diri(I,**D[2],**hdp(6,t,spine=(.13,0,0),neck=(.05,0,-.1),head=(.04,0,-.45),look=(-.1,0),naik=.6,senyum=.6,**{'hand.L':TG(1),'hand.R':TG(-1),'curl.L':.3,'curl.R':.3}));p=V((x,y-.72,1.24)).lerp(V((x,y-.18,1.20)),ez(t/TE)**.8);cam(p,(x,y+.66,1.155),34,None);S.camera.data.dof.use_dof=False
    _ub=upd
    def upd(t):_ub(t);namabimo(B)
elif shot=='J1':   # topi & permen kegigit, gelap: layar bersambung
    lab(.10);H=orang('dm',[],0,0,(.6,.45,.35),None,(.02,.02,.02));H.o.location=(9,9,0)
    TP=herlambang(1,1);TP.o.location=(9,8,0);hh=[o for o in TP.o.children if 'topi' in o.name or 'tp' in o.name];dunia((.05,.08,.16),.3);e=emp((0,0,.885))
    e.rotation_euler=(0,0,.35);up();M=[]
    for o in hh:
        m=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));q=bpy.data.objects.new('tpx',m);S.collection.objects.link(q);M.append(q)
    zz=min(v.co.z for q in M for v in q.data.vertices);yc=sum(v.co.y for v in M[0].data.vertices)/len(M[0].data.vertices)
    for q in M:
        for v in q.data.vertices:v.co.z-=zz;v.co.y-=yc
        q.parent=e
    kristal((.165,-.16,.885),5,.015,2,.03);light('AREA',(-.7,.6,1.7),(0,-.05,.95),40,.4,(.40,.62,1));light('AREA',(.8,-.5,1.5),(0,-.05,.95),5,.4,(1,.80,.55));light('POINT',(.165,-.23,.96),(0,0,0),.5,.03,(.1,.42,1))
    def upd(t):a=-.20+.06*t;p=V((.85*sn(a)+.05,-.05-.85*cs(a),1.16));cam(p,(.04,-.05,.98),40,None);S.camera.data.dof.use_dof=False
if not shot.startswith('CAST') and 'upd' not in dir():raise SystemExit('adegan belum ada: '+shot)
