EVS=.62 if shot in('A2','A4','A5') else .18-(.10 if shot[0] in 'DEG' else .20 if shot=='B4' else 0)
CEPAT.update({'A1':[(0,99)],'B1':[(0,99)],'B1b':[(0,24)],'B3b':[(0,14)],'C1':[(int(24*WK.get('C1',0))-2,int(24*WK.get('C1',0))+12)],'D1':[(int(24*WK.get('D1',0))-2,int(24*WK.get('D1',0))+14)],'D3':[(0,16)],'D6':[(int(24*WK.get('D6',0))-1,99)],'F1':[(0,16)],'F2':[(0,10)]})
MLT=lambda *k:mulut(*[(q[:2] if q[-2:]!='10' else q,WK[q]) for q in k])
DU=lambda s:WK['_d'][s]
MRH=dict(naik=1.0,cemas=-1.1,lid=-.45);BENGONG=dict(naik=1.3,cemas=.5,lid=-.6)
PING={'hand.L':((.25,-.02,.98),(1,.35,-.1),(-.75,-.5,-.35),(-.2,-.2,-1)),'curl.L':.35};PINGR={'hand.R':((-.25,-.02,.98),(-1,.35,-.1),(.75,-.5,-.35),(.2,-.2,-1)),'curl.R':.35}
TJ=(.55,.03,.9,.95,.95)   # jari menunjuk
def jalan(h,w,am=.20,**k):   # langkah santai
    s=sn(w);c=cs(w);fz=h.H['foot.L'].z;b={'root':((0,0,-.02+.012*abs(c)),(.03,0,.05*s)),'spine':(.03,0,-.08*s),'foot.L':((.08,-am*s,fz+.07*max(0,c)),(.1,-1,0),(.35*max(0,s*-1),0,0)),'foot.R':((-.08,am*s,fz+.07*max(0,-c)),(-.1,-1,0),(.35*max(0,s),0,0)),'hand.L':((.25,-.05+.16*s,.88),(.5,1,0)),'hand.R':((-.25,-.05-.16*s,.88),(-.5,1,0))};b.update(k);diri(h,**b)
def sapuan(h,sp,w,k=1.,**q):   # dua tangan di gagang sapu; w fase ayunan
    s=sn(w)*k;A=V((-.10-.10*s,-.34,1.16));U=V((-.02+.42*s,-.46,.23+.03*abs(s)));d=(A-U).normalized();B_=A-d*.36
    b={'spine':(.16,0,.14*s),'neck':(.02,0,0),'head':(.06,0,-.10*s),'hand.R':(tuple(A+V((-.055,.055,-.03))),(-1,.5,-.5),(.75,-.55,-.15),(.45,.75,-.45)),'curl.R':.72,'hand.L':(tuple(B_+V((.055,.055,-.03))),(1,.5,-.5),(-.75,-.55,-.15),(-.45,.75,-.45)),'curl.L':.72};b.update(q);diri(h,**b);up();mw=h.o.matrix_world;a=mw@A;u=mw@U;d=(a-u).normalized();x=(mw.to_3x3()@V((1,0,0)));y=d.cross(x).normalized();x=y.cross(d);sp.matrix_world=M.Translation(u)@M((x,y,d)).transposed().to_4x4()
def silau(m,tg=(-.3,4.8,0),e=1500,dr=(-.9,5.6,6.5)):l=light('SPOT',dr,tg,e,.10,(1,.93,.70));l.data.spot_size=.30;l.data.spot_blend=.35;return l
if shot=='A1':   # gorden dibuka
    N1['full']=1;kam(kursi=1);h=kamu();I=mamah();tidurkan(h);I.o.location=(-1.40,.72,0);I.o.rotation_euler=(0,0,.62);ML=MLT('M1');GR=[o for o in S.objects if o.name.startswith('gorden')];MV.extend(GR);gx=[-1.5,-.5]
    def upd(t):
        m=ML(t);k=ez((t+.06)/.24);p=ez((t-.12)/.18);j=sn(t*26)*.012*m
        for o,x in zip(GR,gx):
            s=1.55-.55*k;c=x+(.20 if x<-1 else -.20)*(1-k)+(.02*sn(t*20)*math.exp(-5*t));o.scale=(s,1,1);o.location.x=c-s*x
        w=V((.30,.10,1.35)).lerp(V((.50,.14,1.36)),p);diri(I,spine=(.05-.05*m,0,-.08),neck=(.02,0,0),head=(-.02-.07*m,.05,.02+j),jaw=.10+1.0*m,**MRH,**{**PINGR,'hand.L':(tuple(w),(.3,.6,-.8),(.75,.62,.10),(0,.1,-1)),'curl.L':TJ})
        q=ez((t-.10)/.15);diri(h,spine=(0,0,.05),head=(-.10*q,0,.25*q),lid=1-.35*q*(sn(t*30)>.2),cemas=.9*q,naik=.2*q,jaw=.35-.15*q,senyum=-.5*q,**{'hand.R':((-.22,-.10,.95),(-1,.4,0)),'hand.L':((.24,-.10,.95),(1,.4,0))});cam((.62,-1.50,1.62),(-.66,.80,1.02),29,None)
elif shot in('A2','A4','A5'):   # Rio si anak emas
    N1['full']=1;rumahrio(jam=(6,0));sampingan();pagi();h=rio();sp=sapu();silau(0);light('AREA',(-1.4,7.4,2.6),(-.3,4.8,1.2),60,1.4,(1,.92,.78));debu(46,(-1.1,4.2,.3),(.6,5.9,2.6),k=2.0)
    if shot=='A2':
        h.o.location=(-.3,4.9,0);h.o.rotation_euler=(0,0,pi-.25)
        def upd(t):w=t*5.2;sapuan(h,sp,w,1.,senyum=1.1,jaw=.10,naik=.5,lid=.12);cam((-1.0,8.1,2.05),(-.36,4.8,.98),32,None)
    else:
        h.o.location=(-.3,4.9,0);h.o.rotation_euler=(0,0,pi)
        def upd(t):
            if shot=='A4':
                k=ez((t-.15)/.9);n=hal(2,t,.7);sapuan(h,sp,1.2+t*1.5,.55*(1-.8*k),spine=(.10-.12*k,0,.10*(1-k)),neck=(0,0,.05),head=(.12-.20*k,.10*k,.55*(1-k)+.04*n),senyum=.5+.9*k,jaw=.10+.22*k,naik=.3+.6*k,lid=max(kedip(1.9,t),.10));cam((-.12,7.25,.98),(-.30,4.9,1.18),36,None)
            else:   # bergaya
                k=pegas(t/.45);s=sn(t*2.6);sp.matrix_world=M.Translation(h.o.matrix_world@V((-.40,-.16,.26)))@M.Rotation(-.05,4,'Y');diri(h,spine=(-.05,0,.10),neck=(0,0,.05),head=(-.08,.12+.03*s,-.12),senyum=1.5,jaw=.28,naik=.9*k,lid=.10,**{**PING,'hand.R':((-.37,-.115,1.08),(-1,.5,-.4),(.25,-.85,.10),(-.9,-.25,-.1)),'curl.R':.75});cam((-.42,7.0,1.36),(-.34,4.9,1.30),42,None)
elif shot=='A3':   # lima menit lagi
    N1['full']=1;kam(kursi=1);h=kamu();tidurkan(h);ML=MLT('K1');lm=WK['K1']+.35
    def upd(t):
        m=ML(t);n=sn(t*2.2);k=ez((t-lm+.15)/.35)*(1-.0*t);s=sn(t*9)*k;tb(h,1.,1.);diri(h,spine=(.0,0,.06),head=(.02+.02*n,.14,.16+.02*n),lid=1. if k<.2 or t>lm+.7 else .75,cemas=.5,naik=-.2+.4*k,jaw=.10+.65*m,senyum=-.35,**{'hand.R':tuple(tuple(V(a).lerp(V(b),k)) for a,b in zip(((-.20,-.16,1.12),(-1,.3,-.4),(.75,-.1,.4),(.2,1,0)),((-.27,-.40,1.44+.012*s),(-1,.2,-.6),(.05*s,-.62,.80),(.05,-.85,-.5)))),'curl.R':.35-.33*k,'hand.L':((.20,-.17,1.10),(1,.4,-.3),(-.8,-.1,.4),(-.1,1,0)),'curl.L':.45});cam((-.50,.30,1.95),(-.42,.98,.66),36,None)
elif shot[0]=='B':
    if shot in('B2','B2b'):
        G=ruangmakan();h=kamu();x,y=G['MJ'];Y=y+.60;h.o.location=(x,Y,0);G['kursi'](x,Y,0);DD=dudukk(h,-.36);bk_=bakwan(4);MV.append(bk_)
        if shot=='B2b':I=mamah();I.o.location=(x-.46,Y+.16,0);I.o.rotation_euler=(0,0,.42)
        ML=MLT('M3') if shot=='B2b' else None;light('AREA',(x+.3,-.7,1.9),(x,1.2,1.2),14,.7,(1,.92,.82))
        def upd(t):
            c=sn(t*13);z0=h.eyeC[0].z
            if shot=='B2':
                q=ez((t-(WK['N4']+1.0))/.4);g=ez((t-.05)/.25)*(1-ez((t-.75)/.3));w=V((-.22,-.36,.98)).lerp(V((-.055,-.235,z0-.155+DD['root'][0][2]*1.0)),g)
                diri(h,**DD,spine=(.10,0,.02*c),neck=(.05,0,0),head=(.02-.04*q,.04*c*(1-q),.22*q),jaw=(.12+.14*max(0,c))*(1-q)+.55*g+.05,senyum=.8*(1-q)-.5*q,naik=.4+.5*q,cemas=.6*q,lid=max(kedip(1.2,t),-.15*q),look=(.22*q,.04*q),**{'hand.R':(tuple(w),(-1,.4,-.7),(.42,-.35,.45),(.35,.75,-.35)),'curl.R':(.5,.55,.62,.7,.75),'hand.L':((.24,-.36,.80),(1,.4,-.4),(-.35,-.9,-.05),(0,0,-1)),'curl.L':.2});tempeltangan(h,bk_);cam((x-.05,-.62,1.36),(x-.02,1.25,1.10),37,None)
            else:
                m=ML(t);j=sn(t*24)*.02*m;k=ez(t/.22);I.o.location.x=x-.46-.35*(1-k);diri(I,spine=(.24+.05*m,0,-.05),neck=(.05,0,0),head=(.02-.06*m,.06,-.10+j),jaw=.10+1.0*m,**MRH,**{**PINGR,'hand.L':((.10,-.42,1.33+.05*m),(1,.4,-.6),(.0,-.45,.88),(-.9,-.1,.1)),'curl.L':TJ})
                diri(h,**DD,spine=(.02,0,-.12*k),neck=(.02,0,0),head=(-.02,-.10*k,.20*k),jaw=.16,senyum=-.6,naik=1.2*k,cemas=.9*k,lid=-.35*k,look=(.30*k,.0),**{'hand.R':((-.22,-.36,.98),(-1,.4,-.7),(.42,-.35,.45),(.35,.75,-.35)),'curl.R':(.5,.55,.62,.7,.75),'hand.L':((.24,-.36,.80),(1,.4,-.4),(-.35,-.9,-.05),(0,0,-1)),'curl.L':.2});tempeltangan(h,bk_);cam((x-.02,-.62,1.40),(x-.14,1.25,1.12),34,None)
    elif shot=='B4':   # ngintip dari balik teralis
        N1['full']=1;rumah('sore',isi=0,jam=(8,0),pintu=0);pagi();redup(.10);h=kamu();h.o.location=(1.18,2.13,0);h.o.rotation_euler=(0,0,pi);ML=MLT('K2');light('AREA',(.4,4.4,2.0),(1.17,2.2,1.5),7,.8,(1,.93,.82));[bpy.data.objects.remove(o) for o in list(S.objects) if o.name.startswith('ks') and abs(o.location.x-1.17)<.02 and abs(o.location.z-1.5)<.02 and o.dimensions.x<.2]
        def upd(t):
            m=ML(t);k=ez(t/.4);z=h.eyeC[0].z;j=sn(t*31)*.006*(t>.4);h.o.location=(1.18+j,2.11,-.10*(1-k));g=lambda s:((s*.185,-.33,z-.10),(s,.5,-.5),(-s*.05,-.35,.93),(-s*.2,-.9,-.3))
            diri(h,spine=(.05,0,0),neck=(.03,0,0),head=(.10-.04*m,.0,.03*sn(t*3)),jaw=.05+.55*m,senyum=-.9,naik=-.4,cemas=-1.5,lid=.42,look=(.06*sn(t*2),0),**{'hand.L':g(1),'curl.L':.62,'hand.R':g(-1),'curl.R':.62});cam((1.02,4.25,1.52),(1.17,2.3,1.46),50,None)
    else:
        N1['full']=1;rumah('sore',jam=(13,5) if shot[1]=='1' else (15,40),pintu=0);pagi();h=kamu();I=mamah() if shot!='B1' else None;light('AREA',(.6,-1.5,2.2),(.1,.9,1.35),26,.9,(1,.94,.86));h.o.location=(.30,.80,0)
        if shot in('B1','B1b'):kt=kertasnilai()
        if shot=='B1':
            def upd(t):
                k=pegas((t+.05)/.35);s=sn(t*8);z=1.24+.03*s-.14*(1-k);diri(h,spine=(-.04,0,.03*s),neck=(0,0,0),head=(-.05,.07*s,0),jaw=.30+.08*s,senyum=1.6,naik=1.1,lid=.02,**{'hand.L':((.155,-.33,z-.07),(1,.4,-.6),(-.35,-.55,.75),(-.75,.45,-.1)),'curl.L':.55,'hand.R':((-.155,-.33,z-.07),(-1,.4,-.6),(.35,-.55,.75),(.75,.45,-.1)),'curl.R':.55});kt.location=h.o.matrix_world@V((0,-.425,z+.03));kt.rotation_euler=(-.10,.03*s,0);cam((.30,-1.05,1.47),(.30,.8,1.28),36,None)
        elif shot=='B1b':
            I.o.location=(-.34,.72,0);I.o.rotation_euler=(0,0,.62);h.o.location=(.34,.86,0);h.o.rotation_euler=(0,0,-.30);ML=MLT('M2')
            def upd(t):
                m=ML(t);k=ez((t-.95*WK['M2'])/.25);q=ez(t/.3);j=sn(t*23)*.02*m;d=1-ez((t-WK['M2']-.2)/.6);z=1.02+.10*d
                diri(I,spine=(.10*k-.06*m,0,.05),neck=(.02,0,0),head=(-.01-.05*m,.08,.10+j-.25*(1-k)),jaw=.08+1.0*m,naik=.4+.8*k,cemas=-.9*k,lid=-.35*k+.10*(1-k),senyum=-.2,**{**PINGR,'hand.L':tuple(tuple(V(a).lerp(V(b),k)) for a,b in zip(((.22,-.18,1.05),(1,.4,-.4),(-.6,-.5,.3),(0,-.2,-1)),((.20,-.38,1.46+.04*m),(1,.4,-.6),(.05,-.20,.98),(-.95,-.1,.0)))),'curl.L':TJ if k>.3 else .5})
                diri(h,spine=(.02+.10*(1-d),0,0),neck=(.02+.10*(1-d),0,0),head=(-.04+.12*(1-d),.0,.10*q),jaw=.25*d+.04,senyum=1.3*d-1.0*(1-d),naik=.9,cemas=1.2*(1-d),lid=max(kedip(1.5,t),.12*(1-d)),look=(.16,.02),**{'hand.L':((.155,-.31,z-.07),(1,.4,-.6),(-.35,-.55,.75),(-.75,.45,-.1)),'curl.L':.55,'hand.R':((-.155,-.31,z-.07),(-1,.4,-.6),(.35,-.55,.75),(.75,.45,-.1)),'curl.R':.55});kt.location=h.o.matrix_world@V((0,-.405,z+.03));kt.rotation_euler=(-.10-.25*(1-d),0,-.30);cam((.02,-1.42,1.47),(.03,.8,1.20),36,None)
        else:   # napas
            ML=MLT('M4') if shot=='B3b' else None;h.o.location=(.20,.78,0);I.o.location=(-.62,.86,0);I.o.rotation_euler=(0,0,.75)
            if shot=='B3':
                for o in [I.o]+list(I.o.children_recursive):o.hide_render=True
            def upd(t):
                if shot=='B3':
                    b=sn(t*2.4-.6);v=max(0,b);h.o.scale=(1+.018*v,1+.018*v,1+.006*v);diri(h,spine=(-.07*v,0,0),neck=(.0,0,0),head=(-.08*v+.02,0,0),bahu=.12*v,jaw=.05+.32*max(0,-b),senyum=.3*v-.2,naik=.2+.6*v,cemas=.2,lid=.28+.60*v);cam((.20,-.42,1.50),(.20,.78,1.37),42,None)
                else:
                    m=ML(t);k=pegas((t-.0)/.30);j=sn(t*25)*.02*m;q=ez((t-.08)/.12);I.o.location=(-.36-.62*(1-min(1.08,k)),.74,0);h.o.scale=(1.02,1.02,1.012)
                    diri(I,spine=(.16,0,.12),neck=(.04,0,.05),head=(.0-.05*m,.14,.12+j),jaw=.08+1.05*m,**MRH,**{'hand.R':((-.19,-.36,1.16),(-1,.4,-.6),(.2,-.7,.6),(.3,.2,-.9)),'curl.R':.2,'hand.L':((.14,-.33,1.22+.04*m),(1,.4,-.6),(.35,-.65,.6),(-.7,-.1,-.6)),'curl.L':TJ})
                    diri(h,spine=(-.07,0,-.10*q),neck=(0,0,-.05*q),head=(-.05,-.14*q,.02*sn(t*40)*(t>.5)),bahu=.22,jaw=.0,senyum=-.9,naik=1.4*q,cemas=1.*q,lid=-.6*q,look=(.32*q,0));cam((.02,-.62,1.50),(.02,.78,1.35),39,None)
elif shot=='C1':   # disuruh nganter rantang
    N1['full']=1;rumah('sore',jam=(16,0),pintu=0);h=kamu();I=mamah();R_=rantang();light('AREA',(.6,-1.6,2.2),(0,.9,1.35),26,.9,(1,.92,.82));h.o.location=(.42,.90,0);h.o.rotation_euler=(0,0,-.55);ML=MLT('M5');tc=WK['C1']
    def upd(t):
        m=ML(t);u=min(1,t/1.5);w=u*2*pi*1.5;x=-1.35+1.05*u;k=ez((t-tc)/.22);a=1-u;I.o.location=(x,.84,.012*abs(sn(w))*(u<1));I.o.rotation_euler=(0,0,.62+.75*(1-ez((t-1.1)/.5)));p=((-.24,-.10,.92),(-1,.5,-.3),(0,-.25,-1),(1,0,0));e_=((-.02,-.47,1.22),(-1,.3,-.6),(.30,-.90,-.25),(.85,.25,.0));hr=P2(p,e_,k);f2=1-ez((t-tc-.8)/.3)
        s=sn(w)*(u<1);fz=I.H['foot.L'].z;diri(I,spine=(.03+.05*k,0,-.05*s),neck=(.02,0,.05),head=(-.01-.05*m,.07*k,.08+.02*sn(t*20)*m),jaw=.06+.95*m,naik=.5+.5*k,cemas=-.5*k,lid=max(-.25*k,kedip(1.7,t)),senyum=.1,**{'hand.R':hr,'curl.R':JJC,'hand.L':((.25,-.02,.98),(1,.35,-.1),(-.75,-.5,-.35),(-.2,-.2,-1)) if t<tc+1.35 else ((.30,-.33,1.28+.03*sn(t*9)),(1,.4,-.6),(.45,-.55,.6),(-.8,-.1,-.2)),'curl.L':.35 if t<tc+1.35 else TJ,'foot.L':((.09,-.18*s,fz+.04*max(0,cs(w))*(u<1)),(.1,-1,0)),'foot.R':((-.09,.18*s,fz+.04*max(0,-cs(w))*(u<1)),(-.1,-1,0))});jinjing(I,R_,'.R')
        q=ez((t-.7)/.3);g=ez((t-tc-.02)/.18);y=.03*math.exp(-6*max(0,t-tc))*sn(max(0,t-tc)*40);n=hal(3,t,.8);diri(h,spine=(.10-.13*g,0,.02*n),neck=(.05,0,.0),head=(.10-.14*g+y,.05*n,-.10+.10*q),jaw=.05+.14*g,senyum=-.7,naik=.1+1.0*g,cemas=-.2+.9*g,lid=.30*(1-g)-.20*g,look=(-.18*q,0),**{'hand.R':P2(((-.27,-.05,.86),(-.5,1,0),(0,-.1,-1),(1,0,0)),((-.20,-.22,1.12),(-1,.4,-.5),(.4,-.6,.6),(.4,.3,-.8)),g),'hand.L':P2(((.27,-.05,.86),(.5,1,0),(0,-.1,-1),(-1,0,0)),((.20,-.22,1.12),(1,.4,-.5),(-.4,-.6,.6),(-.4,.3,-.8)),g),'curl.L':.3,'curl.R':.3});cam((.06,-1.62,1.46),(.05,.8,1.12),33,None)
elif shot[0]=='D':
    N1['full']=1;PB=0 if shot in('D0','D1') else 1.55;Gr=rumahrio(jam=(16,5),pintu=0 if shot=='D3' else PB,isi=0);sampingan();h=kamu();R_=rantang()
    if shot in('D3','D6'):I=rio()
    BW=dict(zip(('hand.R','curl.R'),(JJG(-1),JJC)))
    if shot=='D0':
        light('AREA',(.8,7.6,2.6),(-.4,4.6,1.1),50,1.4,(1,.86,.66))
        def upd(t):w=t*2*pi*.95;h.o.location=(-.42,5.35-.72*t,.010*abs(sn(w)));h.o.rotation_euler=(0,0,0);jalan(h,w,.20,head=(.14,0,.12*sn(t*2)),neck=(.10,0,0),**{'hand.R':((-.265,-.03-.05*sn(w),.835),*JJG(-1)[1:]),'curl.R':JJC});jinjing(h,R_);cam((.30,8.0,1.62),(-.40,3.6,1.10),33,None)
    elif shot=='D1':
        h.o.location=(-.42,3.42,0);light('AREA',(1.9,4.7,2.0),(-.4,3.4,1.3),24,.8,(1,.88,.70));tk=WK['D1']
        def upd(t):
            k=ez((t-.05)/.35);g=ez((t-tc_)/.10) if 0 else ez((t-tk-.02)/.10);kn=sn(t*17)*.03*(t<tk)*k;y=sn(t*46)*.012*math.exp(-1.2*max(0,t-tk))*g;e=ez((t-tk-1.0)/.4);h.o.location=(-.42+y,3.42+.14*g,0);tb(h,1+.03*g*math.exp(-7*max(0,t-tk)),1-.05*g*math.exp(-7*max(0,t-tk)))
            diri(h,spine=(.02-.16*g+.12*e,0,0),neck=(.02,0,0),head=(.02-.08*g+.06*e,.0,.30*e),jaw=.05+.45*g*(1-.6*e),senyum=-.2,naik=.3+1.3*g,cemas=.2+.7*g,lid=-.7*g+.2*e,**{**BW,'hand.L':P2(((.10,-.36+kn,1.34),(1,.4,-.6),(-.10,-.45,.88),(0,-.9,-.4)),((.22,-.26,1.42),(1,.4,-.6),(.05,-.15,1.),(-.2,-1,.1)),g),'curl.L':.85-.72*g});jinjing(h,R_);cam((1.55,4.10,1.50),(-.36,3.25,1.26),31,None)
    elif shot=='D2':
        h.o.location=(-.42,3.62,0);light('AREA',(.5,2.75,2.1),(-.4,3.6,1.45),15,.6,(1,.92,.80));ka=WK['N7k'];km_=WK['N7m']
        def upd(t):
            a=ez((t-ka+.05)/.16)-2*ez((t-ka-.42)/.18)+ez((t-km_+.22)/.16);p=ez((t-km_+.05)/.14);z=h.eyeC[0].z;y=.02*sn(t*30)*p*math.exp(-3*max(0,t-km_));diri(h,spine=(.0,0,.10*a),neck=(.0,0,.30*a),head=(-.02-.04*p,0,.55*a+y),look=(.20*a,0),jaw=.10+.65*p,senyum=-.3,naik=.7+.8*p,cemas=.5+.4*p,lid=-.35-.35*p,**{**BW,'hand.L':P2(((.27,-.06,.86),(.5,1,0),(0,-.1,-1),(-1,0,0)),((.27,-.30,1.20),(1,.5,-.6),(-.86,.40,.32),(.10,.60,-.80)),p),'curl.L':TJ});jinjing(h,R_);cam((-.30,2.50,1.50),(-.42,3.62,1.40),31,None)
    elif shot in('D3','D5','D6'):
        ML=MLT('R1') if shot=='D3' else MLT('K3') if shot=='D5' else (lambda t:0)
        if shot=='D3':
            MV.append(Gr['pintu']);[setattr(o,'visible_shadow',False) for o in h.o.children_recursive];h.o.location=(-.50,4.00,0);h.o.rotation_euler=(0,0,.10);light('AREA',(.5,4.5,2.2),(-.5,2.8,1.4),9,.7,(1,.90,.74))
            def upd(t):
                m=ML(t);k=ez((t-.12)/.45);Gr['pintu'].rotation_euler=(0,0,-1.6*k);u=ez((t-.25)/.6);I.o.location=(-.50,2.10+.62*u,0);I.o.rotation_euler=(0,0,pi+.12);n=hal(4,t,.7);q=ez((t-.75)/.15);jalan(I,5*u,.10*(1-u),spine=(.16,0,0),neck=(.06,0,0),head=(.02-.06*m,.10,.03*n),jaw=.04+.75*m,senyum=-.8,naik=.1+.7*q,cemas=.6,lid=.52-.25*q,**{'hand.L':((.25,-.03,.86),(.5,1,0)),'hand.R':((-.25,-.03,.86),(-.5,1,0))});diri(h,spine=(-.03,0,0),head=(-.02,0,-.10),**BW);jinjing(h,R_);cam((.36,5.05,1.58),(-.40,2.7,1.30),34,None)
        elif shot=='D5':
            h.o.location=(-.42,3.72,0);light('AREA',(.5,2.75,2.1),(-.4,3.7,1.45),15,.6,(1,.92,.80))
            def upd(t):m=ML(t);k=ez((t-.95)/.4);n=hal(1,t,1.);diri(h,spine=(.04,0,0),neck=(.03,0,0),head=(.03-.03*m,.14*ez(t/.3),.04*n),jaw=.08+.7*m,senyum=-.3+1.5*k,naik=1.1,cemas=.6*(1-k),lid=max(-.35*(1-k),kedip(.8,t)),**{**BW,'hand.L':((.22,-.34,1.33),(1,.4,-.7),(-.22,-.88,.42),(-.5,-.35,-.8)),'curl.L':TJ});jinjing(h,R_);cam((-.32,2.52,1.52),(-.42,3.7,1.38),33,None)
        else:
            h.o.location=(-.42,3.95,0);I.o.location=(-.42,3.02,0);I.o.rotation_euler=(0,0,pi);light('AREA',(1.6,4.0,2.2),(-.4,3.5,1.3),24,.9,(1,.88,.70));tl=WK['D6']
            def upd(t):
                g=ez((t-tl)/.22);s=abs(sn(t*11))*g;c=sn(t*5.5)*g;h.o.rotation_euler=(0,0,.35);I.o.rotation_euler=(0,0,pi-.35)
                L_=dict(senyum=1.7*g-.3,naik=.7,lid=(.72*g) if g>.3 else kedip(1.1,t),cemas=.5);tb(h,1+.012*s,1-.018*s);tb(I,1+.012*s,1-.018*s)
                diri(h,spine=(.02+.22*g*(.6+.4*s),0,.05*c),neck=(0,0,0),head=(.02-.20*g*(.5+.5*c),.06*c,0),jaw=.04+g*(.55+.35*s),**L_,**{**BW,'hand.L':P2(((.27,-.06,.86),(.5,1,0),(0,-.1,-1),(-1,0,0)),((.08,-.22,1.02),(1,.4,-.4),(-.9,-.1,.1),(-.1,1,0)),g),'curl.L':.3});jinjing(h,R_)
                diri(I,spine=(.02-.16*g,0,-.05*c),neck=(0,0,0),head=(.02-.18*g*(.6+.4*s),-.06*c,0),jaw=.04+g*(.60+.35*s),**L_,**{'hand.L':P2(((.27,-.06,.86),(.5,1,0),(0,-.1,-1),(-1,0,0)),((.07,-.23,1.05),(1,.4,-.4),(-.9,-.1,.1),(-.1,1,0)),g),'curl.L':.3,'hand.R':P2(DG,((-.10,-.42,1.22),(-1,.4,-.6),(.05,-.8,.5),(.8,-.1,-.4)),g),'curl.R':TJ if g>.4 else .4});cam((1.95,3.52,1.42),(-.42,3.48,1.16),31,None)
elif shot[0]=='E' or shot=='G1':
    N1['full']=1;rumahrio(jam=(16,30),pintu=1.4,isi=0);sampingan();h=kamu();r_=rio();k_=WOOD()
    if shot!='G1':
        bx,by=.62,3.0;box('bgk',(bx,by,.42),(1.75,.36,.05),k_,.01);[box('bgk',(bx+a,by+b,.20),(.05,.05,.40),k_,.006) for a in(-.78,.78) for b in(-.13,.13)];h.o.location=(bx-.36,by+.02,0);r_.o.location=(bx+.36,by+.02,0);R_=rantang();R_.location=(bx,by,.445+.300);b1=bakwan(4);b2=bakwan(7);MV.extend([b1,b2])
        for o in(h,r_):o.o.rotation_euler=(0,0,pi)
        MK=lambda o,t,f,g,**q:(lambda c,z:(diri(o,**dudukk(o,-.40,.44),**{**dict(spine=(.12,0,.02*c),neck=(.04,0,0),head=(.03,.03*c,0),jaw=.06+(.14*max(0,c))*(1-g)+.45*g,senyum=.5,naik=.4,lid=kedip(f,t)),**{'hand.R':(tuple(V((-.17,-.36,.90)).lerp(V((-.055,-.245,o.eyeC[0].z-.155+dudukk(o,-.40,.44)['root'][0][2])),g)),(-1,.4,-.7),(.42,-.35,.45),(.35,.75,-.35)),'curl.R':(.5,.55,.62,.7,.75),'hand.L':((.17,-.36,.66),(1,.3,.2),(-.1,-.9,-.2),(-.1,0,-1)),'curl.L':.25},**q})))(sn(t*13+f),0)
    if shot in('E1','E3','E4'):
        light('AREA',(.2,5.4,1.9),(.6,3.0,1.0),11,.9,(1,.90,.76))
        def upd(t):
            c=sn(t*13)
            if shot=='E1':
                g=lambda a:ez((t-a)/.2)*(1-ez((t-a-.35)/.25));MK(h,t,1.,g(.10),senyum=1.0,head=(.02,.05*c,-.12));MK(r_,t,2.,g(.80),senyum=1.0,head=(.02,.05*c,.12))
            elif shot=='E3':
                k=ez((t-.35)/.12);q=ez((t-1.1)/.5);MK(h,t if k<.5 else 0,1.,0,jaw=.10+.18*k,spine=(.12-.10*k,0,0),head=(.0-.04*k,.05*k,.22*k),look=(.18*k,0),naik=.4+1.1*k,cemas=.9*k,lid=-.5*k*(1-.4*q),senyum=.4-.4*k);MK(r_,t if k<.5 else 0,2.,0,jaw=.10+.12*k,spine=(.12-.10*k,0,0),head=(.0-.04*k,.05*k,.30*k),look=(.18*k,0),naik=.4+1.1*k,cemas=.9*k,lid=-.45*k,senyum=.4-.4*k)
            else:
                a=ez((t-.5)/.5);b_=ez((t-WK['N9']-.1)/.7);n=hal(2,t,.8);w=dict(naik=.7,cemas=.9-.3*b_,lid=max(.10,kedip(1.3,t)),jaw=.05+.10*b_,senyum=.1+1.1*a);MK(h,0,1.,0,spine=(.10,0,.06*b_),neck=(.04,0,-.05*a),head=(.05+.05*b_,.08*b_,-.42*a+.30*b_+.02*n),look=(-.12*a*(1-b_),0),**w);MK(r_,0,2.,0,spine=(.10,0,-.06*b_),neck=(.04,0,.05*a),head=(.05+.05*b_,-.08*b_,.42*a-.30*b_-.02*n),look=(.12*a*(1-b_),0),**{**w,'lid':max(.10,kedip(2.3,t))})
            up()
            for o,b in((h,b1),(r_,b2)):tempeltangan(o,b)
            if shot=='E1':cam((.62,5.55,1.22),(.62,3.0,.92),32,None)
            else:cam((.62,5.10,1.24),(.62,3.0,1.00),35,None)
    elif shot in('E2','E2b'):
        I=mamah();J=mamahrio();I.o.location=(-.72,7.30,-.04);I.o.rotation_euler=(0,0,pi/2+.30);J.o.location=(.02,7.30,-.04);J.o.rotation_euler=(0,0,-pi/2-.30);ML=MLT('M6') if shot=='E2' else MLT('L2');light('AREA',(-.3,9.4,2.6),(-.35,7.3,1.3),24,1.2,(1,.90,.76));TT=0 if shot=='E2' else 3
        def upd(t):
            m=ML(t);n=hal(2,t+TT,.9);A,B=(I,J) if shot=='E2' else (J,I);s1=1
            diri(A,spine=(.05,0,.03*n),neck=(.03,0,0),head=(.02-.04*m,.10,.05*n+.0),jaw=.06+.7*m,senyum=1.2,naik=.9,cemas=.35,lid=max(.14,kedip(1.2,t)),**{'hand.R':((-.05,-.22,1.10),(-1,.4,-.5),(.80,.05,.45),(.1,1,.0)),'curl.R':.2,'hand.L':((.24,-.30,1.12+.05*m),(1,.4,-.5),(-.1,-.75,.5),(-.3,-.1,1)),'curl.L':.25});diri(B,spine=(.05,0,0),neck=(.03,0,0),head=(.03+.05*sn(t*5),.10,0),jaw=.08,senyum=1.3,naik=.6,cemas=.2,lid=max(.12,kedip(2.2,t)),**{'hand.R':((-.05,-.25,.98),(-1,.4,-.4),(.9,-.2,.1),(.1,1,.2)),'curl.R':.4,'hand.L':((.06,-.27,.96),(1,.4,-.4),(-.9,-.2,.1),(-.1,1,.2)),'curl.L':.4})
            MK(h,0,1.,0,head=(-.02,0,0),naik=1.);MK(r_,0,2.,0,head=(-.02,0,0),naik=1.);cam((-.34,9.55,1.42),(-.34,7.2,1.18),34,None)
    else:   # penutup
        I=mamah();J=mamahrio();light('AREA',(-.3,8.4,2.8),(-.3,5,1.2),50,1.6,(1,.92,.80))
        for o,x,y,a in((h,-.56,4.85,.05),(r_,-.04,4.85,-.05),(I,-.98,5.20,-.12),(J,.38,5.20,.12)):o.o.location=(x,y,0);o.o.rotation_euler=(0,0,pi+a)
        def upd(t):
            a=2*pi*t/(47/24*2);s=sn(a*3+1.57);n=cs(a);A=((-.34-.05*s,-.20,1.50),(-1,.2,-.5),(-.25*s,-.1,1),(.05,-1,0));q=dict(naik=.7,senyum=1.3)
            diri(h,spine=(.02,0,.03*n),head=(-.02,.06*n,.03*n),jaw=.35,lid=.05,**q,**{'hand.R':DG});diri(r_,spine=(.02,0,-.03*n),head=(-.02,-.06*n,0),jaw=.32,lid=.08,**q,**{'hand.R':A,'curl.R':.08});diri(I,spine=(.02,0,.03*n),head=(-.02,-.05*n,0),jaw=.20,lid=.06,**q,**{'hand.L':cermin(((-.32-.05*s,-.20,1.42),)+A[1:]),'curl.L':.08});diri(J,spine=(.02,0,-.03*n),head=(-.02,.05*n,0),jaw=.18,lid=.06,**q,**PING);cam((-.30,8.75,1.42),(-.30,5.0,1.02),31,None)
elif shot[0]=='F':
    N1['full']=1;G=rumah('sore',jam=(17,20),pintu=0. if shot=='F1' else 1.9);redup(.25);light('AREA',(.5,-1.3,2.2),(-.2,1.6,1.3),26,.9,(1,.92,.82))
    if shot in('F1','F3'):
        h=kamu();r_=rio() if shot=='F3' else None
        if shot=='F1':
            MV.append(G['pintu']);ML=MLT('K4')
            def upd(t):
                m=ML(t);k=out3(t/.30);G['pintu'].rotation_euler=(0,0,-1.9*k);u=ez((t-.10)/.8);w=u*7;s=sn(t*7);h.o.location=(-.46+.10*u,2.75-1.35*u,.012*abs(sn(w)));g=ez((t-.25)/.35);jalan(h,w,.16*(1-u),spine=(-.04,0,.04*s),head=(-.05-.04*m,.06*s,0),jaw=.30+.6*m,senyum=1.6,naik=1.2,lid=.0,cemas=.4,**{q:v for a,sg in(('.L',1),('.R',-1)) for q,v in(('hand'+a,((sg*(.27+.27*g),-.10-.18*g,.90+.36*g+.02*s),(sg,.4,-.6),(sg*.70,-.62,.30),(-sg*.35,-.8,.2))),('curl'+a,.12))});cam((-.12,-1.05,1.48),(-.36,1.6,1.20),33,None)
        else:
            ML=MLT('R2');h.o.location=(-.40,1.35,0);r_.o.location=(.30,1.38,0);bk_=bakwan(4);MV.append(bk_);tf=WK['F3']
            def upd(t):
                m=ML(t);k=ez((t-tf+.10)/.35);c=sn(t*14)*(t<WK['R2']-.15);q=ez((t-tf-.05)/.15);f=1-ez(t/.4);sg=lambda s:((s*(.27+.20*f),-.10-.12*f,.88+.32*f),(s,.4,-.4),(s*.4*f,-.4,-.8+.9*f),(-s*.5,-.6,0));diri(h,spine=(-.02,0,.10*k),neck=(0,0,.20*k),head=(-.02,.04*k,.62*k),look=(.16*k,0),jaw=.35*f+.06+.16*k,senyum=1.4*f-.2,naik=.6+.8*k,cemas=.6,lid=-.35*k,**{'hand.L':sg(1),'hand.R':sg(-1),'curl.L':.2,'curl.R':.2})
                z=r_.eyeC[0].z;diri(r_,spine=(.02,0,0),neck=(.02,0,0),head=(.02,.05*c,-.06),jaw=.05+.14*max(0,c)+.6*m,senyum=.4,naik=.9,cemas=.6,lid=max(-.15,kedip(1.6,t)),**{'hand.R':((-.13,-.31,1.22),(-1,.4,-.7),(.42,-.35,.45),(.35,.75,-.35)),'curl.R':(.5,.55,.62,.7,.75),'hand.L':((.26,-.05,.86),(.5,1,0))});tempeltangan(r_,bk_);cam((-.04,-.95,1.48),(-.04,1.35,1.16),33,None)
    else:
        I=mamah();ML=MLT('M7') if shot=='F2' else (lambda t:0)
        if shot=='F2':
            q0=WK['M7']+(DU('F2')-.3)*.33;I.o.location=(.05,.95,0)
            def upd(t):
                m=ML(t);k=ez((t-q0)/.22);j=sn(t*24)*.02*m;y=ez(t/.2);I.o.rotation_euler=(0,0,-.05);diri(I,spine=(.10-.05*m,0,.06*k),neck=(.03,0,0),head=(.0-.06*m,.10*y,.06+j),jaw=.08+1.05*m,**MRH,**{**PINGR,'hand.L':P2(((.25,-.02,.98),(1,.35,-.1),(-.75,-.5,-.35),(-.2,-.2,-1)),((.36,-.36,1.36),(1,.4,-.6),(.72,-.45,.40),(-.4,-.1,-1)),k),'curl.L':TJ if k>.4 else .35});cam((.12,-1.02,1.50),(.17,.95,1.24),35,None)
        else:
            I.o.location=(.05,.95,0)
            def upd(t):
                k=ez((t-.55)/.35);w=(sn(t*38)>.1)*(t>.25)*(t<.75);diri(I,spine=(.02,0,0),neck=(.02,0,0),head=(-.02,.10*k,.02),jaw=.30-.10*k,senyum=-.3+1.8*k,naik=1.4-.4*k,cemas=.2+.5*k,lid=-.55*(1-k)+.45*w*.6+.10*k,look=(.16*sn(t*7)*(1-k),0),**{**PINGR,'hand.L':((.36,-.36,1.36),(1,.4,-.6),(.72,-.45,.40),(-.4,-.1,-1)),'curl.L':(.5,.03+.35*k,.9,.95,.95)});cam((.04,-.42,1.50),(.10,.95,1.35),42,None)
elif shot in('LMB','LMK'):
    N1['full']=1;box('lt',(0,0,-.05),(9,9,.1),mat('abu1',(.45,.47,.50),.9),0);box('bk',(0,2,2),(9,.1,5),mat('abu1',(.45,.47,.50),.9),0);dunia((.8,.85,.95),.5);light('AREA',(-1.6,-2.6,2.6),(0,0,1.2),120,1.2,(1,.93,.84));light('AREA',(2.2,-1.6,1.8),(0,0,1.2),40,1.2,(.8,.9,1));light('AREA',(0,1.6,2.6),(0,0,1.4),50,1,(1,.9,.8))
    L_=[kamu(),mamah(),rio(),mamahrio()]
    for i,h in enumerate(L_):h.o.location=(-1.2+.8*i,0,0)
    def upd(t):
        for i,h in enumerate(L_):diri(h,head=(0,.1*sn(i),0),jaw=.05+.5*(i==1),naik=.3+.8*(i==1),senyum=.4)
        if shot=='LMB':cam((0,-6.2,1.15),(0,0,.86),36,None)
        else:cam(((-.8,.8)[t>0],-1.95,1.52),((-.8,.8)[t>0],0,1.46),36,None)
elif shot[:2]=='KP':   # wajah dari dekat
    N1['full']=1;box('bk',(0,2,2),(9,.1,5),mat('abu1',(.45,.47,.50),.9),0);dunia((.8,.85,.95),.5);light('AREA',(-1.6,-2.6,2.6),(0,0,1.2),120,1.2,(1,.93,.84));light('AREA',(2.2,-1.6,1.8),(0,0,1.2),40,1.2,(.8,.9,1));light('AREA',(0,1.6,2.6),(0,0,1.4),50,1,(1,.9,.8));h=dict(M=mamah,R=rio,L=mamahrio,K=kamu)[shot[2]]()
    def upd(t):
        i=round(t);diri(h,**[dict(jaw=.05,senyum=.5),dict(jaw=.95,naik=1.2,cemas=-.9,lid=-.4),dict(jaw=.05,naik=.2,lid=.4,cemas=-.8,senyum=-.6)][i]);h.o.rotation_euler=(0,0,[0,.5,-.6][i]);z=h.eyeC[0].z;cam((0,-1.05,z+.02),(0,0,z-.02),50,None)
elif shot[:2]=='TS':   # cek tempat
    N1['full']=1
    if shot=='TS1':kam(kursi=1);h=kamu();tidurkan(h);cam((.55,-1.55,1.75),(-.55,.95,.80),27,None)
    if shot=='TS2':rumah('sore',jam=(8,0),pintu=0);pagi();h=mamah();h.o.location=(.3,.9,0);cam((.1,-1.9,1.5),(0,1.2,1.15),28,None)
    if shot=='TS3':rumahrio();sampingan();h=kamu();h.o.location=(-.5,3.9,0);cam((-.2,7.6,1.5),(-.3,3,1.25),28,None)
    if shot=='TS4':rumahrio();sampingan();h=kamu();h.o.location=(-.5,3.9,0);cam((2.3,3.7,1.5),(-.6,3.55,1.25),28,None)
    if shot=='TS5':G=ruangmakan();h=kamu();x,y=G['MJ'];h.o.location=(x,y+.62,0);G['kursi'](x,y+.62,0);cam((x,-1.1,1.55),(x,1.2,1.05),30,None)
    if shot=='TS6':rumahrio();sampingan();h=rio();h.o.location=(-.4,5.0,0);h.o.rotation_euler=(0,0,pi);cam((-1.6,8.6,2.6),(-.3,4.8,.9),30,None)
    def upd(t):diri(h)

elif shot=='XFT':   # foto keluarga di dinding (Rio ikut difoto di tengah)
    N1['full']=1;S.render.resolution_x=1040;S.render.resolution_y=744;box('ltr',(0,.6,1.5),(6,.05,4),mat('ltr',(.20,.36,.50),.9),0);light('AREA',(-1.2,-2.4,2.6),(0,0,1.2),90,1.2,(1,.96,.9));light('AREA',(1.4,-2.2,1.6),(0,0,1.2),40,1.2,(.9,.95,1));h=kamu();I=mamah();r_=rio();I.o.location=(.52,.08,0);r_.o.location=(-.02,-.10,0);h.o.location=(-.62,.12,0)
    def upd(t):diri(I,spine=(0,0,-.1),head=(0,.10,-.12),senyum=1.3,jaw=.12,naik=.4);diri(r_,head=(-.03,0,0),senyum=1.5,jaw=.25,naik=.6);diri(h,head=(.05,-.12,.35),senyum=-.9,cemas=-.7,lid=.35,look=(.12,0));cam((0,-3.1,1.40),(0,0,1.30),58,None)
elif shot=='XTN':   # gambar thumbnail
    N1['full']=1;rumah('sore',jam=(8,0),pintu=0);pagi();redup(.3);[setattr(q,'hide_render',True) for o in list(S.objects) if o.name[:2]=='jb' for q in o.parent.children_recursive];h=kamu();I=mamah();r_=rio();h.o.location=(-.02,.28,-.20);I.o.location=(-.33,.86,.14);I.o.rotation_euler=(0,0,.25);r_.o.location=(.38,.92,.02);r_.o.rotation_euler=(0,0,-.12);light('AREA',(.4,-1.5,2.2),(0,.6,1.4),46,.8,(1,.95,.88));light('AREA',(1.1,.2,2.5),(.44,.92,1.5),22,.3,(1,.92,.62))
    def upd(t):
        diri(I,spine=(.10,0,.05),neck=(.03,0,0),head=(-.06,.08,-.02),jaw=1.05,naik=1.1,cemas=-1.2,lid=-.5,**{**PINGR,'hand.L':((.33,-.30,1.50),(1,.4,-.6),(.92,-.20,.10),(-.1,-.1,-1)),'curl.L':TJ})
        diri(h,spine=(.02,0,0),neck=(.02,0,0),head=(.02,-.10,.0),jaw=.35,senyum=-1.0,naik=1.5,cemas=1.2,lid=-.65,look=(.10,.10),**{'hand.L':((.10,-.20,1.46),(1,.4,-.4),(-.12,.10,1.),(-.9,.3,0)),'hand.R':((-.10,-.20,1.46),(-1,.4,-.4),(.12,.10,1.),(.9,.3,0)),'curl.L':.12,'curl.R':.12} if 0 else {})
        diri(r_,spine=(-.05,0,.05),neck=(0,0,0),head=(-.08,.12,-.06),senyum=.75,jaw=.04,naik=.9,lid=.08,**PING,**{'hand.R':DG});cam((.02,-1.30,1.50),(.02,.6,1.50),46,None)
