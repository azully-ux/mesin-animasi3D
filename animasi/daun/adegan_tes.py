if shot=='T1':   # lembar tokoh
    N1['full']=1;box('lt',(0,0,-.05),(20,20,.1),mat('ltt',(.75,.10,.18),.6),0);dunia((.45,.72,1),.9);light('SUN',(3,-4,6),(0,0,0),3.5,col=(1,.95,.85))
    import time as _tm;L=[];_t0=_tm.time()
    for f in {'0':(kamu,),'1':(kamu,bocil,abangbakso,hansip),'2':(kakek,lambda:ibuk(0),lambda:warga(3),lambda:warga(0))}[os.environ.get('LB','1')]:h=f();L.append(h);print('LOG',h.name,round(_tm.time()-_t0,1),flush=True)
    for i,h in enumerate(L):h.o.location=((i-(len(L)-1)/2)*.62,0,0);h.o.rotation_euler=(0,0,-.2*(i-(len(L)-1)/2))
    def upd(t):
        for h in L:diri(h,jaw=.05 if t<.5 else .9,senyum=.6 if t<.5 else 0,naik=.4 if t<.5 else 1.5,melotot=1 if t<.5 else 1.12,lid=-.1 if t<.5 else -.6,**({} if t<.5 else {'hand.L':((.26,-.25,1.25*h.H['neck01'].z/1.35),(1,.3,-.5),(.1,-.2,1),(-.3,-1,0)),'curl.L':.1}))
        cam((0,-3.0-1.4*(len(L)>1),1.25),(0,0,.88),50 if len(L)>1 else 60,None)
elif shot in('T2','T3','T4'):   # kota dari jauh
    N1['full']=1;langit();kabut(900,.6);P_=perangkap();kota(P_['e']);W_=warga_mini(120,lambda i,r:(r.uniform(-3,3),r.uniform(-70,70),.1),par=P_['e']);BL_=[bulu(x,y) for x,y in BLX];[pagar(x,y) for x,y in BLX]
    if shot!='T4':tangkai();dataran();awan(26,(-420,420),(-200,600),(-150,-30))
    def upd(t):
        W_(t);P_['buka'](1-t)
        if shot=='T2':cam((150,-250,120),(0,0,-5),32,None)
        elif shot=='T3':cam((60,-230,-190),(0,0,-20),24,None)
        else:cam((1.6,-46,1.7),(-1,0,5),26,None)
elif shot in('T5','T6'):
    N1['full']=1;langit();box('lt',(0,0,-1),(600,600,2),mat('ltt',(.90,.085,.13),.4),0);G=Lalat(1.);shot=='T6' and G.kota()
    def upd(t):
        G.pose(t,mata=dict(look=(.3*sn(t),-.1),miring=.0 if t<.5 else .35,kelopak=.1 if t<.5 else .3,pupil=.8 if t<.5 else .93));G.sayap(.12,.55) if t<.5 else G.kepak(t);cam((-62,-105,42),(-4,0,20),38,None) if shot=='T5' else cam((-75,-95,92),(0,18,24),36,None)
elif shot=='T90':   # gambar thumbnail
    K=panggung(orang=0,b=.76,kunci=1);G=Lalat(.72);h=kamu();lm((1.3,-43.2,2.6),(.1,-41,1.3),55,1.4);KB['sun'].data.energy=3.4
    def upd(t):
        G.e.location=(-.3,22 if t<.1 else 32,9.5 if t<.1 else 13);G.pose(.3,gantung=.8,kepala=(.10,0,.06),mata=dict(look=(0,-.30),pupil=.84,kelopak=.26,miring=-.32,bawah=.05),belalai=.6);G.kepak(.3)
        taruh_(h,.04,-41.35,.05,.08);aksi(h,'takut',.5,0,jaw=1.0,melotot=1.15);cam((0,-42.95,1.22),(0,-41.35,1.66),23,None)
