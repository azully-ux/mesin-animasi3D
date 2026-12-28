CEPAT.update(dict(A1=[(0,1)]))
sh=shot
EL=lambda h:(V(h.eyeC[0])+V(h.eyeC[1]))/2
def nunduk(h,b):   # minta maaf, telapak rapat
    p=dasarp(h);p['spine']=(b,0,0);p['neck']=(.1*b,0,0);p['head']=(-.35*b,0,0);s_,c_=sn(b),cs(b);z=(0,-.33-.24*s_,1.30-.30*s_);p['hand.L']=((.022,z[1],z[2]),(1,.3,-.5),(-.05,-.35,1),(-1,0,0));p['hand.R']=((-.022,z[1],z[2]),(-1,.3,-.5),(.05,-.35,1),(1,0,0));p['curl.L']=p['curl.R']=.03;return p
UK,UG=-.52,.42
MOB=[('angkot',(.05,.32,.62),-1.75,-3.,4.5),('mobil',(.75,.76,.78),1.55,17.,-3.)]
# ---------- A : manggil, nengok ---------- (dan Z: keulang lagi)
if sh[0] in 'AZ':
    jalanan(lalu=MOB,sd=5 if sh[0]=='A' else 5);P_=mc();G_=gondrong() if sh[0]=='A' or sh in('Z1','Z2') else mbak()
    if sh=='Z4':J_=gondrong()
if sh in('A1','Z1'):
    def ps(t):
        k=ez(t/1.05);taruh(P_,-1.12+(UK+1.12)*k,.02,1.30);g=1-ez((t-.75)/.3);p=jalankaki(P_,2*pi*t*1.75,.27*g) if g>.02 else dasarp(P_);b=ez((t-.55)/.35)
        q=lambaian(P_,dict(p),t,'.R',11,.7,-.06);p['hand.R']=lp(p['hand.R'],q['hand.R'],b);p['curl.R']=.1;putarkepala(P_,p,-.25,.02);P_.pose(p);P_.eks('datar' if sh=='A1' else 'sok');taruh(G_,UG,.05,2.55);p=dasarp(G_);putarkepala(G_,p,.16*sn(t*3.2),-.05);G_.pose(p);kam((.02+.05*t,-2.75,1.58),(-.08,.05,1.24),36)
    upd=main(ps,[(G_,dict(angin=hembus((.9,.1,.25),[(-1,.5,9,1)],1.6)))])
if sh in('A2','Z2'):
    def ps(t):
        taruh(P_,UK,.02,.95);k=ez(t/.12);p=dasarp(P_);corong(P_,p,'.L',k);p['spine']=(.12*k,0,0);putarkepala(P_,p,.05,-.05*k);P_.pose(p);eksp(P_,t,[(0,'datar' if sh=='A2' else 'sok'),(.10,'girang')]);taruh(G_,UG+.12,.0,2.55);G_.pose(dasarp(G_));kam((.05,-1.72,1.60),(-.33,.0,1.48),40)
    upd=main(ps,[(G_,{})])
if sh in('A3','Z3'):
    def ps(t):
        taruh(P_,UK-.25,.02,1.3);p=dasarp(P_);lambaian(P_,p,0,'.R',0,0,-.06);P_.pose(p);P_.eks('datar' if sh=='A3' else 'sok');k=ez((t-.28)/.62);z=1. if sh=='A3' else 1.;r=2.55-(.62 if sh=='A3' else 1.55)*k;taruh(G_,UG-.12,.05,r);p=dasarp(G_);putarkepala(G_,p,-(.10 if sh=='A3' else .95)*k,-.10*sn(pi*k));G_.pose(p)
        if sh=='Z3':G_.eks('lirik')
        else:G_.eks('kaget')
        kam((.02,-1.62,1.60),(.26,.03,1.44),41)
    upd=main(ps,[(G_,dict(berat=6.5,angin=hembus((-1.6,-.3,.5),[(.30,.25,.95,.3)],3.2)))])
if sh=='A4':
    TA=WK.get('A4',.5);TPK=WK.get('A4P',1.5)
    def ps(t):
        k=ez((t-TA+.38)/.34);q=ez((t-TPK+.10)/.16);l=t-TPK-.10;hp=sum(h_*max(0,1-((l-c_)/.15)**2) for c_,h_ in((.15,.075),(.52,.095)));taruh(G_,.0,.05,2.0-1.8*k-.45*q);p=dasarp(G_);e=G_.eyeC[0].z;o_=EL(G_)
        r0=p['root'];p['root']=((r0[0][0],r0[0][1],r0[0][2]+hp),r0[1])
        for f_ in('.L','.R'):x_=p['foot'+f_];p['foot'+f_]=((x_[0][0],x_[0][1],x_[0][2]+hp*.9),)+tuple(x_[1:])
        p['hand.R']=lp(p['hand.R'],((-.075,o_.y-.075,e-.215+hp),(-1,.3,-.7),(.45,.15,.9),(.2,.9,-.1)),q);p['curl.R']=(.5,.1,1.3,1.35,1.4) if q>.4 else p.get('curl.R',.3)
        putarkepala(G_,p,-.05*k*(1-q)+.38*q,-.03);p['head']=(p['head'][0],.17*q*sn(t*8.5+1),p['head'][2]);G_.pose(p);eksp(G_,t,[(0,'kaget'),(TPK-.02,MK4)]);taruh(P_,-3,0,0);P_.pose(dasarp(P_));z=ez((t-TA)/.12)*(1-.95*ez((t-TPK+.12)/.22));kam((-.05,-1.55+.42*z,e+.03),(0,.0,e-.055),44)
    MK4=os.environ.get('MK4','senyum');upd=main(ps,[(G_,dict(berat=8.,angin=hembus((-1.2,0,.3),[(-.1,.2,TA+.05,.25)],3.)))])
if sh=='A5':
    def ps(t):
        taruh(P_,UK,.02,.55);p=dasarp(P_);lambaian(P_,p,t,'.R',5,.45*(1-ez((t-.6)/.5)),-.05);putarkepala(P_,p,.10,.02);p['head']=(p['head'][0],.06*sn(t*3),p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'datar'),(.30,'kaku')]);taruh(G_,3,0,2);G_.pose(dasarp(G_));e=P_.eyeC[0].z;kam((-.20,-1.50,e+.04),(-.52,.0,e-.04),42)
    upd=ps;G_.rb.o.hide_render=True
if sh=='Z4':
    def ps(t):
        taruh(P_,UK,.02,.85);p=dasarp(P_);lambaian(P_,p,0,'.R',0,0,-.10);p['curl.R']=.3;putarkepala(P_,p,.10-.55*ez((t-1.05)/.35),.02);P_.pose(p);eksp(P_,t,[(0,'kaku'),(1.05,'lirik')]);taruh(G_,UG+.02,.05,-.75);p=dasarp(G_);putarkepala(G_,p,-.15,.03);G_.pose(p);G_.eks('lirik');taruh(J_,.02,1.35,-.10);p=dasarp(J_);pinggang(p,J_,'.R');putarkepala(J_,p,-.05,0);J_.pose(p);J_.eks('kaget');kam((-.05,-2.55,1.58),(-.05,.0,1.36),38)
    upd=main(ps,[(G_,{}),(J_,dict(angin=hembus((.7,0,.2),[(-1,.5,9,1)],1.5)))])
# ---------- B C D ----------
if sh in('B1','C2','C3','D1','D2','D3','D4','D5'):
    jalanan(lalu=[('mobil',(.62,.05,.05),-1.75,-2.,4.)] if sh=='B1' else MOB);P_=mc();G_=gondrong()
    def diam(du=0,rg=-.85,rp=1.05):taruh(P_,UK-du,0,rp);taruh(G_,UG+du,.04,rg)
if sh=='B1':
    def ps(t):diam(.02,-1.0,1.15);P_.pose(nunduk(P_,(.34+.30*sn(t*8.5-1.2))*ez(t/.3)));P_.eks('takut');p=dasarp(G_);putarkepala(G_,p,.10,.03);G_.pose(p);G_.eks('kaget');kam((-.05,-3.1,1.48),(-.05,.05,1.12),37)
    upd=main(ps,[(G_,{})])
if sh=='C2':
    TC=WK.get('C2',1.)
    def ps(t):
        diam(.0,-.95,1.0);k=ez((t-TC+.02)/.16);a=ez((t-.10)/.35);p=dasarp(P_);p['spine']=(-.06*a*(1-k)+.12*k,0,0);corong(P_,p,'.L',ez((t-TC+.25)/.25));putarkepala(P_,p,-.40*(1-a)+.06,-.05);P_.pose(p);eksp(P_,t,[(0,'datar'),(.35,'sok'),(TC+.02,'girang')]);p=dasarp(G_);G_.pose(p);G_.eks('kaget');kam((.10,-1.95,1.60),(-.28,.0,1.42),39)
    upd=main(ps,[(G_,{})])
if sh=='C3':
    TC=WK.get('C3',.97);TO=toa();DN=daunan(26,((-.3,2),(-.5,.6),(.6,1.9)))
    def ps(t):
        k=ez((t-TC+.03)/.12);n=k*(1-ez((t-TC-.72)/.2));diam(.16,-1.15,1.42);p=dasarp(P_);e=EL(P_);p['hand.R']=((-.045,e.y-.17,e.z-.185),(-1,.4,-.6),(.75,-.2,.55),(.1,1,.2) if 0 else (0,-1,.1));p['curl.R']=.85;pinggang(p,P_,'.L');p['spine']=(.14*k-.05*(1-k),0,0);putarkepala(P_,p,.02,-.04);p['head']=(p['head'][0],.02*sn(t*60)*n,p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'sok'),(TC,'tersinggung')]);up();M=kpM(P_);TO.matrix_world=M@MX.Translation(V((0,e.y-.135,e.z-.092)));TO.scale=(1.15,)*3
        p=dasarp(G_);p['spine']=(-.24*n,0,0);putarkepala(G_,p,.05+.05*sn(t*55)*n,-.12*n);G_.pose(p);eksp(G_,t,[(0,'kaget'),(TC+.03,'melotot')]);DN(t,TC+.02,5.5,.6);kam((.02,-2.75,1.50),(.05,.05,1.30),36)
    upd=main(ps,[(G_,dict(angin=hembus((8.5,.4,1.6),[(TC,.07,TC+.70,.3)],7.,.45)))])
if sh=='D1':
    def ps(t):
        diam(.10,-.30);e=EL(G_);q=dasarp(G_);k=ez((t-.05)/.35);q['hand.R']=lp(q['hand.R'],((-.05,e.y-.10,e.z-.235),(-1,.3,-.7),(.35,.15,.8),(.2,.9,.1)),k);q['curl.R']=(.1,.55,1.2,1.3,1.3);q['hand.L']=((-.06,-.22,1.10),(1,.5,-.5),(-1,-.1,.1),(0,1,0));putarkepala(G_,q,.02+.12*sn(t*3.0),-.05);q['head']=(q['head'][0],.15*k,q['head'][2]);G_.pose(q);p=dasarp(P_);P_.pose(p);P_.eks('datar');eksp(G_,t,[(0,'kaget'),(.28,'mikir')]);kam((.42,-1.62,1.62),(.50,.0,1.44),41)
    upd=main(ps,[(G_,{})])
if sh=='D2':
    TD2=WK.get('D2',.97)
    def ps(t):
        diam(-.02,-.75,1.10);k=ez((t-TD2+.25)/.35);j=ez((t-1.55)/.25);p=dasarp(P_);G=V((UG-.20,-.06,1.60+.05*sn(t*6)*(1-j)));raih(P_,p,'.R',tuple(G),(1,.15,.1),(0,.6,-1),k*(1-j),(.6,.0,1.2,1.3,1.3),.13);b=((-.24,-.36,1.32),(-1,.5,-.7),(.45,-1,.05),(1,.45,0));p['hand.R']=lp(p['hand.R'],b,j)
        if j>.5:p['curl.R']=(.0,1.15,1.15,1.15,1.15)
        putarkepala(P_,p,-.12-.30*j,-.02);p['head']=(p['head'][0],.10*j,p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'datar'),(TD2-.2,'mikir'),(1.60,'senyum')]);q=dasarp(G_);putarkepala(G_,q,.35*ez((t-1.1)/.3),.10*ez((t-1.1)/.3));G_.pose(q);eksp(G_,t,[(0,'mikir'),(TD2+.3,'kaget')]);kam((-.12,-2.15,1.58),(-.06,.0,1.36),39)
    upd=main(ps,[(G_,{})])
if sh=='D3':
    def ps(t):
        taruh(G_,.1,.04,-.10);p=dasarp(G_);k=ez((t-.35)/.3);p['hand.R']=lp(p['hand.R'],((-.04,-.17,1.30),(-1,.4,-.4),(.85,-.05,.35),(0,1,0)),k);putarkepala(G_,p,.0,.10*(1-k)-.12*k);p['head']=(p['head'][0],.14*k,0);G_.pose(p);taruh(P_,-3,0,0);P_.pose(dasarp(P_));eksp(G_,t,[(0,'kaget'),(.22,'melas'),(.58,'haru')]);e=G_.eyeC[0].z;kam((.06,-1.50,e+.02),(.1,.0,e-.06),42)
    upd=main(ps,[(G_,{})])
if sh=='D4':
    TK=WK.get('D4',.7);DN=daunan(20,((-1.5,2),(-.7,.5),(.8,2.)))
    def ps(t):
        taruh(P_,-.72,.35,.95);taruh(G_,.16,.0,-.05);p=dasarp(G_);pinggang(p,G_,'.L');pinggang(p,G_,'.R');kibasp(G_,p,t,TK,1,1.1,1.5);G_.pose(p);eksp(G_,t,[(0,'haru'),(TK-.25,'lesu'),(TK+.06,'senyum')]);k=ez((t-TK-.12)/.2);p=dasarp(P_);p['spine']=(-.16*k,0,0);p['hand.R']=lp(p['hand.R'],((-.16,-.34,1.52),(-1,.3,-.5),(.25,-.2,.95),(0,-1,.1)),k);P_.pose(p);eksp(P_,t,[(0,'senyum'),(TK+.15,'takut')]);DN(t,TK+.1,-4.5 if 0 else 4.2,.6);kam((.02,-2.25,1.50),(.02,.0,1.36),36)
    upd=main(ps,[(G_,dict(berat=5.6,angin=hembus((2.2,-.6,2.6),[(TK-.02,.12,TK+.75,.7)],2.6,.3)))])
if sh=='D5':
    DN=daunan(46,((-1.6,2),(-.7,.6),(1.,2.)));G_.rb.o.hide_render=True
    def ps(t):
        taruh(P_,-.02,.0,-.25);taruh(G_,4,0,0);G_.pose(dasarp(G_));k=ez(t/.14)*(1-ez((t-.85)/.2));s=sn(t*47)*k;p=dasarp(P_);p['spine']=(-.10*k,.16*k+.015*s,.0)
        for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=((s_*.30+.12*k+.02*s,-.18,1.02+.12*k),(s_*1,.5,-.5),(.6*k+s_*.2,-.5,-.3),(0,0,-1))
        putarkepala(P_,p,.20*k,-.10*k);p['head']=(p['head'][0],.22*k+.03*s,p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'takut'),(.78,'girang')]);DN(t,-.25,6.5,.3);e=P_.eyeC[0].z;kam((-.02,-1.62,e+.0),(.02,.0,e-.09),40)
    upd=ps
# ---------- E : semua orang manggil ----------
if sh=='E1':
    jalanan(sd=8,orang=1,lalu=[('angkot',(.05,.32,.62),-1.75,-1.,4.5)]);G_=gondrong();WR=warga([('ibu_dadah',-1.25,1.05,.15),('parkir_dadah',-.45,1.30,.0),('tante_dadah',.45,1.05,-.1),('ayah_dadah',1.25,1.25,-.2),('jual_dadah',2.1,1.0,-.3),('istri_dadah',-2.1,1.25,.3)]);[muka_(k,e) for k,e in(('ibu_dadah','girang'),('parkir_dadah','girang'),('tante_dadah','kaget'),('ayah_dadah','haru'),('jual_dadah','kaget'),('istri_dadah','girang'))]
    def ps(t):
        u=-.85+.52*t;taruh(G_,u,.25,.80);p=jalankaki(G_,2*pi*t*1.45,.24);p['spine']=(-.05,0,.05*sn(t*9));putarkepala(G_,p,-.35+.25*sn(t*2.4),-.10);G_.pose(p);eksp(G_,t,[(0,'lesu'),(1.35,'melotot'),(2.0,'senyum')]);goyang(WR,t,.045);kam((u*.75+.10,-2.95,1.42),(u*.80+.12,.2,1.27),35)
    upd=main(ps,[(G_,dict(berat=7.5,angin=hembus((-1.8,-.2,.6),[(-1,.5,9,1)],2.)))])
def kpar(sh_,df=1.3):return WK.get(sh_,df)
if sh=='E2':
    jalanan(sd=5,lalu=MOB);G_=gondrong();K_=parkiran();TK=kpar(sh);DN=daunan(30,((-1.2,2),(-.6,.6),(.7,2.)))
    def ps(t):
        taruh(G_,-.46,.0,.42);p=dasarp(G_);kibasp(G_,p,t,TK,1,1.05,1.2);putar=0;G_.pose(p);eksp(G_,t,[(0,'lesu'),(TK-.1,'lesu'),(TK+.06,'senyum')]);k=ez((t-TK-.12)/.18);b=ez((t-.45)/.25);taruh(K_,.52,.10,-.75);p=dasarp(K_);corong(K_,p,'.R',b*(1-k));p['spine']=(-.20*k,0,0)
        for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=lp(p['hand'+q_],((s_*.12,-.03,K_.top-.055),(s_*1,.3,0),(-s_*.75,.0,.5),(-s_*.5,0,-1)),ez((t-TK-.42)/.2))
        putarkepala(K_,p,-.12,-.10*k);K_.pose(p);eksp(K_,t,[(0,'datar'),(.80,'girang'),(TK+.12,'bingung')])
        if t<TK+.13:pasangtopi(K_)
        else:
            q=t-TK-.13;K_.tp.location=W(.56+2.1*q,.1-.75*q,1.70+2.3*q-1.9*q*q);K_.tp.rotation_euler=(9*q,5*q,7*q)
        DN(t,TK+.02,5.5,.6);kam((-.02,-2.45,1.52),(.02,.0,1.40),36)
    upd=main(ps,[(G_,dict(berat=6.,angin=hembus((3.2,-.4,2.2),[(TK-.02,.12,TK+.65,.5)],3.,.35)))])
if sh=='E3':
    jalanan(sd=11,lalu=MOB);G_=gondrong();I_=ibuwarung();MJ_=meja_goreng();MJ_.location=W(.42,.55);TK=kpar(sh);DN=daunan(16,((-1.2,2),(-.6,.6),(.7,2.)));GR_=[]
    for o in list(MJ_.children):
        if o.type=='EMPTY' and len(o.children)>1 and o.location.z>.87:GR_.append(o)
    R_=random.Random(5);GR0=[(o.location.copy(),o.rotation_euler.copy(),[R_.random() for _ in range(7)]) for o in GR_]
    def ps(t):
        taruh(G_,-.52,.02,.70);p=dasarp(G_);kibasp(G_,p,t,TK,1,1.08,1.2);G_.pose(p);eksp(G_,t,[(0,'lesu'),(TK+.06,'senyum')]);k=ez((t-TK-.12)/.18);taruh(I_,.48,1.12,-.35);p=dasarp(I_);corong(I_,p,'.R',ez((t-.40)/.25)*(1-k));p['spine']=(-.15*k,0,0)
        for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=lp(p['hand'+q_],((s_*.40,-.20,1.45),(s_*1,.4,-.4),(s_*.4,-.3,.9),(0,-1,.1)),k)
        putarkepala(I_,p,-.15,-.03);I_.pose(p);I_.eks('kaget')
        for o,(l,r,a) in zip(GR_,GR0):
            q=max(0,t-TK-.10-a[0]*.28);d=V((1.0+2.1*a[1],-1.3*a[2]+.25,1.5+2.1*a[3]))*q;o.location=l+d+V((0,0,-1.55*q*q));o.rotation_euler=(r.x+9*a[4]*q,r.y+9*a[5]*q,r.z+5*q);o.scale=(1.25+.35*min(1,q*2),)*3
        DN(t,TK+.02,5.5,.6);kam((-.02,-2.75,1.55),(.06,.2,1.27),36)
    upd=main(ps,[(G_,dict(berat=6.,angin=hembus((3.4,-.3,2.2),[(TK-.02,.12,TK+.65,.5)],3.,.35)))])
if sh=='E4':
    rumahan();G_=gondrong();I_=istrinya();TK=kpar(sh);DN=daunan(40,((-1.4,2),(-1.2,.9),(.5,2.2)));JM=[(kaosj(c,.95,cl),u) for u,c,cl in((-1.55,(.92,.92,.90),0),(-.72,(.90,.60,.05),0),(.08,(.12,.42,.18),1),(.86,(.85,.20,.45),0),(1.62,(.12,.16,.35),1))];tali((-2.4,.45),(2.4,.45),2.10,.03);R_=random.Random(3);JR=[[R_.random() for _ in range(6)] for _ in JM]
    def ps(t):
        taruh(G_,-.50,-.35,.55);p=dasarp(G_);kibasp(G_,p,t,TK,1,1.12,1.3);G_.pose(p);eksp(G_,t,[(0,'lesu'),(TK+.06,'senyum')]);k=ez((t-TK-.12)/.18);taruh(I_,.50,-.28,-.70);p=dasarp(I_);corong(I_,p,'.R',ez((t-.35)/.25)*(1-k));p['spine']=(-.16*k,0,0)
        for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=lp(p['hand'+q_],((s_*.13,-.20,1.44),(s_*1,.4,-.4),(-s_*.25,.1,.95),(-s_*.9,.3,0)),k)
        putarkepala(I_,p,-.10,-.02);I_.pose(p);eksp(I_,t,[(0,'senyum'),(.70,'girang'),(TK+.12,'senyum')])
        for (o,u),a in zip(JM,JR):
            t0=TK+.10+.30*a[0]+.05*(u+1.5);q=max(0,t-t0);g_=ez((t-TK)/.2);o.location=W(u+(1.6+2.4*a[1])*q,.45-(.5+1.8*a[2])*q,2.08+(1.1+1.4*a[3])*q-1.0*q*q);o.rotation_euler=(-.55*g_*(q<=0)+.12*sn(t*3+u)-(3+5*a[4])*q,2.5*a[5]*q,3*q*(a[4]-.3))
        DN(t,TK+.02,6.,.7);kam((-.02,-3.15,1.52),(.02,.0,1.40),36)
    upd=main(ps,[(G_,dict(berat=5.5,angin=hembus((3.8,-.3,2.6),[(TK-.02,.12,TK+.75,.5)],3.2,.35)))])
# ---------- F : makin kenceng ----------
if sh=='F1':
    jalanan(sd=5,lalu=MOB);G_=gondrong();WR=warga([('parkir_dadah',-.82,.75,.35),('tante_dadah',.80,.80,-.35),('ayah_dadah',-1.6,1.2,.4),('ibu_dadah',1.55,1.25,-.4)]);[muka_(k,e) for k,e in(('ibu_dadah','girang'),('parkir_dadah','girang'),('tante_dadah','kaget'),('ayah_dadah','haru'))];DN=daunan(40,((-1.6,2),(-.95,-.35),(.7,2.)))
    def ps(t):
        taruh(G_,.0,-.05,.0);p=dasarp(G_);pinggang(p,G_,'.L');pinggang(p,G_,'.R')
        for i in range(3):
            t0=.48+.70*i
            if t0-.42<=t<t0+.28 or (i==2 and t>=t0-.42):kibasp(G_,p,t,t0,(1,-1,1)[i],.95,.75)
        G_.pose(p);eksp(G_,t,[(0,'lesu'),(.50,'senyum'),(1.0,'lesu'),(1.2,'senyum'),(1.7,'lesu'),(1.9,'girang' if 0 else 'haru')]);goyang(WR,t,.05);DN(t,.40,5.,.5);kam((.0,-2.65+.1*t,1.42),(.0,.05,1.36),36)
    upd=main(ps,[(G_,dict(berat=7.,angin=gab(hembus((2.5,0,1.6),[(.45,.1,.8,.2),(1.85,.1,2.3,.3)],3.),hembus((-2.5,0,1.6),[(1.15,.1,1.5,.2)],3.))))])
if sh in('F2','F3'):
    jalanan(sd=5,lalu=[]);G_=gondrong();P_=mc()
if sh=='F2':
    K_=parkiran(0);DN=[daunan(40,((-2.5,2),(-.9,1.2),(.2,2.6)),i) for i in(1,2)];OB=[];b1=motors((.80,.80,.78));b1.location=(0,0,0)
    kp=emp();kj=mat('krsj',(.10,.35,.62),.4);box('kp',(0,0,0),(.42,.40,.04),kj,.015,par=kp);box('ks',(0,.2,.28),(.42,.04,.52),kj,.015,par=kp);[box('kk',(p_,q_,-.20),(.04,.04,.38),kj,.005,par=kp) for p_ in(-.17,.17) for q_ in(-.16,.16)]
    km=kaosj((.95,.60,.05));tg=topilepas(K_,(.95,.62,.03));bk=[bakwan(i+1) for i in range(5)];gl=galon();em_=emp();cyl('ebr',(0,0,0),.13,.26,mat('ebr',(.85,.10,.08),.4),r2=.17,par=em_)
    OB=[(b1,1.55,1.45,.4,3.0,(.5,.9,2.),1.),(kp,1.15,2.15,2.2,3.6,(3,2,4),1.),(km,1.2,1.75,4.0,3.9,(2,3,3),1.),(tg,.85,2.05,5.2,4.6,(4,5,3),1.),(gl,1.3,.85,3.1,3.4,(2,4,2),1.),(em_,1.05,.62,.9,4.2,(4,2,3),1.)]+[(b,.75+.08*i,1.0+.27*i,i*1.3,5.0+.2*i,(5,4,3),2.2) for i,b in enumerate(bk)]
    for x in OB:MV.append(x[0])
    WR=warga([('tante',1.35,1.25,-.4),('ibu',-1.45,1.2,.4)]);muka_('tante','kaget');muka_('ibu','maksa')
    def ps(t):
        k=ez(t/.55);w=2*pi*(1.5*t+.35*t*t);taruh(G_,.0,.0,.0);p=dasarp(G_)
        for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=((s_*(.42+.10*k),-.05,1.06+.22*k),(s_*1,.4,-.4),(s_*.9,-.3,.1),(0,-.3,-1));p['curl'+q_]=.2
        p['neck']=(.24*k*cs(w),.20*k*sn(w),0);p['head']=(.28*k*cs(w),.24*k*sn(w),0);p['spine']=(.10*k*cs(w),.08*k*sn(w),0);p['root']=((0,0,.10*ez((t-1.9)/1.0)),(0,0,0));G_.pose(p);eksp(G_,t,[(0,'senyum'),(1.2,'melotot'),(1.75,'girang' if 0 else 'haru')])
        r_=ez((t-.4)/1.2)
        for o,r,z,f,w_,sp,s in OB:
            if o is b1:o.location=W(.9*cs(f-1.9*t),1.55+.35*sn(f-1.9*t),.05+2.75*r_);o.rotation_euler=(.5*r_*sn(t*2),.7*r_*sn(t*1.6),2.2*t);continue
            orbit(o,t*1.,r*(1.6-.6*r_),.05+(z-.05)*r_+.10*sn(t*3+f),f,w_,tuple(q*r_ for q in sp),1.,s)
        [d(t,-.1+.9*i,6.5,.6) for i,d in enumerate(DN)];j=ez((t-.7)/.5);taruh(P_,-.98-.10*j,.62,.55);p=dasarp(P_);p['spine']=(-.10*j,-.22*j,0)
        for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=lp(p['hand'+q_],((s_*.16,-.02,P_.top+.02),(s_*1,.3,0),(-s_*.6,0,.3),(0,0,-1)),j)
        P_.pose(p);eksp(P_,t,[(0,'girang'),(.8,'takut')]);taruh(K_,.98+.12*j,.62,-.5);p=dasarp(K_);p['spine']=(-.12*j,.20*j,0)
        for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=lp(p['hand'+q_],((s_*.36,-.20,1.50),(s_*1,.4,-.4),(s_*.4,-.3,.9),(0,-1,.1)),j)
        K_.pose(p);eksp(K_,t,[(0,'girang'),(.75,'bingung')]);goyang(WR,t,.03+.05*j,(-.10*j,0));kam((.0,-3.75+.12*t,1.05),(.0,.1,1.30),33)
    upd=main(ps,[(G_,dict(berat=4.,rapat=.05,angin=pusar([(.05,.5,9,1)],6.5,7.,1.7,2.6)))])
if sh=='F3':
    DN=[daunan(40,((-2.2,2),(-.7,.8),(.4,2.3)),i) for i in(1,2)];TL=cyl('tgh',W(-.62,.05,1.8),.055,3.6,mat('tgm',(.62,.62,.60),.5,metal=.3));SD_=emp();SD0=sandal(par=SD_);G_.rb.o.hide_render=True
    def ps(t):
        taruh(G_,6,0,0);G_.pose(dasarp(G_));p=dasarp(P_);fz=P_.H['foot.L'].z;w=sn(t*13);z=P_.top
        p['hand.L']=((.075,-.035,z+.17),(1,.2,-.1),(-.6,-.5,.3),(-.3,.2,1) if 0 else (0,1,.1));p['hand.R']=((-.075,-.035,z+.30),(-1,.2,-.1),(.6,-.5,.3),(0,1,.1));p['curl.L']=p['curl.R']=.95
        p['foot.L']=((.09+.03*w,.05+.10*w,fz+.03),(.1,-1,0),(.9,0,0));p['foot.R']=((-.09+.03*w,.05-.10*w,fz+.03),(-.1,-1,0),(.9,0,0));p['spine']=(-.10+.05*w,0,.0);p['neck']=(-.10,0,0);p['head']=(-.12,.0,-.55+.06*w);P_.pose(p);P_.eks('takut')
        L_=z+.235;f=.05*sn(t*9)
        # badan rebahan di udara: kepala ke tiang (kiri), kaki ke kanan
        M=MX.Translation(W(-.62,-.02,1.52))@MX.Rotation(TP['r'],4,'Z')@MX.Rotation(-pi/2+.10+f,4,'Y')@MX.Rotation(-pi*.5*0,4,'Z')@MX.Translation(V((0,0.03,-L_)));P_.o.matrix_world=M;P_.uv=(0,0,0);[d(t,-.7+.55*i,7.5,.2) for i,d in enumerate(DN)];q=max(0,t-.45);SD_.location=W(.95+3.*q,-.1,1.45+.6*q);SD_.rotation_euler=(9*q,7*q,0);SD_.scale=(1.2,)*3;kam((.12,-2.75,1.50),(.14,.0,1.44),35)
    upd=ps
# ---------- G : mati lampu ----------
if sh in('G1','G2','G3','G4','G5','G6','H1','H2'):
    rumahan();P_=mc()
if sh=='G1':
    G_=None;LB=lampugantung(v=-.1,z=2.42);TM=WK.get('G1',2.1);KP,KB=kipasangin();KP.location=W(.05,-.75,0);K_=parkiran(0);I_=ibunya();A_=ayahnya()
    def ps(t):
        on=1 if t<TM or TM+.10<t<TM+.17 else 0;LB['Emission Strength'].default_value=6.*on;LB['Base Color'].default_value=(1,.80,.35,1) if on else (.20,.17,.12,1);q=max(0,t-TM);KB.rotation_euler=(0,(t*31 if t<TM else TM*31+31*.35*(1-math.exp(-q/.35))),0)
        for i,(h,u,v,r) in enumerate(((P_,-.62,.10,.35),(K_,.62,.12,-.35),(I_,-1.25,.55,.5),(A_,1.25,.55,-.5))):
            taruh(h,u,v,r);p=dasarp(h);b=ez((t-TM-.10)/.25);p['spine']=(.05-.03*b,0,.02*sn(t*2+i));putarkepala(h,p,(.0,-.05,.05,-.05)[i]*(1-b),.10*(1-b)-.42*b);h.pose(p)
        eksp(P_,t,[(0,'girang'),(TM+.08,'mikir')]);eksp(K_,t,[(0,'girang'),(TM+.08,'bingung')]);eksp(I_,t,[(0,'girang'),(TM+.08,'mikir')]);eksp(A_,t,[(0,'haru'),(TM+.08,'melotot')]);kam((.0,-3.6,1.50),(.0,.1,1.42),35)
    upd=ps
if sh=='G2':
    FN=[kipasangin() for _ in range(3)];K_=parkiran(0);I_=ibunya();KRT=[(h,keringat(h,9)) for h in(P_,)] if 0 else []
    for (e,b),u in zip(FN,(-.72,.0,.72)):e.location=W(u,-.95,0);e.rotation_euler=(0,0,.25*u)
    def ps(t):
        for i,(e,b) in enumerate(FN):q=max(0,t-.25-.28*i);b.rotation_euler=(0,(t*26 if q<=0 else (.25+.28*i)*26+26*.42*(1-math.exp(-q/.42)))+i,0)
        for i,(h,u,v,r) in enumerate(((K_,-.72,.0,.10),(P_,.0,.05,.0),(I_,.74,.0,-.10))):
            taruh(h,u,v,r);p=dasarp(h);b=ez((t-.45-.25*i)/.6);p['spine']=(.05+.16*b,0,.03*sn(t*2+i));putarkepala(h,p,0,.05+.10*b);p['head']=(p['head'][0],.16*b*(1 if i%2 else -1),0);w=.05*sn(t*17);p['hand.R']=lp(p['hand.R'],((-.16+w,-.27,1.40),(-1,.4,-.6),(.2,-.1,1),(.4,1,0)),b);p['curl.R']=.05;h.pose(p)
        eksp(K_,t,[(0,'girang'),(.40,'bingung'),(.85,'lesu')]);eksp(P_,t,[(0,'girang'),(.62,'kaku'),(1.05,'sedih')]);eksp(I_,t,[(0,'girang'),(.88,'maksa')]);kam((.0,-3.15,1.50),(.0,.0,1.22),37)
    upd=ps
if sh=='G3':
    def ps(t):
        taruh(P_,.0,-.2,.12);p=dasarp(P_);k=ez((t-.12)/.25);p['hand.R']=lp(p['hand.R'],((-.20,-.40,1.36),(-1,.5,-.7),(.05,-.35,.95),(0,-1,.1)),k);p['curl.R']=.05;putarkepala(P_,p,-.10,-.08*k);p['head']=(p['head'][0],.10*k,p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'sedih'),(.16,'sok')]);e=P_.eyeC[0].z;kam((-.05,-1.80,e+.02),(-.03,-.2,e-.10),40)
    upd=ps
if sh=='G4':
    G_=gondrong();TK=WK.get('G4',1.1);K_=parkiran(0);I_=ibunya()
    def ps(t):
        taruh(P_,-.42,-.75,.72);k=ez((t-TK+.22)/.22);p=dasarp(P_);corong(P_,p,'.L',k);p['spine']=(.10*k,0,0);putarkepala(P_,p,.08,-.05*k);P_.pose(p);eksp(P_,t,[(0,'sok'),(TK,'girang')]);j=ez((t-TK-.10)/.35);taruh(G_,.52,.95,2.6-2.75*j);p=dasarp(G_);pinggang(p,G_,'.L');pinggang(p,G_,'.R');putarkepala(G_,p,-.05*j,-.05);G_.pose(p);G_.eks('lesu');kam((.05,-3.0,1.50),(.05,.0,1.36),37)
        for i,(h,u,v,r) in enumerate(((K_,-1.25,.35,.7),(I_,1.45,.25,-.6))):taruh(h,u,v,r);p=dasarp(h);p['spine']=(.18,0,0);putarkepala(h,p,0,.05);h.pose(p)
        K_.eks('lesu');I_.eks('maksa')
    upd=main(ps,[(G_,dict(berat=6.,angin=hembus((-2.4,-.4,1.2),[(TK+.08,.2,9,1)],2.8)))])
if sh=='G5':
    G_=gondrong();DN=daunan(40,((-2.2,2),(-.9,1.),(.5,2.2)));K_=parkiran(0);I_=ibunya();A_=ayahnya()
    def ps(t):
        taruh(G_,-.50,-.55,.85);p=dasarp(G_);pinggang(p,G_,'.L');pinggang(p,G_,'.R')
        for i in range(2):
            t0=.36+1.0*i
            if t0-.42<=t<t0+.58 or i==1 and t>t0-.42:kibasp(G_,p,t,t0,(1,-1)[i],1.,.95)
        putar=0;G_.pose(p);eksp(G_,t,[(0,'lesu'),(.40,'senyum')]);b=ez((t-.42)/.35)
        for i,(h,u,v,r) in enumerate(((P_,.30,-.25,-.75),(K_,.78,.15,-.70),(I_,1.12,-.35,-.80),(A_,.12,.55,-.55))):
            taruh(h,u,v,r);p=dasarp(h);p['spine']=(.10*(1-b)-.10*b,.03*sn(t*3+i)*b,0);putarkepala(h,p,.0,.10*(1-b)-.20*b);p['head']=(p['head'][0],.10*b*(1 if i%2 else -1),0)
            for q_,s_ in(('.R',-1),('.L',1)):p['hand'+q_]=lp(p['hand'+q_],((s_*.46,-.10,1.12+.04*sn(t*5+i)),(s_*1,.5,-.4),(s_*.8,-.5,.1),(0,-1,.3)),b);p['curl'+q_]=.12
            h.pose(p)
        eksp(P_,t,[(0,'sedih'),(.45,'girang')]);eksp(K_,t,[(0,'lesu'),(.50,'girang')]);eksp(I_,t,[(0,'maksa'),(.50,'girang')]);eksp(A_,t,[(0,'lesu'),(.50,'haru')]);DN(t,.30,4.8,.5);kam((.16,-3.85,1.52),(.20,-.1,1.25),36)
    upd=main(ps,[(G_,dict(berat=5.5,angin=hembus((3.2,.2,2.2),[(.30,.14,1.0,.3),(1.4,.14,3,.3)],3.,.35)))])
if sh=='G6':
    G_=gondrong();tikar(-.72,.12,1.35,1.5);tikar(.78,.12,1.35,1.5,((.05,.30,.42),(.88,.86,.78)));DN=daunan(26,((-2.2,2),(-1.2,.6),(.4,2.)));WR=warga([('parkir_sila',-1.08,-.12,.25),('jual_sila',-.42,-.20,.12),('temen_sila_kipas',1.10,-.15,-.25),('ayah_sila',.46,.50,-.05),('ibu',-.95,1.05,.15),('tante',.95,1.05,-.15),('istri',.0,1.12,.0)]);[muka_(k,e) for k,e in(('parkir_sila','girang'),('jual_sila','kaget'),('temen_sila_kipas','girang'),('ayah_sila','haru'),('ibu','girang'),('tante','kaget'),('istri','girang'))]
    def ps(t):
        taruh(P_,.40,-.25,-.08);p=sila(P_);b=1;p['spine']=(-.02,.04*sn(t*3),0);putarkepala(P_,p,0,-.12);P_.pose(p);P_.eks('girang');goyang(WR,t,.03);taruh(G_,-.10,-1.75,pi-.1);p=dasarp(G_);pinggang(p,G_,'.L');pinggang(p,G_,'.R')
        for i in range(3):
            t0=.25+.85*i
            if t0-.42<=t<t0+.43:kibasp(G_,p,t,t0,(1,-1,1)[i],.85,.8)
        G_.pose(p);DN(t,-.2,3.5,.3);kam((.25,-4.35,1.95),(.02,.0,.92),34)
    upd=main(ps,[(G_,dict(berat=6.,angin=gab(hembus((2.6,1.0,1.5),[(.2,.1,.6,.2),(1.9,.1,2.6,.2)],3.),hembus((-2.6,1.,1.5),[(1.05,.1,1.5,.2)],3.))))])
if sh=='H1':
    G_=gondrong()
    def ps(t):
        taruh(P_,-.30,-.40,.12);taruh(G_,.36,-.30,-.15);p=dasarp(P_);p['hand.R']=((.10,-.235,1.17),(-1,.3,-.7),(1,.05,.12),(0,1,0));p['hand.L']=((-.10,-.205,1.21),(1,.3,-.7),(-1,.05,.05),(0,1,0));p['curl.R']=p['curl.L']=.25;n=.10*max(0,sn(t*7.5))*(t>.6);putarkepala(P_,p,-.05,-.04+n);P_.pose(p);eksp(P_,t,[(0,'datar'),(1.25,'sok')]);p=dasarp(G_);pinggang(p,G_,'.L');putarkepala(G_,p,.30*ez((t-.5)/.4),-.03+n*.8);G_.pose(p);eksp(G_,t,[(0,'kaget'),(1.35,'senyum')]);kam((-.02,-2.45,1.55),(.02,-.3,1.38),39)
    upd=main(ps,[(G_,dict(angin=hembus((.9,0,.3),[(-1,.5,9,1)],1.8)))])
if sh=='H2':
    G_=gondrong();TK=1.45;WR=warga([('ibu_sorak',-1.05,.45,.25),('parkir_sorak',-.52,.85,.1),('tante_tepuk',1.12,.40,-.25),('ayah_tepuk',.62,.90,-.1),('istri_sorak',.05,1.05,.0)]);[muka_(k,e) for k,e in(('ibu_sorak','girang'),('parkir_sorak','girang'),('tante_tepuk','kaget'),('ayah_tepuk','haru'),('istri_sorak','girang'))]
    sp=emp(W(0,.62,2.42));box('sp',(0,0,0),(2.9,.03,.50),mat('spk',(.80,.05,.05),.7),0,par=sp);teks('PAHLAWAN KAMPUNG',(0,-.022,-.0),.245,mat('spkt',(1,.95,.55),.6,emit=.15),par=sp);MD=emp();em=mat('mdl',(.95,.68,.12),.2,metal=1.);cyl('md',(0,0,0),.055,.012,em,rot=(pi/2,0,0),par=MD);[box('mp',(s_*.047,.008,.115),(.022,.004,.24),mat('mpt',(.85,.06,.05),.6),0,rot=(0,s_*.36,0),par=MD) for s_ in(-1,1)];MV.append(MD)
    def ps(t):
        taruh(P_,-.24,-.50,.08);taruh(G_,.42,-.35,-.20);p=dasarp(P_);pinggang(p,P_,'.L');p['hand.R']=((-.24,-.36,1.30),(-1,.5,-.7),(.45,-1,.05),(1,.45,0));p['curl.R']=(.0,1.15,1.15,1.15,1.15);p['spine']=(-.05,0,0);putarkepala(P_,p,.0,-.06);P_.pose(p);eksp(P_,t,[(0,'senyum')]);up();a=(P_.o.matrix_world@P_.pm['spine01']).translation;MD.location=P_.o.matrix_world@V((0,-.165,1.20));MD.rotation_euler=(-.12,0,P_.o.rotation_euler.z)
        p=dasarp(G_);pinggang(p,G_,'.L');kibasp(G_,p,t,TK,-1,.9,1.2);G_.pose(p);eksp(G_,t,[(0,'haru'),(TK+.05,'senyum')]);goyang(WR,t,.05);kam((.02,-3.25,1.42),(.04,.0,1.45),35)
    upd=main(ps,[(G_,dict(berat=6.,angin=hembus((-2.8,-.3,2.0),[(TK-.02,.12,TK+.7,.5)],3.)))])
# ---------- gambar thumbnail (bukan bagian video) ----------
if sh in('TN','TM'):
    jalanan(sd=5,lalu=[]);P_=mc();G_=gondrong();DN=daunan(34,((-1.6,2),(-.9,.8),(.9,2.1)));kn=1 if sh=='TN' else -1
    def ps(t):
        taruh(P_,-.27,-.16,.30);p=dasarp(P_)
        putarkepala(P_,p,-.05,-.02);p['head']=(p['head'][0],-.10,p['head'][2]);P_.pose(p);P_.eks('kaku')
        taruh(G_,.25,.02,-.12);p=dasarp(G_);e=G_.eyeC[0].z;o_=EL(G_);p['hand.R']=((-.075,o_.y-.075,e-.215),(-1,.3,-.7),(.45,.15,.9),(.2,.9,-.1));p['curl.R']=(.5,.1,1.3,1.35,1.4);pinggang(p,G_,'.L');putarkepala(G_,p,-.10,-.04);p['head']=(p['head'][0],.14,p['head'][2]);G_.pose(p);G_.eks('senyum');DN(t,.6,-3.5*-kn,.4);kam((.0,-1.72,1.56),(.0,.0,1.585),38)
    upd=main(ps,[(G_,dict(berat=3.,angin=hembus((kn*6.,-1.2,4.2),[(0,.3,9,1)],5.,.25)))])
