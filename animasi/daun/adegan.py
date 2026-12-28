CEPAT.update({'S01':[(0,99)],'S02':[(0,99)],'S06':[(0,99)],'S15':[(0,99)],'S26':[(0,99)],'S35':[(0,99)],'S36':[(0,99)],'S37':[(0,99)],'S41':[(0,99)],'S42':[(0,99)],'S43':[(0,99)],'S44':[(0,99)],'S45':[(0,40)],'S47':[(0,99)],'S57':[(0,99)],'S58':[(0,99)],'S63':[(0,99)],'S66':[(0,99)],'S68':[(0,99)],'S69':[(0,99)],'S72':[(0,99)],'S75':[(0,99)],'S78':[(0,99)],'S79':[(0,40)]})
exec(compile(open(RD+'adegan_tes.py').read(),'tes','exec')) if shot[0]=='T' else None
u_=lambda t:min(1,t/DU)
if shot=='S01':   # kampung hidup, kamu lari ke kamera
    K=panggung(orang=46);h=kamu();b=bocil('bocil');b2=bocil('b2',(.95,.30,.55),(.2,.2,.45),1);w1=warga(1);w2=warga(2);GR=gerobak(None,(2.5,3.0,.08),-pi/2+.2);warung((-4.9,1.0,.05),pi/2,'ES NEKTAR',None,0);J=jemuran((4.4,7.5,3.1),(4.6,1.0,3.1),6);lm((1.6,-3.5,3),(0,0,1.2),60,1.6)
    def upd(t):
        K['W'](t);J(t);y=1.3-3.4*t;w=t*15;taruh_(h,.05,y,0,.08);lari2(h,w,jaw=.75,senyum=.9,naik=1.,cemas=0,lid=-.2);taruh_(b,1.0,y+1.3,.1,.08);lari2(b,w+1,jaw=.8,senyum=.8,cemas=0);taruh_(b2,-1.0,y+1.8,-.1,.08);lari2(b2,w+2.2,jaw=.7,senyum=.9,cemas=0);taruh_(w1,2.3,-.6,-1.2,.08);aksi(w1,'dadah',t);taruh_(w2,-2.5,3.2,1.0,.08);aksi(w2,'dadah',t,2);cam((-.45+.3*t,y-2.75,.80+.30*t),(0,y,1.02),24,None)
elif shot=='S02':   # mundur jauh: ternyata kota di dalam perangkap
    K=panggung(b=.80,D_=900,maks=.42,orang=90);tangkai();dataran();awan(22,(-420,420),(-200,600),(-160,-40))
    def upd(t):
        K['W'](t);u=ez(t/1.75)**1.05;a=V((-1,-30,3.2));b=V((120,-285,150));v=min(1,u);p=a.lerp(b,v**2.0);p.z+=26*sn(pi*v)*v;cam(p+V((8*max(0,t-1.7),0,0)),V((0,0,4)).lerp(V((0,4,-6)),v),lp(24,33,v),None)
elif shot=='S03':   # dari bawah: batang raksasa, tua
    K=panggung(b=.80,D_=900,maks=.42,orang=0,rumah=0,pagar_=0);tangkai();dataran();A=awan(26,(-260,260),(-140,300),(-200,-40),(12,26),7)
    def upd(t):
        u=ez(t/DU*.9+.05)
        for i,o in enumerate(A):o.location.x+=.02
        cam((lp(95,-70,u),-170+20*u,lp(-226,-120,u)),(0,0,lp(-60,-14,u)),lp(20,25,u),None)
elif shot in('S04','S05'):   # banjir besar, orang manjat batang
    N1['full']=1;langit((.10,.24,.42),(.40,.55,.62),(.80,.72,.58),1.1,(2,-6,1.6),3.6,(1,.86,.70));kabut(420,.7);m=mat('banjir',(.10,.40,.44),.10,coat=.8);N,L=node(m);tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=.22;n.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],n.inputs['Vector']);bb=N.new('ShaderNodeBump');bb.inputs['Strength'].default_value=.9;bb.inputs['Distance'].default_value=1.4;L.new(n.outputs[0],bb.inputs['Height']);L.new(bb.outputs[0],bsdf(m).inputs['Normal']);box('air',(0,200,-1),(1600,1600,2),m,0);awan(14,(-260,260),(100,420),(60,130),(30,60),3,(.55,.60,.66))
    if shot=='S04':
        T=emp((0,120,150));perangkap(T,b0=.8,kunci=0,NY=40,NU=12);tangkai(T,-190);R0=[rumah_(i,(x,y,-2.7),rz) for i,(x,y,rz) in enumerate(((5.5,14,.6),(-9,26,-.4),(11,34,.2),(-4,48,.9),(-16,46,.1)))];RK=Rakit();ky=mat('rkt',(.62,.36,.14),.8);[RK.tabung((-.8+.32*i,0,.05),.17,3.4,ky,N=12,rot=(pi/2,0,0)) for i in range(6)];rk=RK.jadi('rakit');h=[warga(0),warga(2),bocil('b2',(.95,.30,.55),(.2,.2,.45),1)];E_=mat('pcg',(.9,.95,1),.3);lm((3,0,5),(0,4,1),160,3)
        def upd(t):
            n.inputs['W'].default_value=t*.9
            for i,o in enumerate(R0):o.location.z=-2.7+.35*sn(t*3+i*1.7);o.rotation_euler=(.10*sn(t*2.6+i),.13*sn(t*2.1+i*2),o.rotation_euler.z)
            z=.12*sn(t*4);rk.location=(-.6,4.4-1.1*t,.10+z);rk.rotation_euler=(.06*sn(t*4+1),.08*sn(t*3.3),.25)
            for i,(q,x,y) in enumerate(zip(h,(-.45,.45,.0),(.6,.3,-.8))):taruh_(q,-.6+x,4.4-1.1*t+y,.2,.30+z);aksi(q,'dadah' if i else 'takut',t,i*2,senyum=-.6,cemas=1.3,jaw=.8)
            cam((1.1-.3*t,-1.3,1.25+.15*sn(t*3)),(-.4,8,lp(1.7,5.5,ez(t/1.8))),22,None)
    else:
        kl=tangkai(None,-120);[setattr(o,'location',(0,0,58)) for o in bpy.data.objects if o.name.startswith(('tangkai','sulur'))];Pz=emp((0,0,63));perangkap(Pz,b0=.8,kunci=0,NY=40,NU=12);W=warga_mini(34,lambda i,r:(0,0,0),6,1.35);tl=mat('tmbg',(.75,.50,.20),.8);a=Rakit()
        def yb(z):u=max(0,min(1,(53-z)/115));r_=9+9*abs(u-.25)**1.1*1.6;r_=max(r_,26*(1-u*9)) if u<.11 else r_;return -20*sn(u*2.2)+60*u*u-r_*.82-1.0
        for i in range(48):z=-1+1.1*i;y0_,y1_=yb(z),yb(z+1.1);[a.tabung((x,(y0_+y1_)/2,z+.55),.13,math.hypot(1.1,y1_-y0_)*1.05,tl,N=7,rot=(-math.atan2(y1_-y0_,1.1),0,0)) for x in(-1.1,1.1)];a.tabung((0,y0_,z),.10,2.4,tl,N=7,rot=(0,pi/2,0))
        a.jadi('tangga')
        def upd(t):
            n.inputs['W'].default_value=t*.9
            for i,(o,p,f,v) in enumerate(W.L):z=(i*1.6+3.2*t)%50-1;s=sn(t*12+f);o.location=(.45*(-1)**i+.12*s,yb(z)-.35,z);o.rotation_euler=(-.10,.16*s,pi)
            if t<1.35:cam((5.0-.8*t,yb(12)-10.5,6+3*t),(0,yb(12),11.5+3.2*t),27,None)
            else:cam((22,-62,1.4),(0,-6,30+3*t),23,None)
elif shot=='S06':   # rumah bermunculan
    skip=lambda x,y:abs(y)<34 and abs(x)<20;K=panggung(orang=0,skip=skip);r=random.Random(4);RR=[];[RR.append((rumah_(r.randrange(8),(s*x,y,0),-s*pi/2),.10+.045*len(RR))) for y in(-12,-5.4,1.2,7.8) for s in(-1,1) for x in(8.2,)];[RR.append((rumah_(r.randrange(8),(s*15.5,y,0),-s*pi/2),.15+.04*len(RR))) for y in(-9,-2,5,12) for s in(-1,1)];h=[warga(1),bocil('b2',(.95,.30,.55),(.2,.2,.45),1),warga(3)];a=Rakit();a.tabung((0,0,2.2),.05,4.4,mat('tgb',(.95,.95,.9),.4),N=10);a.jadi('tgb',None,(0,-9.5,0));bd=[Rakit(),Rakit()];FL=ob('bndr',[V((x*.12,0,z)) for x in range(13) for z in(0,.5,1.0)],[(3*i+j,3*i+3+j,3*i+4+j,3*i+1+j) for i in range(12) for j in(0,1)],mat('bd1',(.95,.10,.10),.7));FL.data.materials.append(mat('bd2',(1,1,.97),.7));[setattr(p,'material_index',1-p.index%2) for p in FL.data.polygons];FL.location=(.05,-9.5,3.3);BP=Percik(26,(0,-9.5,.3),(0,0,4),1.6,.07,mat('kfti',(1,.75,.12),.5),6)
    def upd(t):
        for o,d in RR:k=pegas((t-d)*1.25);k=max(.001,k);o.scale=(k,k,k*(1+.25*math.exp(-5*max(0,t-d))*sn((t-d)*18)))
        FL.data.vertices.foreach_set('co',[c for x in range(13) for z in(0,.5,1.) for c in(x*.12,.10*sn(x*.7-t*13)*x/12,z)]);FL.data.update();BP(t-.2)
        for i,q in enumerate(h):taruh_(q,(-1.3,1.1,1.9)[i],(-10.2,-10.8,-8.6)[i],(.3,-.2,-.4)[i],.08);aksi(q,'sorak',t,i*1.3)
        cam((-.9+1.1*u_(t),-14.0-.5*t,1.1+.6*u_(t)),(.2,-7,2.3),26,None)
elif shot=='S07':   # nektar menetes
    K=panggung(orang=0,pagar_=0);nk=mat('nektar',(1.,.62,.03),.05,coat=1,emit=.35);a=Rakit();mk=mat('klj',(.98,.30,.38),.3,coat=.6);[a.putar((x,y,0),[(.9*s,0),(.7*s,.25*s),(.34*s,.7*s),(.30*s,1.1*s),(.55*s,1.5*s),(.50*s,1.75*s),(.1,1.85*s)],mk,26) for x,y,s in((0,0,1.),(1.9,1.4,.8),(-2.0,1.8,.9),(-1.2,3.6,.7),(1.0,3.9,.9))];a.jadi('kelenjar');TB=[sph('ttnk',(0,0,0),.5,nk) for _ in range(5)];Eb=ember(None,2.0);Eb.location=(0,-.85,0);TT=[sph('ttnk',(0,0,-9),.16,nk) for _ in range(3)];h=kamu();b=bocil();lm((2,-3,3),(0,0,1),70,1.5);ST=[sph('kil',(0,0,-9),.03,NS('nk_kl',(1,.95,.6),6)) for _ in range(10)]
    def upd(t):
        for o,(x,y,s),f in zip(TB,((0,0,1.),(1.9,1.4,.8),(-2.0,1.8,.9),(-1.2,3.6,.7),(1.0,3.9,.9)),range(5)):g=s*(1.15+.10*sn(t*6+f));o.location=(x,y-.05,1.95*s+.05*sn(t*6+f));o.scale=(g,g,g*(.9-.08*sn(t*6+f)))
        for i,o in enumerate(TT):u=(t*1.25+i/3)%1;k=ez(u/.45);o.location=(0,-.30-.55*k,1.80-.25*k-3.2*max(0,u-.45)**2) if u<.95 else (0,0,-9);o.scale=(1,1,1.5-.4*k)
        for i,o in enumerate(ST):q=(t*1.3+i*.37)%1;o.location=(1.1*sn(i*2.4),-.55-.3*(i%3),1.7+.55*cs(i*1.9));k=sn(pi*q);o.scale=(k,k,k*2)
        taruh_(h,-1.05,-.7,.55,0);aksi(h,'atas',t,spine=(.05,0,-.25),neck=(-.05,0,-.2),head=(-.10,0,-.3),senyum=1.,jaw=.5,cemas=0);taruh_(b,1.0,-.9,-.6,0);aksi(b,'sorak',t)
        if t<1.15:cam((.25,-3.1+.25*t,2.05-.1*t),(0,0,1.75),34,None)
        else:cam((.2-.2*t,-4.7,1.35),(0,-.4,1.05),29,None)
elif shot=='S08':   # manis banget
    K=panggung(orang=14);h=kamu();G=mangkok();G.scale=(.85,)*3;nk=mat('nektar',(1.,.62,.03),.05,coat=1,emit=.35);cyl('isi',(0,0,.064),.088,.008,nk,par=G);lm((.9,-1.6,2.2),(0,0,1.5),14,.9);ST=[sph('kil',(0,0,-9),.014,NS('nk_kl',(1,.95,.6),6)) for _ in range(12)]
    def upd(t):
        g=ez((t-.22)/.22);taruh_(h,0,0,0,.08);s=sn(t*16)*g;aksi(h,'x',t,spine=(.0-.05*g,0,.05*s),head=(-.12+.02*g,.10*s,0),jaw=.10+.75*g,senyum=1.,naik=1.2*g+.3,lid=.62*(1-g)-.7*g,melotot=1+.12*g,besar=1+.05*g,**tg(h,((.10,-.30-.06*g,lp(1.38,1.12,g)),(-.55,-.6,.35),(-.6,.3,.7)),((-.10,-.30-.06*g,lp(1.38,1.12,g)),(.55,-.6,.35),(.6,.3,.7)),.35,.35));antara(h,G,(0,-.02,-.01));G.rotation_euler=(.9*(1-g),0,0)
        for i,o in enumerate(ST):a=i*.52;q=max(0,t-.3);k=max(0,sn(pi*min(1,q*2.2-(i%3)*.15)));o.location=(.40*cs(a),-.10,1.50*.98+.36*sn(a));o.scale=(k*1.2,k*1.2,k*2.2)
        cam((.05,-1.45+.35*ez(t/.9),1.52),(0,0,1.42),38,None)
elif shot=='S09':   # minum & es
    K=panggung(orang=20);W_=warung((0,1.7,.05),0,'ES NEKTAR',None,0);I=ibuk(1);h=kamu();b=bocil();b2=bocil('b2',(.95,.30,.55),(.2,.2,.45),1);nk=mat('nektar',(1.,.62,.03),.05,coat=1,emit=.35);ES=[]
    for i in range(3):a=Rakit();a.kotak((0,0,.10),(.10,.045,.17),nk);a.kotak((0,0,-.02),(.02,.012,.10),mat('stik',(.9,.75,.5),.8));ES.append(a.jadi('es',None,(0,0,0),.02))
    GL=[];[GL.append(cyl('gls',(x,1.08,1.33),.065,.20,nk,.08)) for x in(-.9,.9,1.2)];lm((1.5,-2.5,3),(0,.6,1.2),45,1.4)
    def upd(t):
        taruh_(I,.0,2.35,0,.25);aksi(I,'x',t,head=(0,.1*sn(t*6),0),senyum=.9,jaw=.3+.3*abs(sn(t*9)))
        for i,(q,x,y,r) in enumerate(((h,-.62,.25,.35),(b,.15,.05,0.),(b2,.85,.35,-.4))):
            taruh_(q,x,y,r,.08);j=abs(sn(t*7+i));gg=ez((t-.15*i)/.25);aksi(q,'x',t,i,root=((0,0,.05*j),(0,0,0)),head=(-.05,.12*sn(t*8+i),0),senyum=1.,jaw=.55*(.5+.5*sn(t*14+i)),naik=.9,lid=.3 if sn(t*5+i)>.3 else -.2,**tg(q,None,((-.15,-.33,1.02+.17*gg),(.3,-.35,.9),(.8,.4,0)),.3,.75));di_tangan(q,ES[i],'.R',(.02,-.03,.02));ES[i].rotation_euler=(.25,.1*sn(t*9),0)
        c=ez((t-.80)/.12)
        if t<.86:cam((-1.1+.5*t,-2.2,1.32),(.1,.5,1.12),27,None)
        else:cam((-.45+.2*t,-1.55,1.28),(-.50,.25,1.28),31,None)
elif shot=='S10':   # bayar utang pakai nektar
    K=panggung(orang=20);warung((0,1.5,.05),0,'WARUNG BU RT',None,2);I=ibuk(0);w=warga(4);TP=mat('kca',(.85,.97,1),.05,coat=1);bsdf(TP).inputs['Alpha'].default_value=.25;e=emp();nk=mat('nektar',(1.,.62,.03),.05,coat=1,emit=.35);cyl('tpl',(0,0,.13),.105,.24,nk,par=e);cyl('tpk',(0,0,.14),.115,.28,TP,par=e);cyl('tpt',(0,0,.30),.10,.05,mat('ttp',(.95,.2,.15),.4),par=e);kt=box('nota',(0,0,0),(.34,.012,.46),mat('nota',(1,.98,.88),.8),.004);teks('UTANG',(0,-.012,.14),.085,mat('ntt',(.8,.05,.05),.6),(pi/2,0,0),kt);[box('grn',(0,-.009,.04-.05*i),(.24,.004,.010),mat('ntg',(.25,.25,.35),.6),0,par=kt) for i in range(5)];LS=teks('LUNAS',(0,-.03,-.02),.125,mat('lns',(.02,.62,.20),.5,emit=.3),(pi/2,.35,0),kt);lm((1.5,-2.5,3),(0,.4,1.2),45,1.4)
    def upd(t):
        g=ez((t-.10)/.40);z=ez((t-.62)/.10);taruh_(I,.42,.62-.0,-.35,.08);aksi(I,'x',t,spine=(-.03,0,0),head=(-.05,.12*sn(t*7)*z,0),senyum=1.*z,naik=.3+.8*z,jaw=.15+.6*z,**tg(I,None,((-.24,-.36,1.24+.05*z),(.1,-.2,1),(-.1,-1,.0)),.3,.6));di_tangan(I,kt,'.R',(-.02,-.05,.16));kt.rotation_euler=(0,.06*sn(t*8),-.15);LS.scale=(max(.001,z*(1+1.4*(1-z))),)*3
        taruh_(w,-.75,.35,.55,.08);aksi(w,'x',t,2,spine=(.12*g,0,-.1),head=(.05,.10*sn(t*6),-.2),senyum=1.,jaw=.35,**tg(w,((.13,-.32-.12*g,1.14),(-.4,-.8,.1),(-.7,.0,.7)),((-.13,-.32-.12*g,1.14),(.4,-.8,.1),(.7,.0,.7)),.3,.3));antara(w,e,(0,-.03,-.10));cam((-.14+.06*t,-2.15+.22*ez((t-.55)/.3),1.45),(-.14+.08*z,.4,1.25),27,None)
elif shot=='S11':   # bahaya: bulu pemicu
    K=panggung(orang=0);x,y=BLX[0];PP=box('ppn',(x+1.2,y-2.6,1.25),(1.7,.08,.95),mat('ppn',(1,.80,.10),.5),.02);teks('JANGAN',(0,-.05,.20),.30,mat('ppt2',(.80,.04,.04),.5),(pi/2,0,0),PP);teks('DISENGGOL!',(0,-.05,-.16),.235,mat('ppt2',(1,1,1)),(pi/2,0,0),PP);cyl('tpn',(x+1.2,y-2.55,.4),.05,.9,mat('ppn',(1,1,1)));o,g=K['B'][0]
    def upd(t):g(.05*sn(t*2.5));u=ez(t/DU);kejar(t,(0,(x+1.0,y-6.0,1.0),(x+1.0,y-2.6,1.2),26),(.65,(x+.9,y-6.0,1.0),(x+.9,y-2,1.6),25),(DU,(x+1.4,y-5.3,.7),(x,y,8.2),20))
elif shot=='S12':   # kamu nunjuk bulu
    K=panggung(orang=10);x,y=BLX[0];h=kamu();b=bocil();lm((x+4,y-7,3),(x+1.8,y-4,1.2),50,1.4);o,g=K['B'][0]
    def upd(t):
        g(.06*sn(t*3));k=ez((t-.05)/.22);taruh_(h,x+2.0,y-4.3,.25,0);aksi(h,'x',t,spine=(0,0,.5*k),neck=(0,0,-.2*k),head=(-.05,.08,-.35*k),jaw=.45+.25*sn(t*15),naik=1.1,cemas=.5,senyum=.1,lid=-.3,**tg(h,None,((-.38*k-.1,-.16,lp(1.0,1.62,k)),(-.45,.45,.75),(.3,-.9,.2)),.3,(.5,.03,.95,.98,.98)));taruh_(b,x+.95,y-3.7,.4,0);aksi(b,'atas',t);cam((x+1.75+.2*t,y-7.0,.75),(x+1.15,y-3.5,2.1),25,None)
elif shot in('S13','S14'):   # kucing nyenggol sekali / dua kali
    K=panggung(orang=0,pagar_=0);x,y=BLX[1];o,g=K['B'][1];c,cg=kucing();hs=hansip();lm((x-3,y-4,3),(x,y,1),60,1.5);T0=q_(22.55) if shot=='S13' else q_(24.62)
    def upd(t):
        v=t-T0;a=(.55*math.exp(-1.6*v)*sn(v*9) if v>0 else 0);g(a+.03*sn(t*3),(1,.2));u=ez(t/max(.2,T0));cg(t,.0)
        if shot=='S13':c.location=(x-2.3+1.35*u-(.35*ez((v-.15)/.3)),y-.9,.0+.10*abs(sn(t*13))*(u<1));c.rotation_euler=(0,0,pi/2+.35);c.scale=(1.9,)*3;p=((x-2.2,y-5.2,1.0),(x-.4,y,1.4+1.2*ez((v-.1)/.5)),24)
        else:
            c.location=(x+1.9-1.15*u+(1.2*max(0,v-.12)),y-1.0,.0+(.8*sn(min(pi,max(0,v)*7)))) ;c.rotation_euler=(0,0,-pi/2-.3);c.scale=(1.9,)*3;p=((x+1.7,y-5.0,.8),(x,y,1.5+1.6*ez((v-.1)/.5)),24)
        taruh_(hs,x+(2.2 if shot=='S13' else -2.0),y+1.2,(-.5 if shot=='S13' else .5),0);aksi(hs,'takut' if shot=='S14' or v>0 else 'x',t);cam(goncang(p[0],t,.05*math.exp(-3*v) if v>0 else 0),p[1],p[2],None)
elif shot=='S15':   # bayangan: daun nutup
    K=panggung(b=.8,D_=900,maks=.42,orang=0,kunci=1,pagar_=0);tangkai();dataran();awan(18,(-420,420),(-200,600),(-160,-40))
    def upd(t):k=ez((t-.12)/.42)**1.6;K['P']['buka'](.8*(1-k)-.03*sn((t-.55)*20)*math.exp(-6*max(0,t-.55))*(t>.55));cam(goncang((170,-215,95),t,1.6*math.exp(-5*(t-.5)) if t>.5 else 0),(0,0,8+14*k),34,None)
elif shot in('S16','S17','S18'):   # sekolah patung
    K=panggung(orang=0);bd=box('pt',(0,3.2,1.75),(3.6,.10,1.7),mat('ptl',(.04,.30,.20),.7),.02);box('ptb',(0,3.24,1.75),(3.85,.08,1.95),mat('wrk',(.62,.32,.12),.7),.03);kp=mat('kpr',(.98,.98,.92),.8,emit=.15);teks('PELAJARAN 1:',(0,-.06,.45),.26,kp,(pi/2,0,0),bd);teks('JADI PATUNG',(0,-.06,.02),.42,mat('kpr2',(1,.85,.25),.8,emit=.15),(pi/2,0,0),bd);teks('yang kedip = remedial',(0,-.06,-.42),.20,kp,(pi/2,0,0),bd)
    AN=[('b0',(.98,.62,.05),(.60,.05,.05),0),('b2',(.95,.30,.55),(.2,.2,.45),1),('b3',(.20,.70,.35),(.5,.3,.1),2),('b4',(.98,.35,.12),(.15,.35,.3),1)];S_=[bocil(n,c,d,i,['short02','short01','short03','short04'][j]) for j,(n,c,d,i) in enumerate(AN)];h=kamu();G=kakek() if shot!='S18' else None;lm((2,-3.5,3.4),(0,0,1),70,1.8)
    PS=[(-1.15,-.35,0,.2),(1.15,-.45,1,-.2),(-.62,.95,2,.1),(1.35,1.1,3,-.25)]
    def upd(t):
        for i,(q,(x,y,p,r)) in enumerate(zip(S_,PS)):taruh_(q,x,y,r,.0);aksi(q,'patung%d'%p,t,i)
        taruh_(h,.05,-.05,0,0)
        if shot=='S18':
            T0=q_(30.95);v=t-T0;bl=1-min(1,abs(v-.07)/.07) if 0<v<.14 else 0;bl=max(bl,1-min(1,abs(v-.30)/.07) if .23<v<.37 else 0);g=ez((v-.42)/.18);aksi(h,'patung1',t,0,lid=max(bl,-.75+.10*sn(t*60)*(v<0)) if g<=0 else -.6,jaw=.10+.75*g,head=(-.15+.12*g,.05*sn(t*55)*(v<0),.05),naik=1.2,cemas=1.4*g+.2,senyum=-.6*g,melotot=1.16);cam((.03,-1.35+.22*ez(t/.35)-.25*g,1.42),(0,0,1.42),36,None);return
        aksi(h,'patung1',t);s=sn(t*3.5);taruh_(G,lp(-2.0,1.9,t/2.2) if shot=='S16' else 1.2-1.6*t,2.2,0 if shot=='S16' else .4,0);jalan_(G,t*9,.18,senyum=-.2,naik=.2,cemas=-1.2,**tg(G,((.10,.10,1.0),(-.8,.3,-.3),(0,1,0),(1,.6,-.2)),((-.16,-.33,1.20),(.2,-.3,.9),(1,.2,0)),.5,(.5,.05,.9,.95,.95)))
        if shot=='S16':cam((-.6+.6*t,-3.45+.30*t,1.05),(0,.4,1.02),27,None)
        else:w=ez((t-.62)/.16);cam(V((-1.75,-2.3,1.05)).lerp(V((1.75,-2.35,.95)),w),V((-1.05,-.2,.92)).lerp(V((1.15,-.4,.90)),w),29,None)
elif shot=='S19':   # kakek: ada satu lagi yang dilarang
    K=panggung(orang=16);h=kakek();lm((1.2,-2.2,2.6),(0,0,1.5),24,1.);b=bocil();c=kamu()
    def upd(t):
        s=sn(t*13);k=ez(t/.2);taruh_(h,0,0,0,.08);aksi(h,'x',t,spine=(.10,0,.04*s),head=(.02,.06*s,.10*sn(t*4)),jaw=.25+.35*abs(sn(t*11)),cemas=-1.6,naik=.3,senyum=-.3,**tg(h,((.14,-.24,1.0),(-.5,-.6,.2),(0,0,-1)),((-.17+.09*s,-.42,1.34),(.25*s,-.25,1),(.2,-1,0)),.4,(.5,.03,.95,.98,.98)))
        taruh_(b,.75,.55,-.35,.08);aksi(b,'takut',t);taruh_(c,-.72,.55,.35,.08);aksi(c,'atas',t,head=(-.05,0,.2),neck=(0,0,.1));cam((.25-.25*t,-1.9+.35*ez(t/1.2),1.35),(0,0,1.36),33,None)
elif shot=='S20':   # SAMBAL!
    N1['full']=1;langit((.98,.70,.10),(1,.72,.12),(1,.60,.10),1.1,sun=3.2);box('dd',(0,1.6,1),(12,.1,12),NS('nk_dd',(1,.62,.06),.95),0);rr=[box('sr',(0,1.5,1),(.5,.04,9),NS('nk_sr',(1,.42,.05),.95),0,rot=(0,i*pi/6,0)) for i in range(6)];P_=panci(None,1.7);X=Rakit();X.putar((0,0,0),[(.74,-.05),(.86,-.05),(.86,.05),(.74,.05),(.74,-.05)],mat('lrg',(.85,.01,.02),.35,emit=.25),56,(pi/2,0,0),1,0);X.kotak((0,0,0),(1.52,.08,.12),mat('lrg',(1,1,1)),ry=.78);X=X.jadi('larang');lm((1,-3,3),(0,0,1),60,1.4)
    CB_=[sph('cbs',(0,0,0),.10,mat('cabe',(.95,.02,.02),.2,coat=.8),(.6,.6,2.4)) for _ in range(8)]
    def upd(t):
        k=max(.001,pegas((t-.18)*1.5));X.location=(0,-.72,.88);X.scale=(k,)*3;X.rotation_euler=(0,.05*sn(t*20),0);P_.location=(0,.1,.60+.05*abs(sn(t*14)));P_.rotation_euler=(.55,.05*sn(t*18),0);[setattr(o,'rotation_euler',(0,i*pi/6+t*.7,0)) for i,o in enumerate(rr)]
        for i,o in enumerate(CB_):a=i*pi/4+t*2;o.location=(1.10*cs(a),-.1,.85+1.35*sn(a));o.rotation_euler=(0,-a+t*5,0)
        cam(goncang((0,-4.9+.4*ez(t/.4),1.15),t,.02),(0,0,.88),36,None)
elif shot=='S21':   # kakek cerita ke anak-anak
    K=panggung(orang=20);h=kakek();S_=[bocil('b2',(.95,.30,.55),(.2,.2,.45),1),bocil('b3',(.20,.70,.35),(.5,.3,.1),2,'short03'),bocil()];c=kamu();lm((1.5,-3,3),(0,0,1),50,1.4);box('bgk',(0,.42,.27),(1.5,.45,.5),mat('wrk',(.62,.32,.12),.7),.02)
    def upd(t):
        s=sn(t*6);taruh_(h,0,.1,0,.08);aksi(h,'x',t,spine=(.10,.06*s,.12*s),head=(0,.10*s,.18*s),jaw=.2+.45*abs(sn(t*10)),naik=.9,cemas=.3,senyum=.3,**tg(h,((.36,-.28,1.30+.12*s),(.5,-.5,.7),(-.4,-.6,.5)),((-.36,-.28,1.30-.12*s),(-.5,-.5,.7),(.4,-.6,.5)),.15,.15))
        for i,(q,x,y,r) in enumerate(zip(S_+[c],(-.85,.80,.98,-.62),(-.35,-.25,-1.05,-1.10),(pi-.95,pi+1.0,pi+.3,pi-.35))):taruh_(q,x,y,r,.08-(.0 if i<3 else 0));aksi(q,'atas',t,i,neck=(-.05,0,0),head=(-.18,.08*sn(t*5+i),0))
        cam((.5-.5*t,-3.0+.2*t,1.75),(.05,-.1,1.12),26,None)
elif shot=='S22':   # setetes sambal: daun menggeliat
    K=panggung(orang=0,pagar_=0,rumah=1);sm=mat('sambal',(.98,.06,.01),.22,coat=.8,emit=.30,noise=.25,scale=14,bump=.6,bscale=18);x,y=6.2,-27.;gr=ob('gmbl',*ell((0,0,0),(1.6,1.6,.55),40,20),bpy.data.materials['daunlt']);gr.location=(x,y,-.1);d=sph('dsb',(x,y,3),.12,sm);sp=cyl('nd',(x,y,-9),.35,.03,sm);A=[ob('asp',*ell((0,0,0),(.22,.22,.22),12,8),mat('awan2',(1,.9,.85),1,emit=.3)) for _ in range(7)];h=kakek();b=bocil('b2',(.95,.30,.55),(.2,.2,.45),1);SD_=Rakit();SD_.putar((0,0,0),[(.02,0),(.05,.0),(.055,.02)],mat('stlg',(.8,.8,.84),.2,metal=.9),16);SD_.kotak((.17,0,.04),(.26,.02,.01),mat('stlg',(1,1,1)),ry=-.15);SD_=SD_.jadi('sdk');lm((x-2,y-3,3),(x,y,.5),50,1.4)
    def upd(t):
        T0=.42;v=t-T0;f=min(1,t/T0);d.location=(x,y,1.35-.90*f*f) if v<0 else (0,0,-9);k=math.exp(-1.2*v)*sn(v*26) if v>0 else 0;gr.scale=(1+.18*k,1+.18*k,1-.45*k+(.9*ez(v/.25) if v>0 else 0));gr.location=(x+.06*sn(t*70)*(v>0),y,-.1);sp.location=(x,y,.44+(.45*ez(v/.25) if v>0 else -9));sp.scale=(1+.2*k,1+.2*k,1);sp.scale.x*=min(1,.3+v*4) if v>0 else 1;sp.scale.y=sp.scale.x
        for i,o in enumerate(A):u=((v*1.3+i/7)%1) if v>.1 else 0;o.location=(x+.5*sn(i*2.3),y+.3*cs(i*1.7),.7+1.7*u);g=(.4+1.2*u)*(1-u)*2 if v>.1 else .001;o.scale=(g,g,g)
        SD_.location=(x+.05,y,1.42);SD_.rotation_euler=(0,-.7+.9*ez((t-.0)/.1) if 0 else .35,0);taruh_(h,x+.75,y+.62,-.55,0);aksi(h,'takut' if v>.1 else 'x',t,**({} if v>.1 else tg(h,None,((-.22,-.42,1.30),(-.3,-1,.0),(0,0,-1)),.3,.8)));taruh_(b,x-1.0,y+.9,.4,0);aksi(b,'takut' if v>.1 else 'atas',t)
        SD_.location=(x+.05,y,1.42) if v<.1 else (0,0,-9);cam(goncang((x-.9,y-3.1,1.15),t,.03*(v>0)),(x,y+.2,.95),28,None)
elif shot in('S23','S24'):   # abang bakso nyimpen panci sambal
    K=panggung(orang=16);G=gerobak(None,(-.95,.05,.08),0,gg=0);h=abangbakso();lm((1.6,-2.8,2.6),(0,0,1.4),40,1.2);P_=panci(None,.95);P_.location=(.35,-.62,.72);KN=ob('kain',*ell((0,0,0),(.36,.30,.24),32,18),mat('kainp',(.98,.75,.15),.9,sheen=.4));NY=light('POINT',(.35,-.75,1.25),(0,0,0),0,1,(1,.16,.03));NY.data.shadow_soft_size=.3
    if shot=='S24':G.location=(-1.9,.6,.08);G.rotation_euler=(0,0,.25);bx=box('kotk',(.0,-.60,.36),(1.15,.75,.60),mat('gbb',(.98,.36,.14),.4,coat=.5),.03);P_.location=(0,-.60,.67)
    def upd(t):
        if shot=='S23':
            a=.75*(ez((t-.12)/.12)-2*ez((t-.62)/.13)+1.9*ez((t-1.18)/.13));P_.location=(0,0,-9);KN.location=(0,0,-9);taruh_(h,.32,.0,0,.08);aksi(h,'x',t,spine=(.10,0,.25*a),neck=(0,0,.3*a),head=(.08,0,.6*a),look=(.25*a,0),jaw=.06,senyum=-.2,naik=.3,cemas=-.5,lid=.18,**tg(h,((.30,-.36,1.20),(-.4,-.8,0),(0,0,-1)),((-.16,-.34,1.12),(.7,-.5,.1),(0,0,-1)),.3,.2));cam((.35-.12*t,-2.35+.5*ez(t/1.6),1.50),(.22,.0,1.36),31,None)
        else:
            g=ez((t-.16)/.22);v=max(0,t-.2);KN.location=(0+.0*g,-.60,.86) if g<=0 else (.95*g*1.4,-.60-.4*g,.86+1.1*g);KN.rotation_euler=(0,2*g,0);NY.location=(0,-.75,1.20);NY.data.energy=(14+5*sn(t*22))*ez((t-.2)/.15);P_.rotation_euler=(0,0,.05*sn(t*30));taruh_(h,0,.10,0,.08);aksi(h,'x',t,spine=(.28,0,0),neck=(.05,0,0),head=(.12,.10*sn(t*7),0),jaw=.35*g,senyum=1.1*g,naik=1.3*g,cemas=-1.2,lid=.12,look=(0,-.12),**tg(h,((.30,-.40,.98+.30*g),(-.2,-.7,.5),(-.5,-.4,0)),((-.30,-.40,.98+.30*g),(.2,-.7,.5),(.5,-.4,0)),.3,.3));cam((.05,-2.05+.35*ez((t-.2)/.7),1.72),(0,-.25,1.02),33,None)

elif shot=='S25':   # bocil main bola
    K=panggung(orang=26);b=bocil();Q=bola_(.12);b2=bocil('b2',(.95,.30,.55),(.2,.2,.45),1);w=ibuk(1);lm((1.5,-3,3),(0,0,1),50,1.4)
    def upd(t):
        K['W'](t);p=(t/.62)%1;k=int(t/.62);v=max(0,t-q_(42.7));z=.36+1.15*4*p*(1-p)*.26;taruh_(b,0,0,.1*sn(t*3),.08);s=sn(pi*max(0,1-abs(p*2-0)*2.4)) if p<.5 else sn(pi*max(0,1-(1-p)*4.8));s=max(0,1-min(p,1-p)*4)
        L=(k+(p>.5))%2;ft=(.12,-.36*s,.36*s);nt=(-.13,.03,0);f=dict(kaki(b,ft if L else (.12,.03,0),(-.12,-.36*s,.36*s) if not L else nt,(-.5*s*L,0,0),(-.5*s*(1-L),0,0)));aksi(b,'x',t,root=((0,0,-.02+.02*s),(0,0,0)),spine=(.10,0,.1*sn(t*5)),head=(.12-.35*4*p*(1-p),.08*sn(t*5),0),jaw=.45,senyum=1.,naik=.9,**tg(b,((.42,-.08,1.12+.12*s),(.8,-.2,.3),(0,0,-1)),((-.42,-.08,1.12-.05*s),(-.8,-.2,.3),(0,0,-1)),.2,.2),**f)
        Q.location=(.12*(1 if L else -1)*(1-abs(1-2*p))+.03,-.42,z+.08);Q.rotation_euler=(t*9,t*3,0);taruh_(b2,-1.1,1.1,.4,.08);aksi(b2,'sorak',t);taruh_(w,1.5,2.2,-.4,.08);aksi(w,'dadah',t);cam((.75-.35*t,-2.75,.75),(0,0,.95),28,None)
elif shot=='S26':   # DUK kena bulu
    K=panggung(orang=0,pagar_=0);bx,by=BLX[0];Q=bola_(.17);b=bocil();o,g=K['B'][0];lm((bx+4,by-6,3),(bx+1,by-2,1),60,1.5)
    def upd(t):
        T0=q_(43.56);v=t-T0;u=ez(t/T0) if t<T0 else 1;p0=V((bx+3.0,by-4.0,.3));p1=V((bx+.55,by-.55,2.3))
        Q.location=p0.lerp(p1,min(1,max(0,(t-.12)/(T0-.12)))**1.0)+V((0,0,1.4*sn(pi*min(1,max(0,(t-.12)/(T0-.12)))))) if v<0 else p1+V((1.9*v,-2.2*v,2.0*v-4.9*v*v)) if 2.3+2*v-4.9*v*v>.17 else V((p1.x+1.9*v,p1.y-2.2*v,.17+.35*abs(sn((v-.95)*7))*math.exp(-1.5*(v-.95))));Q.rotation_euler=(t*14,t*5,0);g(.62*math.exp(-1.4*v)*sn(v*10) if v>0 else .03*sn(t*3),(-.7,.7))
        taruh_(b,p0.x+.35,p0.y-.25,-.9+pi,0);k=ez((t-.05)/.12)*(1-ez((t-.35)/.2));aksi(b,'takut' if v>.25 else 'x',t,**({} if v>.25 else dict(spine=(-.1*k,0,0),jaw=.8,naik=1.1,**kaki(b,(.1,0,0),(-.1,-.45*k,.40*k),(0,0,0),(-.6*k,0,0)))))
        if t<q_(43.98):cam(goncang((bx+4.6,by-6.6,1.1),t,.05*math.exp(-4*v)*(v>0)),(bx+1.3,by-1.8,1.6),25,None)
        else:taruh_(b,p0.x+.35,p0.y-.25,.05,0);cam((p0.x+.30,p0.y-1.75,1.12),(p0.x+.34,p0.y-.25,1.08),34,None)
elif shot=='S27':   # sirine
    K=panggung(orang=0);o,ny=sirine((0,-6,.08));KB['sun'].data.energy=2.6
    def upd(t):ny(t+.1);cam(goncang((.9-.3*t,-9.2+.5*ez(t/1.2),2.9),t,.02),(0,-6,4.75),33,None)
elif shot=='S28':   # semua jadi patung: orbit
    K=panggung(orang=0);H=[bocil('b2',(.95,.30,.55),(.2,.2,.45),1),warga(1),ibuk(0),kamu(),warga(2),kakek(),bocil('b3',(.20,.70,.35),(.5,.3,.1),2,'short03')];PP=[(-.75,-.75,0,.2),(.98,-.15,2,-.3),(-1.35,.65,3,.4),(.18,-.55,1,0),(1.75,1.35,4,-.4),(-.35,1.25,2,.1),(.75,1.0,0,-.2)];c,cg=kucing();c.location=(.95,-1.25,.08);c.rotation_euler=(-.55,0,-.5);DD=[sph('dbd',(0,0,0),.05,mat('bksm',(.62,.44,.32),.6)) for _ in range(5)];o,ny=sirine((3.1,3,.08));lm((1.5,-3.5,3),(0,0,1),60,1.6)
    def upd(t):
        ny(t);f=min(t,.20)
        for i,(h_,(x,y,p,r)) in enumerate(zip(H,PP)):taruh_(h_,x,y,r,.08);aksi(h_,'patung%d'%p,.2+.02*sn(t),i,lid=-.4)
        a=-.55+1.0*ez(t/DU);cam((3.5*sn(a),-3.5*cs(a),1.05),(.05,.1,.95),27,None)
elif shot in('S29','S30'):   # kuah luber
    K=panggung(orang=0);G=gerobak(None,(-1.45,.25,.08),0,gg=0);h=abangbakso();M_=mangkok();box('mj',(.10,-.52,.60),(1.5,.62,1.05),mat('gbb',(.98,.36,.14),.4,coat=.5),.03);box('mj2',(.10,-.52,1.115),(1.58,.68,.03),mat('gbk',(1,.95,.85),.6),.01);sd=cyl('sdk',(0,0,0),.012,.42,mat('stlg',(.80,.82,.84),.22,metal=.9));sm=sph('sdk2',(0,0,0),.075,mat('stlg',(1,1,1)),(1,1,.6));kb=mat('kuahb',(.90,.62,.28),.12,coat=1);AL=cyl('alir',(0,0,0),.014,1,kb);IS=cyl('isik',(0,0,0),.090,.012,kb);LB=[bub('lbr',[(.104,.080),(.111,.072),(.106,.050),(.088,.022),(.098,.004),(.125,0)],kb,None,40)];GN=ob('gnk',*ell((0,0,0),(1,1,.05),30,8),kb);lm((1.4,-2.8,2.5),(0,0,1.3),35,1.2);NN=[sph('tts',(0,0,-9),.018,kb) for _ in range(16)]
    def upd(t):
        T_=t if shot=='S29' else t+1.5;mg=(-.10,-.52,1.275);M_.location=mg;tk=V((-.09,-.51,1.62));taruh_(h,.44,.06,.0,.08);e_=.003*sn(t*50)
        aksi(h,'patung1',t,2,spine=(.12,0,-.1),neck=(0,0,0),head=(.02,.03,-.05),jaw=.10,senyum=-.2,naik=1.2,cemas=1.2,lid=-.65,look=((-.35+.70*ez((t-.45)/.1)-.35*ez((t-.95)/.1)) if shot=='S29' else -.05,-.05 if shot=='S29' else -.25*ez((t-.35)/.1)),melotot=1.08,root=((e_,0,0),(0,0,0)),**tg(h,((.20,-.44,1.20),(-.3,-.9,0),(-.8,0,.4)),((-.16,-.50,1.27),(.4,-.9,.0),(.3,0,-1)),.4,.75),**kaki(h,(.12,0,0),(-.12,.1,0)));di_tangan(h,sd,'.R',(-.0,-.02,.04));sd.location+=V((-.10,-.06,.0));sd.rotation_euler=(0,1.45,.35);sm.location=sd.location+V((-.19,-.07,-.03));tk=sm.location+V((-.05,-.02,-.05));M_.location=(tk.x,tk.y,1.13)
        z0=M_.location.z+.075;AL.location=(tk.x,tk.y,(tk.z+z0)/2);AL.scale=(1+.2*sn(t*40),1,max(.01,tk.z-z0));IS.location=(tk.x,tk.y,z0+.006+.004*sn(t*20));o_=ez((T_-.9)/.3)
        q=LB[0];q.location=(tk.x,tk.y,M_.location.z+.080*(1-o_)) if o_>.02 else (0,0,-9);q.scale=(1+.03*sn(t*13),1+.03*cs(t*11),max(.02,o_))
        GN.location=(tk.x,tk.y,1.133);w=max(.001,.30*ez((T_-1.0)/1.4));GN.scale=(w,min(.30,w),.18)
        for i,q in enumerate(NN):u=(t*2.2+i/16)%1;q.location=(tk.x-.12+.24*((i*.37)%1),-.87,1.10-.9*u*u) if T_>1.5 else (0,0,-9)
        if shot=='S29':cam((.30-.08*t,-2.05+.15*t,1.50),(.13,0,1.33),29,None)
        else:v=ez((t-.62)/.13);cam(V((tk.x+.12,-1.42,1.52)).lerp(V((.40,-1.30,1.50)),v),V((tk.x,-.45,1.17)).lerp(V((.42,0,1.48)),v),lp(33,33,v),None)
elif shot in('S31','S32'):   # hansip bisik-bisik
    K=panggung(orang=0);h=hansip();H=[warga(1),bocil('b2',(.95,.30,.55),(.2,.2,.45),1),ibuk(0)];lm((1.2,-2.4,2.4),(0,0,1.5),24,1.);c=kamu()
    def upd(t):
        for i,(q,x,y,r,p) in enumerate(zip(H+[c],(-1.0,.92,1.5,-.75),(1.1,.75,2.1,.55),(.2,-.2,-.3,.3),(2,0,3,1))):taruh_(q,x,y,r,.08);aksi(q,'patung%d'%p,t,i)
        bc=sum(max(0,1-abs(t-q_(z))/.09) for z in((51.0,51.2,51.45,51.65) if shot=='S31' else (52.2,52.4,53.1,53.55,54.0,54.15)));taruh_(h,0,-.15,0,.08);v=1 if shot=='S32' else 0;aksi(h,'x',t,root=((.003*sn(t*45),0,0),(0,0,0)),spine=(.05,0,.02),head=(.02,.0,.0),jaw=.05+.30*min(1,bc),senyum=-.35,naik=.8,cemas=.9,lid=-.35,look=((.55*sn(t*4.2),0) if shot=='S31' else (.6*(1 if (t*1.3)%1>.5 else -1),0)),melotot=1.05,**tg(h,((.14,-.20,1.0),(-.5,-.3,-.7),(-.6,.6,0)),((-.040,-.295,1.235),(.18,.10,1),(.95,.2,0)),.3,(.5,.03,.95,.98,.98)))
        if shot=='S31':cam((.55-.25*t,-2.0+.2*t,1.42),(0,0,1.40),33,None)
        elif t<q_(53.4):cam((-.05,-1.12+.08*t,1.50),(0,0,1.50),36,None)
        else:cam((.75,-1.55+.1*t,1.05),(-.02,0,1.40),27,None)
elif shot in('S33','S34'):   # bola masih gelinding
    K=panggung(orang=0,pagar_=0);bx,by=BLX[1];Q=bola_(.17);H=[warga(4),bocil('b3',(.20,.70,.35),(.5,.3,.1),2,'short03'),ibuk(1),warga(2)];lm((bx-3,by-4,3),(bx-2,by,1),60,1.5)
    def upd(t):
        x=bx-7.2+2.4*t if shot=='S33' else bx-3.1+1.6*t;y=by-.8;Q.location=(x,y,(.08 if abs(x)<3.6 else 0)+.17);Q.rotation_euler=(0,x/.17,0)
        for i,(q,a_,b_,p) in enumerate(zip(H,(-7.0,-5.6,-3.6,-1.9),(1.1,.9,1.2,1.5),(2,0,3,1))):taruh_(q,bx+a_,by+b_,0,.08 if bx+a_<3.6 else 0);dx=(x-(bx+a_));aksi(q,'patung%d'%p,t,i,look=(max(-.6,min(.6,dx*.5)),-.35))
        K['B'][1][1](.03*sn(t*3),(1,0))
        if shot=='S33':cam((x+.55,y-1.75,.38),(x+.05,y+.6,.72),22,None)
        else:cam((x-1.15,y-1.25,.45),(bx,by,2.3),21,None)
elif shot in('S35','S36','S37'):   # kamu lari, loncat gerobak, dapet!
    K=panggung(orang=0,pagar_=0);bx,by=BLX[1];h=kamu();Q=bola_(.17);G=gerobak(None,(0,by-.2,.08),pi/2);A_=abangbakso();H=[warga(1),ibuk(0)];lm((bx-4,by-5,3),(1,by,1),70,1.8);DB=[ob('dbu',*ell((0,0,0),(.2,.2,.2),12,8),mat('awan2',(1,.9,.75),1,emit=.25)) for _ in range(12)]
    def upd(t):
        [setattr(o,'location',(0,0,-9)) for o in DB]
        taruh_(A_,-.9,by+1.6,-.4,.08);aksi(A_,'patung4',t);taruh_(H[0],2.6,by+2.4,-.3,.08);aksi(H[0],'patung2',t);taruh_(H[1],-2.4,by+2.6,.3,.08);aksi(H[1],'patung3',t)
        if shot=='S35':
            x=-4.4+4.6*t;taruh_(h,x,by-.2,pi/2,.08);lari2(h,t*17,jaw=.6,senyum=-.3,naik=.9,cemas=-.9,lid=-.35);Q.location=(x+2.6+.3*t,by-.9,.25);A_.o.location.z=-9;G.location=(0,by-.2,.08) if 0 else (0,0,-20)
            for i in range(8):u=(t*2.4+i/8)%1;DB[i].location=(x-.35-1.3*u,by-.2+.2*sn(i*3),.18+.35*u);DB[i].scale=(max(.01,(1-u)*(.4+u)*1.5),)*3
            cam((x+2.1,by-1.5-.2*t,.85),(x-.05,by-.2,1.02),27,None)
        elif shot=='S36':
            u=min(1,t/1.0);x=-2.6+5.0*u;z=.08+max(0,sn(pi*min(1,max(0,(u-.08)/.84))))*2.75;j=sn(pi*min(1,max(0,(u-.05)/.9)));taruh_(h,x,by-.2,pi/2,z);aksi(h,'x',t,root=((0,0,0),(.25*j,0,0)),spine=(.10,0,0),head=(-.30,0,0),jaw=.85,senyum=.5,naik=1.2,lid=-.5,**tg(h,((.55,-.10,1.62),(.8,-.2,.6),(0,-.3,-1)),((-.55,-.10,1.62),(-.8,-.2,.6),(0,-.3,-1)),.1,.1),**kaki(h,(.12,-.62*j,.52*j),(-.12,.52*j,.50*j),(-.3*j,0,0),(1.0*j,0,0)));Q.location=(bx-1.5+.4*t,by-.6,.17);G.location=(0,by-.2,.08);G.rotation_euler=(0,0,.0);cam((x*.45+1.5,by-5.0,.55),(x*.55+.1,by-.2,1.95),24,None)
        else:
            T0=q_(59.42);s_=ez(t/T0);x=lp(bx-4.2,bx-1.55,s_);taruh_(h,x,by-.55,pi/2,.05);d=ez((t-T0)/.18);aksi(h,'x',t,root=((0,0,-.62),(1.18,0,0)),spine=(-.15,0,0),neck=(-.30,0,0),head=(-.62,.05*sn(t*20)*d,0),jaw=.25+.65*d,senyum=1.*d,naik=1.1,cemas=.6*(1-d),lid=-.4,**tg(h,((.13,-.62,1.75),(-.2,-.2,1),(-.9,0,0)),((-.13,-.62,1.75),(.2,-.2,1),(.9,0,0)),.25,.25),**kaki(h,(.13,.72,.16),(-.13,.80,.30),(1.3,0,0),(1.3,0,0)));G.location=(0,0,-30);A_.o.location.z=-9
            if t<T0:Q.location=(lp(bx-1.35,bx-.90,s_),by-.55,.17)
            else:antara(h,Q);Q.rotation_euler=(0,0,0)
            for i in range(10):u=(t*1.9+i/10)%1;DB[i].location=(x-1.0-.7*u,by-.6+.35*sn(i*3),.12+.35*u);DB[i].scale=(max(.01,(1-u)*(.5+u)*1.4*(1-.7*d)),)*3
            K['B'][1][1](.03*sn(t*3));cam((bx-.15,by-2.6,.55),(bx-1.0,by-.4,.62),25,None)
elif shot=='S38':   # semua lega
    K=panggung(orang=0);H=[kakek(),ibuk(0),hansip(),bocil('b2',(.95,.30,.55),(.2,.2,.45),1),warga(2),kamu()];lm((1.5,-3.5,3),(0,0,1),60,1.6)
    def upd(t):
        for i,(q,x,y,r) in enumerate(zip(H,(-1.05,.98,.30,-.62,1.5,-.12),(.5,.35,1.2,-.35,1.4,-.75),(.2,-.2,0,.15,-.3,.05))):taruh_(q,x,y,r,.08);aksi(q,'lega' if t<.62+.04*i else ('sorak' if i in(3,5,4) else 'dadah'),t,i)
        cam((.3-.3*t,-3.35+.25*t,1.45),(.05,.2,1.12),27,None)
elif shot=='S39':   # langit gelap: bayangan menyapu
    K=panggung(orang=0);H=[kamu(),bocil(),hansip(),ibuk(1)];ob('teduh',[(-90,-400,120),(90,-400,120),(90,-60,120),(-90,-60,120)],[(0,1,2,3)],mat('tdh',(.1,.1,.1),1));TD_=bpy.data.objects['teduh'];TD_.visible_camera=False;fl=lm((1.2,-2.8,2.2),(0,0,1.2),26,1.6)
    def upd(t):
        k=ez((t-.12)/.55);terang(lp(1,.36,k));fl.data.energy=lp(30,20,k);TD_.location=(0,-600,0)
        for i,(q,x,y,r) in enumerate(zip(H,(-.12,.80,-.98,.72),(-.35,-.1,.65,1.2),(.05,-.15,.15,-.2))):
            taruh_(q,x,y,r,.08);g=ez((t-.45-.08*i)/.25)
            aksi(q,'atas',t,i,spine=(-.10*g,0,0),neck=(-.22*g,0,0),head=(-.45*g,.05*sn(t+i),0),jaw=.15+.55*g,senyum=.5*(1-g),lid=-.5*g)
        cam((.25,-2.65+.2*t,.55),(.02,.15,1.35),25,None)
elif shot=='S40':   # lalat jauh nyium nektar
    N1['full']=1;langit((.10,.30,.62),(.55,.72,.80),(1,.80,.55),.9,(2,-5,4),3.6);kabut(900,.5);G=Lalat(1.);A=awan(24,(-300,300),(20,520),(-110,20),(26,60),9);WG=[ob('wangi',[(0,0,0)],[]) for _ in range(0)];nk=NS('nk_wg',(1,.72,.12),1.6);TR=[[sph('wg',(0,0,0),.9,nk) for _ in range(16)] for _ in range(2)]
    def upd(t):
        n_=ez((t-.55)/.25)-ez((t-1.55)/.2);e_=ez((t-1.25)/.18);G.e.location=(0,60-34*t,6*sn(t*5));G.pose(t,gantung=1,kepala=(-.15*n_+.1*sn(t*7),.12*sn(t*5),.1*sn(t*3)),belalai=.35+.35*n_*abs(sn(t*18)),mata=dict(look=(.1*sn(t*6),-.25),pupil=lp(.80,.70,e_),kelopak=lp(.45,.02,e_),bawah=.1*(1-e_)));G.kepak(t,.8)
        for j,L in enumerate(TR):
            for i,o in enumerate(L):u=(i/16+t*.35)%1;y=lp(-62,G.e.location.y-28,u);o.location=((7 if j else -7)*sn(u*7+t*4+j)*(1-u*.6),y,lp(-6,8,u)+3*cs(u*8+t*3));k=.35+.65*sn(pi*u);o.scale=(k,k*1.9,k)
        [setattr(o.location,'y',o.location.y+.5) for o in A];cam((26-8*t,G.e.location.y-116+8*t,12),(0,G.e.location.y-14,17),33,None)
elif shot=='S41':   # lalat raksasa nyerang kota
    K=panggung(orang=60,b=.78);G=Lalat(.9);KB['sun'].data.energy=3.2
    def upd(t):
        K['W'](t,1.6);u=min(1,t/1.7)**1.25;G.e.location=(-10+10*u,lp(170,26,u),lp(110,10,u)+2*sn(t*9));G.pose(t,gantung=1-.3*u,kepala=(.10,0,.05*sn(t*8)),mata=dict(look=(0,-.35),pupil=.80,kelopak=.34,miring=-.38,bawah=.05),belalai=.8);G.kepak(t);cam(goncang((1.2,-34,2.2),t,.02+.10*u),(0,0,lp(15,21,u)),lp(22,20,u),None)
elif shot=='S42':   # atap terbang
    K=panggung(orang=0,skip=lambda x,y:abs(y)<14 and abs(x)<20);R0=[];AT_=[]
    for i,(x,y) in enumerate(((-7.6,-2),(7.4,-4),(-7.8,5.5),(7.6,4.5),(-7.4,-9.5),(7.8,11.5))):
        a=Rakit();w=mat('dnd%d'%(i%8),WD[i%8],.75);s_=1 if x<0 else -1;a.kotak((0,0,1.5),(5,5,3),w);a.kotak((s_*2.55,-.9,1.1),(.1,1.0,2.1),mat('pintr',(.45,.20,.08),.6));a.kotak((s_*2.55,1.1,1.7),(.1,1.4,1.2),mat('kacar',(.25,.62,.72),.12,coat=.6));a.jadi('bdn',None,(x,y,0),.04);b_=Rakit();b_.atap((0,0,0),5,5,1.9,mat('atp%d'%(i%5),AT[i%5],.6),w,rz=0);AT_.append((b_.jadi('atap',None,(x,y,3.02)),V((x,y,3.02)),.05+.09*i))
    H=[warga(1),ibuk(1)];G=Lalat(.9);lm((1,-14,4),(0,-8,1),120,2);SP=Percik(40,(0,-3,1),(1.,-2,7),4.0,.09,mat('dnp1',(.42,.72,.12),.7),4)
    def upd(t):
        for i,(o,p,d) in enumerate(AT_):v=max(0,t-d);o.location=p+V(((-1)**i*2.5*v+3*v*v,-4*v*v,12*v-1.0*v*v));o.rotation_euler=(3.2*v*(1 if i%2 else -1),2.6*v,1.5*v)
        SP(t);G.e.location=(0,24,24+3*sn(t*8));G.pose(t,gantung=1,mata=dict(look=(0,-.4),kelopak=.34,miring=-.38));G.kepak(t)
        for i,(q,x) in enumerate(zip(H,(-.95,.9))):taruh_(q,x,-9.6-.5*t,.2-.4*i,.08);aksi(q,'takut',t,i,jaw=.9)
        cam(goncang((0,-13.6,.95),t,.05),(0,-4,3.9),23,None)
elif shot=='S43':   # jemuran terbang
    K=panggung(orang=0);J=jemuran((-1.5,.3,2.35),(1.9,.6,2.35),5,2);h=ibuk(1);BJ=[(e,e.location.copy(),i) for i,(e,_) in enumerate(J.L)];SX,SZ=24,20;ISI=lambda x,z:(abs(x)<=.62 and z>=.0) or (abs(x)>.62 and z<=.42-.25*(abs(x)-.62));sr=ob('srg',[V((0,0,0)) for _ in range((SX+1)*(SZ+1))],[(b*(SX+1)+a,b*(SX+1)+a+1,(b+1)*(SX+1)+a+1,(b+1)*(SX+1)+a) for b in range(SZ) for a in range(SX) if ISI((a+.5)/SX*2-1,(b+.5)/SZ) and not(abs((a+.5)/SX*2-1)<.22 and (b+.5)/SZ<.10)],mat('srm',(.98,.62,.06),.9));[setattr(p,'material_index',p.index//11%2) for p in sr.data.polygons];sr.data.materials.append(mat('srm2',(1,.93,.80),.9));[setattr(p,'material_index',int(sr.data.vertices[p.vertices[0]].index//(SX+1)//3%2)) for p in sr.data.polygons];sr.modifiers.new('t','SOLIDIFY').thickness=.006;lm((1.2,-2.8,2.6),(0,0,1.4),32,1.2)
    def upd(t):
        for e,p,i in BJ:v=max(0,t-.04-.04*i);e.location=p+V(((1.6+.3*i)*v+3*v*v,2.6*v,2.6*v+.6*sn(v*9+i)));e.rotation_euler=(1.3*v*4,3*v,p.x+4*v)
        taruh_(h,-.1,-.35,.1,.08);g=ez((t-.12)/.14);up();aksi(h,'takut',t,jaw=.75,**tg(h,((.42,-.25,1.68),(.3,-.2,1),(0,-1,0)),((-.42,-.25,1.68),(-.3,-.2,1),(0,-1,0)),.1,.1));p=mata_(h);sr.data.vertices.foreach_set('co',[c for b in range(SZ+1) for a in range(SX+1) for q,w in(((a/SX*2-1),b/SZ),) for c in(.25*q,.20*q*q*g-.02*g*sn(pi*w)+.025*sn(q*7+t*26)*(.3+abs(q))+.03*w*sn(t*31+q*3)*(w>.5),-.36*w+.03*sn(t*24+q*5)*abs(q)*g)]);sr.data.update();sr.location=V((-.95+.93*g,p.y-.17-.12*(1-g),p.z+.16));sr.rotation_euler=(0,-.9*(1-g)+.10*sn(t*13),.06*sn(t*17));cam(goncang((.25,-2.3,1.40),t,.02),(0,0,1.48),29,None)
elif shot in('S44','S45'):   # kaki lalat turun, nyenggol bulu kedua
    K=panggung(orang=0,pagar_=0);bx,by=BLX[1];o_,g=K['B'][1];ht=mat('llk',(.045,.045,.055),.42,coat=.3);kr=mat('llwk',(.10,.56,.40),.3,metal=.3,coat=.8);a=Rakit();a.putar((0,0,0),[(1.0,0),(1.25,2),(1.0,9),(1.5,20),(1.9,22)],ht,20);[a.tabung((1.2*cs(i*2.4),1.2*sn(i*2.4),1.5+1.1*i),.07,1.6,ht,.01,6,(sn(i*2.4)*-.9,cs(i*2.4)*.9,0)) for i in range(16)];a.bola((0,-.6,.5),(2.0,2.8,1.0),mat('llant',(.95,.55,.10),.4),22,14);[a.putar((x*1.1,-2.8,.3),[(.35,0),(.05,1.5)],ht,10,(1.7,0,0)) for x in(-1,1)];a.tabung((0,14,34),2.2,34,kr,2.6,18,(-.85,0,0));KK=a.jadi('kakib');G=Lalat(1.);G.e.location=(-6,12,34);h=kamu();lm((bx-4,by-7,3),(bx-2,by-3,1),70,1.6);DB=[ob('dbu',*ell((0,0,0),(.6,.6,.45),12,8),mat('awan2',(1,.9,.75),1,emit=.25)) for _ in range(12)]
    def upd(t):
        G.pose(t,gantung=1);G.kepak(t);[setattr(o,'location',(0,0,-9)) for o in DB];taruh_(h,bx-2.7,by-4.2,-.35,.08);aksi(h,'takut',t,jaw=.9)
        if shot=='S44':
            u=min(1,t/.62)**1.6;KK.location=(bx-3.2,by+1.2,lp(16,.2,u));KK.rotation_euler=(0,.12*(1-u),.2);v=t-.62;g(.02)
            if v>0:
                for i,o in enumerate(DB):q=min(1,v*3);o.location=(bx-3.2+(1.5+2.6*q)*cs(i*.52),by+.8+(1.5+2.6*q)*sn(i*.52),.4+.5*q);o.scale=(max(.01,(1-q)*1.6),)*3
            cam(goncang((bx-1.6,by-8.6,.9),t,.10*math.exp(-6*v)*(v>0)),(bx-2.6,by-.5,lp(5.5,3.0,u)),23,None)
        else:
            T0=q_(70.02);v=t-T0;u=ez(t/T0);KK.location=(lp(bx-3.6,bx-1.35,u),by+.3,.2+1.3*sn(pi*u));KK.rotation_euler=(0,.10*u,.2);g(.85*math.exp(-1.0*v)*sn(min(v*10,99)) if v>0 else .02*sn(t*3),(1,0))
            if v>.42:cam((bx-2.55,by-5.6,1.45),(bx-2.68,by-4.2,1.38),32,None)
            else:cam(goncang((bx-3.9,by-7.2,1.0),t,.08*math.exp(-3*v)*(v>0)),(bx-.8,by,3.1),24,None)
elif shot=='S46':   # Yah.
    K=panggung(orang=0);G=gerobak(None,(-1.30,.25,.08),.1,gg=0);h=abangbakso();M_=mangkok();cyl('ism',(0,0,.066),.09,.01,mat('kuahb',(.90,.62,.28),.12,coat=1),par=M_);LL=Lalat(.8);LL.e.location=(0,60,16);fl=lm((1.0,-2.2,2.2),(0,0,1.5),20,1.)
    def upd(t):
        T0=q_(72.62);v=t-T0;j=max(0,1-abs(v-.18)/.2);k=ez((t-1.2)/1.0);terang(lp(.95,.42,k));LL.pose(t,gantung=1);LL.kepak(t)
        taruh_(h,.12,0,0,.08);aksi(h,'x',t,spine=(.02+.05*ez(v/.3),0,0),head=(.0+.08*ez(v/.3),.04*ez(v/.3),0),jaw=.03+.38*j,senyum=-.25,naik=.1+.3*j,cemas=.5,lid=max(.36,1-abs(t-.55)/.08 if abs(t-.55)<.08 else 0),**tg(h,((.09,-.33,1.12),(-.8,-.5,.1),(-.3,.3,.9)),((-.09,-.33,1.12),(.8,-.5,.1),(.3,.3,.9)),.3,.3));antara(h,M_,(0,-.02,.03));M_.rotation_euler=(0,0,0);cam((.12,-1.95+.42*ez(t/1.9),1.46),(.10,0,1.42),33,None)
elif shot=='S47':   # daun nutup dari dalam
    K=panggung(orang=50,b=.74,kunci=1);[setattr(q[1],'y',q[1].y+34) for q in K['W'].L if -56<q[1].y<-26];G=Lalat(.72);H=[kamu(),bocil('b2',(.95,.30,.55),(.2,.2,.45),1)];fl=lm((1.5,-44,3),(0,-40,1.3),50,1.6)
    def upd(t):
        K['W'](t,1.5);k=min(1,max(0,(t-.05)/.80))**1.7;K['P']['buka'](.74*(1-k));G.e.location=(0,14,9);G.pose(t,gantung=.8,gemetar=.5*k,mata=dict(look=(0,.6),pupil=.93,kelopak=.0,miring=.2));G.kepak(t);terang(lp(.95,.16,k));fl.data.energy=50*(1-.6*k)
        for i,(q,x) in enumerate(zip(H,(-.42,.50))):taruh_(q,x,-40.2-.3*i,pi+.25-.5*i,.08);aksi(q,'takut',t,i)
        cam(goncang((.05,-43.4,1.15),t,.03+.10*k*(t>.8)),(0,-10,lp(16,24,k)),17,None)
elif shot=='S48':   # gelap: cuma mata yang kelihatan
    N1['full']=1;langit((.004,.003,.006),(.006,.003,.006),(.004,.003,.006),1.,sun=0);mw=NS('nk_mw',(1,.97,.90),1.7);mh=mat('nk_mh',(.0,.0,.0),1);r=random.Random(5);MT=[]
    for i,(x,z,s) in enumerate(((-.55,.45,1),(.05,.10,1.25),(.62,.50,1),(-.28,1.05,.9),(.40,1.18,.95),(-.72,-.35,1.1),(.60,-.30,1.),(.0,1.75,.8),(-.60,1.62,.8),(.66,1.85,.75))):
        e=emp((x,0,z));[ob('mw',*ell((q*.085*s,0,0),(.066*s,.03*s,.082*s),20,14),mw,e) for q in(-1,1)];p=[ob('mh',*ell((0,0,0),(.030*s,.02*s,.036*s),14,10),mh,e) for q in(-1,1)];MT.append((e,p,s,r.uniform(0,3)))
    def upd(t):
        for i,(e,p,s,f) in enumerate(MT):
            a=1-kedip(f+i,t+i*.31);a=a if t>.03*i else 0;e.scale=(1,1,max(.02,a));[setattr(o,'location',(q*.085*s+.022*s*sn(t*7+f),-.028,.010*sn(t*5+f))) for o,q in zip(p,(-1,1))]
        cam((0,-4.2,.70),(0,0,.70),38,None)
elif shot=='S49':   # dari luar: daun nutup rapat, menggembung
    K=luar(0.,0,0,24);KB['sun'].data.energy=3.6
    def upd(t):
        s=[0]*3
        for a,(d,x) in enumerate(((.10,1),(.42,-1),(.74,1))):v=t-d;s[a]=math.exp(-7*v)*sn(min(pi,v*16)) if v>0 else 0
        k=sum(s);K['e'].scale=(1+.09*k,1+.04*k,1+.06*k);K['e'].rotation_euler=(.03*s[1],.05*(s[0]-s[1]+s[2]),0);cam(goncang((150-10*t,-190,70),t,.9*k),(0,0,14),27,None)
elif shot in('S50','S51','S52'):   # lalatnya gemeteran
    K=dalam(0.,lambda x,y:abs(x)<14 and -16<y<44);G=Lalat(.2);G.e.location=(0,9,0);h=kamu();b=bocil('b2',(.95,.30,.55),(.2,.2,.45),1);FC=G.e.location;SN=light('SPOT',(0,-3,1.4),(0,3,5),700,.15,(1,.90,.66));SN.data.spot_size=1.0;sn_=Rakit();sn_.tabung((0,0,0),.028,.16,mat('snt',(.95,.75,.1),.4),N=14);sn_.tabung((0,0,.10),.045,.05,NS('nk_snt',(1,.93,.7),6),N=16);sn_=sn_.jadi('senter');lm((-2.5,-6,3.2),(0,-3,1),70,1.6,(1,.80,.62));lm((5,-7,8),(0,2,4),1500,4,(1,.72,.55));TR=[ob('klr',*ell((0,0,0),(.12,.12,.20),12,8),mat('klrm',(.55,.85,1),.1,coat=1)) for _ in range(6)]
    def upd(t):
        ge=.35 if shot!='S51' else .12;e_=ez((t-.15)/.35);mt=dict(look=(.0,-.30),pupil=.955,kelopak=.02,bawah=.02,miring=.30) if shot!='S51' else dict(look=(0,-.34),pupil=lp(.93,.62,e_),kelopak=lp(.02,.20,e_),bawah=.10*e_,miring=.42)
        if shot=='S52':mt.update(look=(.35*(1 if (t*1.6)%1>.5 else -1),-.05))
        G.pose(t,gemetar=ge*1.3,naik=-4.0,kepala=(.22 if shot!='S52' else .10,.10*e_ if shot=='S51' else 0,0),belalai=.10,mata=mt);G.sayap(.05,.95)
        [setattr(o,'location',(0,0,-9)) for o in TR]
        if shot=='S50':
            y=-4.6+1.0*ez(t/1.7);taruh_(h,-.35,y,pi+.05,.06);w=t*7;diri(h,spine=(.12,0,0),head=(-.12,0,0),root=((0,0,-.06),(0,0,0)),**tg(h,((.30,.05,1.0),(0,-.4,-1),(-1,0,0)),((-.12,-.42,1.18),(.1,-1,.1),(1,0,0)),.4,.85),**jl(h,w,.12*kj(h),tinggi=.08));di_tangan(h,sn_,'.R',(0,.05,.0));sn_.rotation_euler=(-1.35,0,0);SN.location=sn_.location+V((0,.2,.05));SN.rotation_euler=(V((.6*sn(t*2),3,4.6))-SN.location).to_track_quat('-Z','Y').to_euler();taruh_(b,.42,y-.45,pi-.1,.06);aksi(b,'takut',t);cam((1.1-.3*t,-7.6+.7*t,1.2),(0,1.2,2.75),22,None)
        else:
            h.o.location.z=-20;b.o.location.z=-20;sn_.location=(0,0,-9);SN.location=(0,-6,1.0);SN.rotation_euler=(V((0,3,5))-SN.location).to_track_quat('-Z','Y').to_euler()
            if shot=='S52':
                for i,o in enumerate(TR):u=(t*1.5+i/6)%1;o.location=((-1)**i*(3.3+.7*u),.6,5.2+1.2*u-1.8*u*u);o.scale=((1-u)*1.6+.01,)*3
                cam((.6-.5*t,-7.6,2.0),(0,2,3.4),26,None)
            else:cam((0,-8.6+1.6*ez(t/1.3),2.6),(0,2,3.5),28,None)
elif shot in('S53','S54'):   # seember nektar
    K=dalam(0.,lambda x,y:abs(x)<14 and -16<y<44);G=Lalat(.2);G.e.location=(0,7.4,0);h=kamu();E_=ember(None,2.3);IS_=[c for c in bpy.data.objects if c.name.startswith('ember')][0];lm((-2.5,-5,3.2),(0,-1,1),90,1.6,(1,.84,.68));lm((5,-7,8),(0,1,4),1500,4,(1,.72,.55));NN=[sph('gls2',(0,0,-9),.05,mat('nektar',(1.,.62,.03),.05,coat=1,emit=.35)) for _ in range(12)];ht=[]
    def upd(t):
        if shot=='S53':
            u=ez(t/1.0);y=lp(-3.3,-1.9,u);taruh_(h,.95,y,pi-.35,.06);w=t*11;aksi(h,'x',t,root=((0,0,-.05),(.12*(1-u),0,0)),spine=(.18,0,0),head=(-.30,.05*sn(t*5),0),jaw=.35,senyum=1.,naik=.8,**tg(h,((.16,-.42,.86),(-.2,-.8,-.4),(-1,0,0)),((-.16,-.42,.86),(.2,-.8,-.4),(1,0,0)),.8,.8),**(jl(h,w,.14*kj(h),tinggi=.08) if u<.98 else kaki(h,(.12,0,0),(-.12,.05,0))));E_.location=(lp(.75,.55,u),y+.95,.10+.05*abs(sn(w))*(1-u));G.pose(t,gemetar=.22*(1-ez((t-1.)/.4)),naik=-4.0,kepala=(.22,.12*ez((t-.7)/.3),0),belalai=.08,mata=dict(look=(.12,-.45),pupil=lp(.94,.66,ez((t-.6)/.3)),kelopak=.05,miring=.32));G.sayap(.05,.95);cam((-1.7+.2*t,-6.4,1.35),(.25,.6,2.05),23,None)
        else:
            h.o.location.z=-20;E_.location=(0,-.85,.06);G.pose(t,naik=-1.0,kepala=(.12+.05*sn(t*16),0,0),belalai=.55+.18*sn(t*24),mata=dict(look=(0,-.5),pupil=.66,kelopak=.38,bawah=.36));up();p=G.bu.matrix_world.translation;E_.location=(p.x,p.y,.06);E_.scale=(4.6+.2*sn(t*24),4.6+.2*sn(t*24),3.4)
            for i,o in enumerate(NN):u=(t*2.5+i/12)%1;a=i*2.4;o.location=(p.x+(.60+.7*u)*cs(a),p.y+(.60+.7*u)*sn(a),.95+1.7*u-2.6*u*u)
            cam((1.9-.5*t,-6.6,1.6),(.0,.2,2.25),23,None)
elif shot in('S55','S56','S57','S58','S59'):   # sayap turun, semua naik
    gua();G=Lalat(1.,kota=1,bulu_=0);G.e.location=(0,8,0);G.pose(0,naik=-7,mata=dict(look=(.2,-.2),pupil=.68,kelopak=.10,bawah=.30));up();sg=1;AW=-.36
    pt=lambda u,v=.5:G.sy[1][0].matrix_world@V((78*u,-8+16*v,1.1))
    if shot=='S55':
        W=warga_mini(46,lambda i,r:(52+r.uniform(-1,16),-26+r.uniform(-9,16),.6),4,1.7)
        def upd(t):k=ez((t-.15)/1.1);G.pose(t,naik=-7,kepala=(.10*k,.12*k,.45*k),mata=dict(look=(.45,-.35),pupil=.66,kelopak=.12,bawah=.28*k));G.sayap((.3,lp(.75,AW,k)+.02*sn(t*18)*(1-k)),(.5,.12));W(t);cam((62-6*t,-112,20),(24,0,16),21,None)
    elif shot=='S56':
        G.sayap((.25,AW),(.5,.12));h=kamu();p=G.e.location+V((0,0,-7))+G.atas(0,-9)[0];b=bocil('b2',(.95,.30,.55),(.2,.2,.45),1);W=warga_mini(60,lambda i,r:(0,0,0),4,1.25);up();lm(p+V((2.5,-5,3)),p+V((0,0,1.2)),120,1.6,(1,.80,.60));JL=[q[1] for q in W.L];r=random.Random(3);LN=[(r.uniform(-4.5,4.5),r.random()) for _ in W.L]
        def upd(t):
            taruh_(h,p.x,p.y,.10,p.z-.02);g=.5+.5*sn(t*11);aksi(h,'x',t,root=((0,0,.05*abs(sn(t*11))),(0,0,0)),spine=(-.08,0,.12*sn(t*5.5)),head=(-.15,.08*sn(t*8),0),jaw=.45+.5*(abs(sn(t*13)) if t<q_(87.3) or t>q_(87.38) else 0),senyum=.6,naik=1.2,**tg(h,((.40,-.20+.12*g,1.42+.25*g),(.1,.2*g,1),(-.2,.9,0)),((-.095,-.30,1.40),(.85,-.25,.5),(.35,.8,.3)),.15,.35));taruh_(b,p.x+.95,p.y+.6,-.2,p.z+.02);aksi(b,'sorak',t)
            for (o,_,f,v),(vv,u0) in zip(W.L,LN):u=(1-u0+.16*t)%1;yy=3.+9*u0*1.0;xx=(2.0+11*(1-u))*(1 if vv>-2 else -1);a_=G.atas(xx,yy-9);o.scale=(.78,)*3;o.location=G.e.location+V((0,0,-7))+(a_[0] if a_ else V((0,0,-50)))+V((0,0,.25*abs(sn(t*9+f))));o.rotation_euler=(0,.1*sn(t*9+f),(-1 if xx>0 else 1)*.9)
            if t<1.15:cam((p.x-.55+.2*t,p.y-2.5,p.z+1.25),(p.x+.05,p.y,p.z+1.30),28,None)
            else:cam((p.x+1.5-.3*t,p.y-3.6,p.z+.55),(p.x+.3,p.y,p.z+1.35),23,None)
    else:
        G.sayap((.25,AW),(.5,.12));up();c0=pt(.62);dr=(pt(.55)-pt(.65)).normalized();rz_=math.atan2(dr.y,dr.x)+pi/2;fl=lm(c0+V((5,-6,5)),c0+V((0,0,1)),420,2.2,(1,.80,.60));at=lambda u,v:pt(u,v)
        if shot=='S57':
            H=[warga(2),warga(1)];KS=box('ksr',(0,0,0),(1.35,2.3,.26),mat('ksrm',(.98,.93,.85),.9,sheen=.4),.10);[box('grk',(-.5+.25*i,0,.003),(.09,2.24,.262),mat('grkm',(.95,.35,.45),.9),0,par=KS) for i in range(5)];b=bocil();c,cg=kucing()
            def upd(t):
                u=.66-.045*t
                for i,q in enumerate(H):o=at(u+.024*i,.46);taruh_(q,*o.xy,rz_,o.z);aksi(q,'gotong',t,i*1.6)
                m=(at(u,.46)+at(u+.024,.46))/2;KS.location=m+V((0,0,1.92+.04*sn(t*20)));KS.rotation_euler=(-.42*0,.0,rz_);KS.rotation_euler=(math.atan2((at(u,.46)-at(u+.024,.46)).z,(at(u,.46)-at(u+.024,.46)).xy.length)*1.,0,rz_) if 0 else (-.36,0,rz_)
                b.o.location=KS.location+V((0,0,.12));b.o.rotation_euler=(0,0,rz_);diri(b,root=((0,0,-.44),(0,0,0)),spine=(.1,0,.1*sn(t*9)),head=(-.1,.1*sn(t*8),0),jaw=.8,senyum=.9,naik=1.,**tg(b,((.40,-.1,1.62),(.2,-.1,1),(0,-1,0)),((-.40,-.1,1.62),(-.2,-.1,1),(0,-1,0)),.2,.2),**kaki(b,(.14,-.62,.42),(-.14,-.62,.42),(-1.1,0,0),(-1.1,0,0)));c.location=(0,0,-9);cg(t);cam(m+V((-3.6,-3.9,1.9)),m+V((0,0,1.35)),25,None)
        elif shot=='S58':
            H=[ibuk(0),warga(3)];a=Rakit();st=mat('stlg',(.80,.82,.84),.22,metal=.9);ht=mat('hitg',(.05,.05,.06),.5);a.kotak((0,0,.08),(.72,.38,.14),st);[a.tabung((x,0,.165),.11,.03,ht,N=20) for x in(-.18,.18)];[a.tabung((x,-.20,.08),.03,.03,ht,N=12,rot=(pi/2,0,0)) for x in(-.18,.18)];a.putar((-.18,0,.18),[(.10,0),(.13,.03),(.13,.13),(.14,.135)],mat('pncb',(.95,.35,.15),.35,coat=.4),24);KM=a.jadi('kompor',None,(0,0,0),.012);tb=Rakit();gr_=mat('tbg',(.30,.78,.25),.4,coat=.4);tb.putar((0,0,0),[(.13,0),(.16,.04),(.16,.32),(.10,.40),(.05,.42)],gr_,26);tb.putar((0,0,.42),[(.09,0),(.09,.08)],gr_,20,(0,0,0),1,0);TB_=tb.jadi('tabungg')
            def upd(t):
                u=.64-.045*t
                for i,q in enumerate(H):
                    o=at(u+.012*i,.40+.075*i);taruh_(q,*o.xy,rz_,o.z);w=t*12+i;d=dict(root=((0,0,.03*abs(cs(w))),(-.08,.05*sn(w),0)),spine=(-.10,0,0),head=(.05,.08*sn(w),0),jaw=.5,naik=1.,senyum=.3,**jl(q,w,.2*kj(q),tinggi=.13))
                    aksi(q,'x',t,i,**d,**tg(q,((.24,-.40,1.02),(-.5,-.8,0),(-.5,0,.9)),((-.24,-.40,1.02),(.5,-.8,0),(.5,0,.9)),.4,.4));antara(q,[KM,TB_][i],(0,0,.0) if i==0 else (0,0,-.18));[KM,TB_][i].rotation_euler.z=rz_
                m=at(u,.43);cam(m+V((-1.7,-2.6,1.45)),m+V((0,0,1.15)),28,None)
        else:
            H=[hansip(),warga(4),ibuk(1),bocil('b2',(.95,.30,.55),(.2,.2,.45),1),warga(1),kakek()];KT=[];tb=Rakit();mg_=mat('toa',(.96,.96,.94),.4);tb.putar((0,0,0),[(.04,0),(.05,.10),(.09,.22),(.15,.34),(.16,.345)],mg_,24,(pi/2,0,0),1,0);tb.putar((0,.03,0),[(.045,-.04),(.045,.05)],mat('toar',(.92,.15,.10),.4),18,(pi/2,0,0));TO=tb.jadi('toa')
            for i in range(5):k=box('ktp',(0,0,0),(.24,.012,.155),mat('ktpm',(.62,.90,.80),.4,emit=.15),.004);box('ktf',(.065,-.008,-.005),(.065,.006,.085),mat('ktpf',(.90,.20,.15),.6),0,par=k);teks('KTP',(-.045,-.008,.028),.055,mat('ktpt',(.10,.18,.30),.6),(pi/2,0,0),k);KT.append(k)
            bs=V((58,-34,0));bs.z=0;fl.location=bs+V((2,-6,4));fl.rotation_euler=(V((0,0,1.3))+bs-fl.location).to_track_quat('-Z','Y').to_euler();fl.data.energy=260;[bpy.data.objects.remove(q) for q in list(bpy.data.objects) if q.name.startswith('rumah') and not q.hide_render and (q.matrix_world.translation-bs).length<14]
            def upd(t):
                bc=abs(sn(t*12))*(t>q_(91.55));h=H[0];taruh_(h,*bs.xy,.10,bs.z);aksi(h,'x',t,root=((0,0,.03*bc),(0,0,0)),spine=(-.06,0,.10*sn(t*5)),head=(-.08,.05*sn(t*9),0),jaw=.35+.55*bc,senyum=-.2,naik=.6,cemas=-1.3,lid=-.2,**tg(h,((.45,-.30,1.40),(.3,-.5,.9),(0,-1,.2)),((-.13,-.36,1.36),(.6,-.4,.5),(.6,.5,0)),.05,.7));up();p=mata_(h);TO.location=p+V((-.02,-.13,-.155));TO.rotation_euler=(-.08,0,.05)
                for i,q in enumerate(H[1:]):x,y=((-.85,.80),(.82,.75),(-1.15,-.15),(1.45,1.55),(-.35,1.75))[i];taruh_(q,bs.x+x,bs.y+y,(.25,-.25,.45,-.3,.05)[i],bs.z);j=abs(sn(t*8+i));aksi(q,'sorak',t,i,**tg(q,None,((-.26,-.20,1.60+.12*j),(.1,-.1,1),(.2,-1,0)),.3,.6));q0=bpy.data.objects;di_tangan(q,KT[i],'.R',(0,-.03,.09));KT[i].rotation_euler=(0,.1*sn(t*8+i),0)
                if t<q_(91.5):cam(bs+V((-1.6+.3*t,-3.4,1.05)),bs+V((0,.3,1.30)),26,None)
                else:cam(bs+V((-1.15,-1.75+.15*(t-1),1.40)),bs+V((.02,0,1.40)),29,None)
elif shot in('S60','S61','S62','S63'):   # warga nyerang daunnya
    N1['full']=1;langit((.30,.10,.09),(.40,.16,.14),(.30,.10,.10),1.4,sun=0);dinding();lm((3,-7,5),(0,0,1.2),620,2.5,(1,.92,.82));lm((-5,-4,4),(0,1,2),260,2,(1,.66,.50))
    box('blk',(0,-22,5),(240,.2,160),mat('dlg',(.55,.05,.06),.9),0);KH=[kamu,lambda:warga(1),hansip,lambda:ibuk(0),lambda:warga(2),lambda:warga(4),lambda:bocil('b2',(.95,.30,.55),(.2,.2,.45),1)]
    if shot=='S60':
        H=[q() for q in KH];BB=[bambu(2.6)[0] for _ in range(3)];SP_=[]
        def upd(t):
            for i,(q,x,y) in enumerate(zip(H,(1.15,-1.0,.55,-.15,-1.9,1.9,-.55),(1.25,.7,.1,-.55,1.5,.6,-.45))):
                Y=-4.3-y+2.0*t;taruh_(q,x,Y,pi+.05*sn(i*3),0);
                if i in(1,2,4):k=(1,2,4).index(i);lari2(q,t*15+i,jaw=.9,senyum=0);diri(q,**{**dict(root=((0,0,.03*abs(cs(t*15+i))),(.12,0,0)),spine=(.1,0,0),jaw=.9),**jl(q,t*15+i,.34*kj(q),tinggi=.2),**tg(q,((.20,-.35,1.12),(-.6,-.6,0),(0,0,1)),((-.22,.05,1.05),(.6,-.4,0),(0,0,1)),.8,.8)});up();BB[k].location=(x+.0,Y+.5,q.o.location.z+1.05*kj(q));BB[k].rotation_euler=(0,-.05,pi/2)
                else:lari2(q,t*15+i,jaw=.9,senyum=0)
            cam((3.1-.6*t,-7.4+1.7*t,.75),(0,-2.6+1.2*t,1.35),25,None) if t<.95 else cam((-1.9,.25,1.9),(.1,-3.6+1.3*(t-.9),1.15),23,None)
    elif shot=='S61':
        H=[KH[0](),KH[1](),KH[4]()];bm,lk=bambu(3.3);TX_=[ob('kbg',*ell((0,0,0),(.03,.03,.10),8,6),NS('nk_kb',(1,.9,.3),3)) for _ in range(7)]
        def upd(t):
            T0=.42;v=t-T0;u=min(1,t/T0);k=(ez(v/.35)*.50+.03*sn(t*30)) if v>0 and t<1.35 else (max(0,.50*cs((t-1.35)*28)*math.exp(-7*(t-1.35))) if t>=1.35 else 0);lk(k);bm.location=(-.05-.6*(1-u),-.95,1.10);bm.rotation_euler=(0,-.05,0);bp=ez((t-1.33)/.12)
            for i,(q,x) in enumerate(zip(H,(-.30,-.95,-1.62))):taruh_(q,x-.6*(1-u)-.55*bp*(1+.3*i),-1.02+.02*i,pi/2,.0);aksi(q,'x',t,i,root=((0,0,-.06),(.22*(1-bp)-.45*bp,0,0)),spine=(.12,0,0),head=(-.20,.05*sn(t*20+i),0),jaw=.5+.4*bp,senyum=-.6,cemas=.8,naik=.3+bp,lid=.55*(1-bp)-.4*bp,**tg(q,((.06,-.42,1.14+1.1*k*(1.0,.68,.10)[i]),(-.6,-.6,0),(0,0,1)),((-.06,-.16,1.12+1.1*k*(1.0,.68,.10)[i]),(.6,-.6,0),(0,0,1)),.8,.8),**kaki(q,(.12,-.22,.0),(-.12,.35,.02+.5*bp),(0,0,0),(.4,0,0)))
            for i,o in enumerate(TX_):a=i*.9;q=v*2.5;o.location=(1.55+.45*q*cs(a),-1.0,1.12+.45*q*sn(a)) if 0<v<.3 else (0,0,-9);o.rotation_euler=(0,pi/2-a,0)
            cam(goncang((-.2,-4.6+.2*t,1.15),t,.02*(v>0)),(-.15,-.9,1.22),29,None)
        W2=ob('ddk',*ell((0,0,0),(1.4,2.4,4.2),40,30),bahan_dalam());W2.location=(2.95,-.9,1.6)
    elif shot=='S62':
        H=[q() for q in KH[:6]];TT_=[ob('krg',*ell((0,0,0),(.03,.03,.05),8,6),mat('klrm',(.55,.85,1),.1,coat=1)) for _ in range(14)]
        def upd(t):
            sl=ez((t-1.25)/.35)
            for i,(q,x,y) in enumerate(zip(H,(-.42,-1.15,.98,.32,-.02,1.65),(0,.05,.0,.02,.72,.75))):taruh_(q,x,-.18-y-.10*sl*(i%3)+.05*sn(t*9),pi,0);aksi(q,'dorong',t,i,**(dict(root=((0,-.05,-.12-.40*sl),(.25+.30*sl,0,0))) if i in(0,2) else {}))
            for i,o in enumerate(TT_):u=(t*1.8+i/14)%1;x=(-.42,-1.15,.98,.32)[i%4];o.location=(x+(.22+.35*u)*(-1)**(i//4),-.75-.3*u,(1.35,1.62,1.55,1.5)[i%4]+.6*u-1.1*u*u);o.scale=(.8*(1-u)+.01,)*3
            if t<1.0:cam((-2.3+.3*t,-1.75,1.25),(.3,-.45,1.15),24,None)
            else:cam((.2,-4.1,.85),(.1,-.3,1.25),27,None)
    else:   # S63 semua nengok
        H=[q() for q in KH];
        def upd(t):
            for i,(q,x,y,rr) in enumerate(zip(H,(-.05,-.72,.68,1.12,-1.18,.22,-.42),(-1.45,-.85,-.75,-.25,-.15,.15,-1.75),(.05,.18,-.15,-.3,.3,0,.1))):
                d=.18+.055*((i*3)%7);k=ez((t-d)/.10);taruh_(q,x,y,lp(pi*(.75 if i%2 else -.75)*1.,rr,k),0);aksi(q,'x',t,i,head=(-.03+.06*sn(pi*k),.10*sn(t*1.2+i)*k,0),look=(-x*.15,.05),jaw=.12+.12*(i%2),senyum=-.1 if t<1.2 else .7*ez((t-1.2)/.2),naik=.3+.9*k,cemas=.2,lid=-.35*k,**tg(q,((.24,.02,.86),(0,-.2,-1),(-1,0,0)),((-.24,.02,.86),(0,-.2,-1),(1,0,0)),.3,.3))
            cam((.02,-4.1+.55*ez((t-.6)/1.1),1.48),(0,-.8,1.22),29,None)
elif shot in('S64','S65','S66'):   # panci sambal diangkat, BYUR
    N1['full']=1;langit((.30,.10,.09),(.40,.16,.14),(.30,.10,.10),1.3,sun=0);dinding();h=abangbakso();P_=panci(None,1.15);lm((1.8,-4.2,2.2),(0,-.6,1.4),130,1.4,(1,.92,.82));lm((-2.5,-3.6,1.0),(0,-.8,1.4),50,1.,(1,.80,.66));NY=light('POINT',(0,-1,2),(0,0,0),0,1,(1,.18,.04));NY.data.shadow_soft_size=.25;H=[kamu(),bocil('b2',(.95,.30,.55),(.2,.2,.45),1),warga(1),ibuk(0)] if shot!='S65' else [];RR=[box('snr',(0,.6,1.9),(.16,.02,7),NS('nk_snr',(1,.34,.08),.9),0,rot=(0,i*pi/7,0)) for i in range(7)] if shot=='S64' else [];sm=mat('sambal',(.98,.06,.01),.22,coat=.8,emit=.30,noise=.25,scale=14,bump=.6,bscale=18);SP_=Percik(60,(0,-1.5,1.75),(0,2.9,2.3),1.1,.06,sm,7.,5) if shot=='S66' else None;CR=Cair(46,sm,.26,.06) if shot=='S66' else None;LJ=[ob('ljr',*ell((0,0,0),(.13,.32,.13),16,10),sm) for _ in range(22)] if shot=='S66' else [];AP=[ob('asp',*ell((0,0,0),(.10,.10,.10),12,8),mat('awan2',(1,.85,.75),1,emit=.3)) for _ in range(9)]
    def upd(t):
        [setattr(o,'location',(0,0,-9)) for o in AP]
        if shot=='S64':
            k=ez((t-.12)/.42)+.0;z=lp(1.02,1.88,k);taruh_(h,0,-.9,0,0);aksi(h,'x',t,spine=(-.06*k,0,0),head=(-.10-.1*k,.03*sn(t*9),0),jaw=.15+.35*k,senyum=1.*k,naik=.3+.5*k,cemas=-1.4,lid=.12,**tg(h,((.27,-.24+.06*k,z),(-.35,-.3,.7+.3*k),(-.9,0,.5)),((-.27,-.24+.06*k,z),(.35,-.3,.7+.3*k),(.9,0,.5)),.35,.35));antara(h,P_,(0,.02,-.16));P_.rotation_euler=(0,0,0);NY.location=P_.location+V((0,-.25,.55));NY.data.energy=26*k+4*sn(t*20)
            for i,q in enumerate(H):x,y=((-.88,-.55),(.80,-.65),(1.25,.05),(-1.4,.1))[i];taruh_(q,x,y,(.35,-.35,-.4,.4)[i],0);aksi(q,'atas',t,i,neck=(-.10,0,(.15,-.15,-.1,.1)[i]),head=(-.2,0,(.2,-.2,-.1,.1)[i]),senyum=.5)
            for i,o in enumerate(RR):o.rotation_euler=(0,i*pi/7+t*.6,0);o.location=(0,.55,P_.location.z+.15);o.scale=(k+.01,1,1)
            for i,o in enumerate(AP):u=(t*1.1+i/9)%1;o.location=P_.location+V((.20*sn(i*2.3),0,.32+.6*u));o.scale=(k*sn(pi*u)*1.0+.01,)*3
            cam((.35-.3*t,-3.6+.25*t,.65),(0,-.8,1.50),27,None)
        elif shot=='S65':
            taruh_(h,0,-.9,0,0);bc=abs(sn(t*14))*(q_(102.0)<t<q_(102.85));al=1 if sn(t*18)>0 and t>q_(102.55) else 0;aksi(h,'x',t,spine=(.08,0,.02),head=(.03,.10+.03*sn(t*7),0),jaw=.12+.42*bc,senyum=1.1,naik=.35+.9*al,cemas=-.9,lid=.25,look=(0,0),**tg(h,((.27,-.38,.98),(-.4,-.5,.5),(-.9,0,.5)),((-.27,-.38,.98),(.4,-.5,.5),(.9,0,.5)),.35,.35));antara(h,P_,(0,-.03,-.18));P_.rotation_euler=(.12,0,0);NY.location=P_.location+V((0,-.15,.50));NY.data.energy=5+1.5*sn(t*24)
            for i,o in enumerate(AP):u=(t*1.0+i/9)%1;o.location=P_.location+V(((.34+.12*u)*(-1)**i,.05,.30+.55*u));o.scale=(sn(pi*u)*.6+.01,)*3
            cam((.02,-2.75+.45*ez(t/1.1),1.72),(0,-.95,1.42),32,None)
        else:
            T0=.26;v=t-T0;k=ez((t-.05)/.22);taruh_(h,.0,-2.0,pi,0);aksi(h,'x',t,spine=(-.25+.55*k,0,0),head=(-.1,0,0),jaw=.9,**tg(h,((.27,lp(.10,-.55,k),lp(1.35,1.50,k)),(-.3,-.8,.3),(-.9,0,.5)),((-.27,lp(.10,-.55,k),lp(1.35,1.50,k)),(.3,-.8,.3),(.9,0,.5)),.35,.35),**kaki(h,(.14,-.25,0),(-.14,.25,0)));antara(h,P_,(0,.0,-.10));P_.rotation_euler=(lp(.3,-1.35,k),0,0);SP_(v);CR(lambda i,u,g:(V((.10*g[0]*(1+4*max(0,v)),-1.35+.10*g[1]+(4.4-2.6*u)*max(0,v),1.75+.06*g[2]+(2.6-.6*u)*max(0,v)-3.4*max(0,v)**2)) if v>0 else P_.location+V((0,0,-3)),1.0))
            for i,o in enumerate(LJ):
                u=v-.008*i;q=V((.10*sn(i*2.2)*(1+3*u),-1.35,1.75))+V((.9*sn(i*1.7)*u,(4.6-.10*i)*u,2.6*u-3.5*u*u)) if u>0 else V((0,0,-9))
                if u>0 and q.y>.55:q.y=.62;o.scale=(2.6,.35,2.8);o.location=q
                else:o.location=q;o.scale=(1.1,1.1,1.1);o.rotation_euler=(.5,0,.1*i)
            NY.location=(0,-.6,1.9);NY.data.energy=26*(v>0);KB['pedas'].default_value=.55*ez((v-.2)/.4)
            for i,q in enumerate(H):x,y=((-1.15,-2.1),(1.05,-1.9),(1.6,-1.2),(-1.7,-1.2))[i];taruh_(q,x,y,pi+(-.35,.35,.3,-.3)[i],0);aksi(q,'takut',t,i)
            cam(goncang((1.55-.3*t,-4.6,1.05),t,.05*(v>0)*math.exp(-3*max(0,v))),(0,-.2,1.75),23,None)
elif shot in('S67','S68'):   # daun kepedesan, kebuka lebar
    K=luar(0.,1,0,22);aw=mat('awan2',(1,.96,.94),1);AP=[ob('asp',*ell((0,0,0),(9,9,9),16,10),aw) for _ in range(20)];mo=bpy.data.materials['daunluar'];B0=bsdf(mo).inputs['Base Color'];LK=[l.from_socket for l in B0.links];kr=[ob('krg',*ell((0,0,0),(1.8,1.8,3.0),12,9),mat('klrm',(.55,.85,1),.1,coat=1)) for _ in range(10)];N,L=node(mo);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(LK[0],mx.inputs[6]) if LK else setattr(mx.inputs[6],'default_value',B0.default_value);mx.inputs[7].default_value=(1.,.09,.02,1);L.new(mx.outputs[2],B0)
    if shot=='S68':G=Lalat(.80);G.kota(orang=14);G.e.location=(0,4,4)
    def upd(t):
        if shot=='S67':
            k=ez((t-.05)/.5);mx.inputs[0].default_value=.92*k;s=sn(t*60);K['e'].rotation_euler=(.02*s,.035*sn(t*47)*(.3+k),0);K['e'].scale=(1+.10*k+.02*s,1+.05*k,1+.08*k);K['buka'](.05*abs(sn(t*23))*k)
            for i,o in enumerate(AP):u=(t*1.5+i*.618)%1;y=-84+168*((i*.38)%1);sg=(-1)**i;o.location=(sg*(6+34*u),y,64*wl(y)+8+26*u);o.scale=(k*(.35+1.1*u)*(1-u)*2.6+.001,)*3
            [setattr(o,'location',(0,0,-999)) for o in kr]
            cam(goncang((152,-185,66),t,.9*k),(0,0,18),27,None)
        else:
            b=1.05*pegas((t-.10)*1.5) if t>.10 else .04*abs(sn(t*40));K['buka'](max(0,b));mx.inputs[0].default_value=.92-.35*ez((t-.3)/.8);v=max(0,t-.1);G.pose(t,gantung=.0,kepala=(-.2,0,0),mata=dict(look=(0,.35),pupil=.70,kelopak=.0));G.kepak(t,ez((t-.45)/.3)*1.0);G.e.location=(0,4,4+9*ez((t-.7)/.7))
            for i,o in enumerate(AP):u=min(1,v*1.5);y=-80+8.4*i;sg=(-1)**i;o.location=(sg*(8+90*u),y,55+30*u*sn(i)+12);o.scale=((1-u)*1.5*(v>0)+.001,)*3
            [setattr(o,'location',(0,0,-999)) for o in kr];cam(goncang((105,-205,128),t,.9*math.exp(-3*v)*(v>0)),(0,0,24),32,None)
elif shot=='S69':   # lalat terbang bawa semua orang
    K=luar(1.,0,0,26);G=Lalat(.95,bulu_=0,kota=1);G.kota(orang=40)
    def upd(t):
        u=min(1,t/2.3);G.org(t,1.5)
        if t<1.15:y=30-10*t;z=6+44*(t/1.15)**1.6;G.e.location=(0,y,z);G.pose(t,gantung=ez(t/.4),kepala=(-.10,0,.05*sn(t*6)),mata=dict(look=(.2,.1),pupil=.66,kelopak=.14,bawah=.38),badan=(-.10,0,0));G.kepak(t);cam((74-10*t,-150,92),(0,10,26+16*t),30,None)
        else:v=t-1.15;G.e.location=(-34+42*v,-60-52*v,56+12*v);G.e.rotation_euler=(0,.10,.45);G.pose(t,gantung=1,kepala=(-.05,0,.1),mata=dict(look=(.25,-.05),pupil=.64,kelopak=.16,bawah=.40),badan=(-.06,.08*sn(t*4),0));G.kepak(t);cam((26,-262+6*v,112),(-14+34*v,-80-30*v,74),33,None)
elif shot=='S70':   # muka takjub
    G,at,gr=punggung((7.5,14));H=[kamu(),bocil(),kakek(),ibuk(0),hansip()];lm((1.5,-4,3),(0,-.5,1.2),55,1.5);RB=[]
    def upd(t):
        gr(t)
        for i,(q,x,y,r) in enumerate(zip(H,(-.12,.80,-.98,1.05,-.05),(-.75,-.45,.10,.65,1.0),(.05,-.2,.2,-.25,.05))):taruh_(q,x,y,r,at(x,y)-.4);g=ez((t-.25-.07*i)/.3);aksi(q,'x',t,i,spine=(-.05,0,.05*sn(t*2+i)),head=(-.12,.06*sn(t*2+i),(.35*sn(t*1.5+i*.5))),jaw=.15+.50*g,senyum=.8,naik=1.2*g,lid=-.55*g,melotot=1+.06*g,look=(.3*sn(t*2),.1),**(tg(q,None,((-.36,-.36,1.42),(-.4,-.9,.3),(0,0,-1)),.3,(.4,.05,.95,.98,.98)) if i==1 else tg(q,((.07,-.24,1.18),(-.5,-.2,.8),(-.7,.7,0)),None,.3) if i==3 else {}))
        w=ez((t-1.1)/.15);cam(V((.6-.3*t,-3.4,1.45)).lerp(V((-.55+.12*t,-2.2,1.80)),w),V((0,-.1,1.52)).lerp(V((-.02,-.6,1.84)),w),lp(26,30,w),None)
elif shot=='S71':   # dunia luar
    N1['full']=1;langit((.05,.34,.78),(.55,.84,.90),(1,.86,.58),1.,(-2,5,3.2),4.4,(1,.86,.62));kabut(1500,.55);dataran(-160,1600);A=awan(26,(-320,320),(120,900),(-70,40),(24,60),8);G=Lalat(1.,bulu_=0,kota=1);G.kota(orang=30);G.e.rotation_euler=(0,0,pi);PG=mat('plg',None,.5) if 0 else None;c=[(.95,.1,.1),(1,.5,.05),(1,.85,.1),(.15,.75,.25),(.1,.55,.85),(.5,.25,.75)]
    for i,q in enumerate(c):
        R_=430-13*i;vs=[];fs=[]
        for j in range(61):a=pi*j/60;vs+=[((R_-w)*cs(a)+60,1150,(R_-w)*sn(a)-160) for w in(0,13)]
        fs=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(60)];o=ob('plg',vs,fs,NS('nk_plg%d'%i,q,.75));m=o.active_material;N,L=node(m);otm=[n for n in N if n.type=='OUTPUT_MATERIAL'][0];s_=otm.inputs[0].links[0].from_socket;tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.42;L.new(tr.outputs[0],mx.inputs[1]);L.new(s_,mx.inputs[2]);L.new(mx.outputs[0],otm.inputs[0])
    def upd(t):G.org(t,1.5);G.e.location=(8*sn(t),40+16*t,2+3*sn(t*4));G.pose(t,gantung=1,badan=(-.05,.05*sn(t*3),0));G.kepak(t,.7,8);cam((18-10*t,-88+20*t,74-4*t),(0,150,4),24,None)
elif shot=='S72':   # jalan di punggung lalat
    G,at,gr=punggung((5.4,40),orang=0);h=kamu();b=bocil('b2',(.95,.30,.55),(.2,.2,.45),1);w1=ibuk(1);w2=warga(2);G2=gerobak(None,(1.75,-.6,at(1.75,-.6)-.4),-pi/2+.2);lm((1.6,-12,3),(0,-9,1.2),70,1.6);W=warga_mini(18,lambda i,r:(0,0,0),3);r=random.Random(2);[(q.__setitem__(1,0) if 0 else None) for q in()];WP=[(lambda x,y:V((x,y,at(x,y)-.4)))(r.uniform(-1.8,1.8),r.uniform(5,32)) for _ in W.L]
    def upd(t):
        gr(t);[setattr(o,'location',p+V((0,0,.3*abs(sn(t*8+f))))) for (o,_,f,_2),p in zip(W.L,WP)];y=-3.0-3.6*t;taruh_(h,.05,y,0,at(0,y)-.42);lari2(h,t*15,jaw=.8,senyum=1.,naik=1.1,cemas=0,lid=-.2);taruh_(b,-.80,y+1.2,-.1,at(.8,y+1.2)-.42);lari2(b,t*15+1,jaw=.8,senyum=1.,cemas=0);taruh_(w1,1.75,-5.6,-1.0,at(1.75,-5.6)-.42);aksi(w1,'dadah',t);taruh_(w2,-1.7,-4.6,.8,at(-1.7,-4.6)-.42);aksi(w2,'dadah',t,2);cam((-.3+.2*t,y-3.1,at(0,y)+.35+.3*t),(0,y,at(0,y)+.75),24,None)
elif shot=='S73':   # mundur: kota di punggung lalat
    N1['full']=1;langit((.04,.36,.80),(.45,.82,.92),(.95,.92,.76),1.,(3,-4,6));kabut(1200,.5);G=Lalat(1.,bulu_=0,kota=1);G.kota(orang=60);dataran(-300);A=awan(30,(-300,300),(-160,520),(-120,-10),(18,46),5)
    def upd(t):
        G.org(t,1.6);u=ez(t/1.5)**1.0;G.e.location=(0,0,2*sn(t*5));G.pose(t,gantung=1,kepala=(-.05,.05*sn(t*5),.10*sn(t*3)),mata=dict(look=(-.2,.05),pupil=.66,kelopak=.10,bawah=.40),badan=(-.03,.04*sn(t*4),0));G.kepak(t,.75);[setattr(o.location,'y',o.location.y+1.2) for o in A];cam(V((-9,-26,46)).lerp(V((-78,-128,84)),u),V((0,4,34)).lerp(V((-2,8,16)),u),lp(24,33,u),None)
elif shot=='S74':   # sirine jadi sarang ayam
    G,at,gr=punggung((6,14),orang=0);o,ny=sirine((0,-3,at(0,-3)-.45));AY=ayam();z0=at(0,-3)-.45+5.02;a=Rakit();jr=mat('jrm',(.92,.70,.25),.9);r=random.Random(3)
    for i in range(70):t_=r.uniform(0,6.28);a.tabung((.27*cs(t_),.27*sn(t_),r.uniform(-.06,.10)),.013,.34,jr,N=5,rot=(pi/2+r.uniform(-.3,.3),0,t_+r.uniform(-.4,.4)))
    a.jadi('srng',None,(0,-3,z0));TL=[ob('tlr',*ell((x,-3-.16,z0+.07),(.05,.05,.066),14,10),mat('tlrm',(1,.88,.72),.4)) for x in(-.13,.10)];FB=[ob('kbk',[(0,0,0),(.09,.03,0),(.09,-.05,0),(-.09,.03,0),(-.09,-.05,0)],[(0,1,2),(0,4,3)],mat('kbk%d'%i,[(1,.6,.1),(.95,.3,.6)][i],.6)) for i in range(2)];lm((1.2,-6,z0+1.5),(0,-3,z0),30,1.)
    def upd(t):gr(t);ny(0,0);AY.location=(0,-2.98,z0+.02+.03*abs(sn(t*9)));AY.rotation_euler=(.08*sn(t*12),0,.35*sn(t*4));[setattr(o,'location',(.55*cs(t*3+i*3),-3.3+.3*sn(t*3+i*3),z0+.45+.1*sn(t*7+i))) or setattr(o,'rotation_euler',(.5*sn(t*30),.3,t*3)) for i,o in enumerate(FB)];cam((.6-.3*t,-5.6,z0+1.0),(0,-3,z0+.10),33,None)
elif shot=='S75':   # semua joget
    G,at,gr=punggung((7.5,14),orang=20);H=[kamu(),hansip(),bocil('b2',(.95,.30,.55),(.2,.2,.45),1),kakek(),ibuk(0),bocil('b3',(.20,.70,.35),(.5,.3,.1),2,'short03')];lm((1.5,-5,3),(0,-1,1.2),75,1.8)
    def upd(t):
        gr(t)
        for i,(q,x,y,r) in enumerate(zip(H,(0,-.95,.80,.95,-1.45,-.42),(-1.5,-.75,-1.25,-.1,.35,.25),(0,.15,-.15,-.2,.25,.05))):taruh_(q,x,y,r+.25*sn(t*6+i),at(x,y)-.42);aksi(q,'joget',t*1.25,(i%2)*pi+.3*i)
        cam((-.8+.8*t,-4.5+.2*t,1.25),(0,-.6,1.45),28,None)
elif shot=='S76':   # sambal bebas
    G,at,gr=punggung((7.5,14),orang=16);A_=abangbakso();h=kamu();P_=panci(None,1.);bx_=box('mj',(.45,-.55,.40),(1.1,.6,.72),mat('gbb',(.98,.36,.14),.4,coat=.5),.03);bx_.location.z=at(.45,-.55)-.05;zt=bx_.location.z+.37;P_.location=(.55,-.55,zt);lm((1.2,-3.6,2.8),(0,-.9,1.3),45,1.2);AP=[ob('asp',*ell((0,0,0),(.09,.09,.09),12,8),mat('awan2',(1,.96,.94),1,emit=.5)) for _ in range(14)];API=[ob('api',*ell((0,0,0),(.05,.05,.05),12,8),NS('nk_api%d'%(i%3),[(1,.16,.01),(1,.36,.02),(1,.70,.06)][i%3],1.1)) for i in range(14)];ld=ob('ldh',*ell((0,0,0),(.026,.05,.012),14,8),mat('ldhm',(.95,.25,.30),.4));M_=mangkok()
    def upd(t):
        gr(t);g=ez((t-.45)/.12);taruh_(A_,.72,.05,-.25,at(.7,0)-.42);aksi(A_,'x',t,spine=(.06,0,-.05),head=(.02,.10*sn(t*8),-.15),jaw=.4+.3*abs(sn(t*11)),senyum=1.1,naik=.8,**tg(A_,((.30,-.36,1.42),(.1,-.2,1),(-.3,-1,0)),((-.20,-.40,1.16),(.3,-.8,.2),(.5,0,-1)),(.02,.95,.95,.95,.95),.5));taruh_(h,-.20,-1.15,-.95,at(-.4,-1.1)-.42);aksi(h,'x',t,root=((0,0,.06*abs(sn(t*16))*g),(0,0,0)),spine=(.05-.1*g,0,.06*sn(t*18)*g),head=(-.05-.10*g,.10*sn(t*20)*g,0),jaw=.15+.85*g,senyum=.8-.9*g,naik=1.3*g,cemas=1.2*g,lid=-.7*g,melotot=1+.14*g,**tg(h,((.40,-.10,1.12+.10*sn(t*30)*g),(.6,-.3,.5),(0,-.2,-1)),((-.40,-.10,1.12-.10*sn(t*30)*g),(-.6,-.3,.5),(0,-.2,-1)),.1,.1));up();p=mata_(h);M_.location=(.18,-.65,zt)
        for i,o in enumerate(API):u=(t*3.2+i/14)%1;s=(.5+2.2*u)*(1-u)*1.7*g+.001;o.location=p+V((-.10-.75*u,-.08-.42*u,-.13+.16*u*u+.05*cs(i*2.1)*u));o.scale=(s,s*1.3,s)
        for i,o in enumerate(AP):u=(t*2.2+i/14)%1;sg=(-1)**i;o.location=p+V((.02+sg*(.05+.22*u),.10,.02+.42*u));o.scale=((.4+1.3*u)*(1-u)*1.5*g+.001,)*3
        cam((-.25+.1*t,-3.35+.35*ez((t-.4)/.3),1.80),(-.05,-.7,1.66),30,None)
elif shot=='S77':   # masalahnya cuma satu
    G,at,gr=punggung((7.5,14),orang=16);h=kamu();lm((1.2,-3.4,2.6),(0,-.9,1.4),28,1.2);b=bocil()
    def upd(t):
        gr(t);k=ez((t-.10)/.15);taruh_(h,0,-1.0,0,at(0,-1)-.42);aksi(h,'x',t,spine=(.02,0,.03*sn(t*3)),head=(.02,.06*k,0),look=(0,0),jaw=.10+.35*abs(sn(t*10))*(q_(120.2)<t<q_(121.7)),senyum=-.35,naik=.1,cemas=.9,lid=.42,**tg(h,((.20,.0,.90),(0,-.3,-1),(-1,0,0)),((-.27,-.34,lp(1.0,1.42,k)),(.05,-.1,1),(.1,-1,0)),.3,(.6,.02,.97,.98,.98)));taruh_(b,.62,-.25,-.1,at(.6,-.2)-.42);aksi(b,'x',t,head=(0,.12,0),lid=.45,senyum=-.4,cemas=.9);cam((.06,-2.85+.5*ez(t/1.6),1.88),(.0,-1,1.86),33,None)
elif shot=='S78':   # sigh, terus menukik
    G,at,gr=punggung((7.5,14),orang=16);h=kamu();G2=Lalat(1.,bulu_=0,kota=1);G2.kota(orang=40);G2.e.location=(0,0,-999);lm((1.2,-3.4,2.6),(0,-.9,1.4),28,1.2);T1_=q_(122.52)
    def upd(t):
        if t<T1_:gr(t);G2.e.location.z=-999;k=ez((t-.05)/.18);taruh_(h,0,-1.0,0,at(0,-1)-.42);aksi(h,'x',t,spine=(.10*k,0,0),neck=(.05*k,0,0),head=(.10*k,.04,0),jaw=.25*(1-k)+.12,senyum=-.6,naik=.2,cemas=1.3,lid=1.*k,**tg(h,((.22,.0,.90),(0,-.3,-1),(-1,0,0)),((-.045,-.215,lp(1.2,1.50,k)),(.55,.1,.8),(.2,1,.1)),.3,.12));cam((.04,-2.40,1.88),(.0,-1,1.88),35,None)
        else:
            v=t-T1_;G.e.location=(0,0,-2000);h.o.location.z=-900;G2.org(t,1.5);G2.e.location=(-10,20-60*v,260-75*v*v-20*v);G2.e.rotation_euler=(lp(0,.62,ez(v/.5)),0,.10*sn(v*5));G2.pose(t,gantung=1,kepala=(.10,0,0),mata=dict(look=(.2,.30),pupil=lp(.8,.60,ez(v/.3)),kelopak=.0,bawah=.42),belalai=.7+.3*sn(t*20));G2.kepak(t);p=G2.e.location;cam(goncang((p.x+34,p.y-118,p.z+22),t,.5),(p.x,p.y-12,p.z+14),31,None)
elif shot=='S79':   # tempat sampah
    N1['full']=1;langit((.05,.36,.76),(.50,.80,.80),(.98,.88,.62),1.,(3,-4,5));kabut(420,.55);sampah();box('tnh',(0,0,-1),(900,900,2),mat('tnhm',(.36,.66,.16),.9,noise=.2,scale=.05),0);G=Lalat(.62,bulu_=0,kota=1);G.kota(orang=26);pk=mat('ppn',(1,.80,.10),.5,emit=.1);PP=box('ppt',(-1.2,-42,3.9),(11.4,.6,3.8),pk,.1);teks('TEMPAT SAMPAH',(0,-.4,-.45),1.22,mat('ppt2',(.80,.04,.04),.5),(pi/2,0,0),PP);[cyl('tpp',(x,-41.6,1.),.3,4,mat('wrk',(.62,.32,.12),.7)) for x in(-5.6,2.8)];awan(12,(-200,200),(120,420),(50,130),(20,44),6);FN=(0,2,9.6);H=[kamu(),bocil('b2',(.95,.30,.55),(.2,.2,.45),1),hansip(),ibuk(0)];pl=emp((0,-88,40));bx_=ob('plt',*ell((0,0,-9.0),(13,11,9),40,24),_kl('llq',(.02,.50,.36),(.42,.75,.10)),pl);LL=[ob('lkc',*ell((0,0,0),(.35,.5,.35),10,7),mat('hitl',(.05,.06,.06),.4)) for _ in range(9)];lm((2,-92.5,43),(0,-88,41.2),75,1.8);BS=[ob('bau%d'%i,*ell((0,0,0),(1.6,1.2,1.0),14,9),mat('baum',(.62,.80,.25),1,emit=.25)) for i in range(8)]
    def upd(t):
        v=t;zz=18*(1-min(1,v/.42))**2 if v<.42 else .9*math.exp(-5*(v-.42))*abs(sn((v-.42)*12));G.e.location=V(FN)+V((0,0,zz));hp=max(0,t-.6);G.e.rotation_euler=(0,0,.45+.06*sn(t*7));G.org(t,.3);G.pose(t,kepala=(.10+.12*sn(t*9),.14*sn(t*6),.12*sn(t*4)),belalai=.55+.35*sn(t*15),naik=1.6*abs(sn(t*6)),mata=dict(look=(-.1,-.18),pupil=.58,kelopak=.10,bawah=.46));G.kepak(t,.35 if t>.5 else 1,9 if t<.5 else 3)
        for i,o in enumerate(LL):a=t*(4+i%3)+i*2.1;o.location=((9+i)*cs(a)+3,-12+6*sn(a*.7+i),25+5*sn(a*1.3+i))
        for i,o in enumerate(BS):u=(t*.45+i/8)%1;o.location=(-22+6.5*i+1.5*sn(t*3+i),-22,6+9*u);s=sn(pi*u);o.scale=(s*1.0+.01,s*.8+.01,s*1.3+.01)
        if t<1.15:cam(goncang((14-4*t,-78,13),t,.9*math.exp(-5*max(0,t-.40))*(t>.40)),(-1,0,14.5),29,None);[setattr(q.o,'location',(0,0,-300)) for q in H];pl.location.z=-300
        else:
            pl.location.z=40
            for i,(q,x,y,r) in enumerate(zip(H,(-.10,.78,-.92,.68),(-88.95,-88.75,-88.2,-87.7),(.05,-.15,.15,-.15))):taruh_(q,x,y,r,40-.03);aksi(q,'idung',t,i,lid=.62 if (t+i*.3)%1.3>.2 else .1)
            G.e.location=V((7,-50,20))+V((0,0,0));G.e.rotation_euler=(0,0,.35);cam((.12-.05*t,-91.75+.10*t,41.25),(.02,-88.5,41.22),28,None)
