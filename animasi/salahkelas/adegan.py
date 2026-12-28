CEPAT.update(dict(A1=[(0,47)],A2=[(0,14)],B1=[(0,80)],C2=[(0,12)],D2=[(12,36)],E1=[(0,10)],E2=[(0,10)],E3=[(0,10)],E4=[(0,10)],E5=[(0,10)],F1=[(0,14)],G1=[(8,24)],H1=[(0,47)],I1=[(26,58)],I2=[(0,20)],Z1=[(0,27)],Z2=[(0,14)],Z3=[(0,16)]))
sh=shot
KR,TM,BG,JL,WL,KT,XT=KUR,(.35,-.30),(-.35,1.05),(.35,1.05),(1.75,1.05),(1.75,-.30),(-2.35,-.30)
def putarkepala(h,p,rz,rx=0,nz=.45):p['neck']=(rx*.4,0,rz*nz);p['head']=(rx*.6,0,rz*(1-nz));return p
def dud(h,uv,rz=0,**k):taruh(h,uv[0],uv[1],rz);return dudukk(h,**k)
def lepas(h):taruh(h,0,40,0);h.pose(dasarp(h))
def tglk(h):return (V(h.eyeC[0])+V(h.eyeC[1]))/2-V((0,0,h.H['upperleg01.L'].z-.555))   # mata saat duduk (lokal)
def acung(h,p,k,t=0,q='.R',jari=0,tg=.13):   # angkat tangan sambil duduk
    s=-1 if q=='.R' else 1;e=tglk(h);w=.02*sn(t*9);p['hand'+q]=lp(p['hand'+q],((s*(.27+w),-.06,e.z+tg),(s*1,.3,-.4),(w*2,-.05,1),(0,-1,0)),k);p['curl'+q]=(.9,.0,1.2,1.3,1.3) if jari else lp(p['curl'+q],.08,k);return p
def pegangbuku(h,p,k=1.,z=.98,y=-.40,w=.20):   # dua tangan megang buku kebuka di depan dada
    for q,s in(('.L',1),('.R',-1)):p['hand'+q]=lp(p['hand'+q],((s*w,y+.05,z-.07),(s*1,.5,-.7),(-s*.35,-.25,.75),(-s*.6,.6,.2)),k);p['curl'+q]=lp(p['curl'+q],.55,k)
    return p
def dilokal(h,o,p,r=(0,0,0)):   # benda di ruang badan h
    from mathutils import Euler
    up();o.matrix_world=h.o.matrix_world@MX.Translation(V(p))@Euler(r).to_matrix().to_4x4()
def ditangan(h,o,q='.R',d=(0,0,0),r=(0,0,0)):up();o.location=kepal(h,q)+Wd(*d);o.rotation_euler=(r[0],r[1],r[2]+TP['r'])
PEM={'ktu':ketua,'tmn':temen_,'jlk':julak,'bng':bunga_,'wln':siswi}
DUD={'ktu':KT,'tmn':TM,'jlk':JL,'bng':BG,'wln':WL};DS={'ktu':'lesu','tmn':'datar','jlk':None,'bng':'lirik','wln':'datar'};MLT_={'ktu':'melotot','tmn':'bingung','jlk':None,'bng':'maksa','wln':'kaget'}
MR={}
def panggil(*L):
    for n in L:MR[n]=PEM[n]()
def kelasdiam(t,kc=(),G=None,k=0.,eks=None,G0=(.4,-3.2),rx=.03):   # yang duduk: hidup dikit, bisa nengok ke G
    for i,(n,h) in enumerate(MR.items()):
        if n in kc:continue
        p=dud(h,DUD[n]);a=lirik(h,dict(p),G0,.6,rx);b=lirik(h,dict(p),G or G0,1.,.02);p=campur(a,b,k);x=p['head'];p['head']=(x[0]+.015*sn(t*1.7+i),x[1],x[2]+.03*sn(t*1.3+2*i));h.pose(p)
        if eks!=0:e=(MLT_ if k>.5 else DS)[n] if eks is None else eks.get(n);e and h.eks(e)
_y=(sum(map(ord,shot))*7)%11   # posisi kendaraan beda tiap shot
LL=[('angkot',(.05,.32,.62),1.55,-3.+_y,-3.4),('mobil',[(.75,.76,.78),(.85,.60,.08),(.62,.05,.05)][_y%3],-1.75,-7.+(_y*3)%9,3.8)]
KLS=('A1','A2','A3','B1','C2','D1','D2','E0','E1','E2','E3','E4','E5','E6','F1','F2','F3','G1','G2','G3','TH')
ORG=dict(A1='ktu tmn bng jlk wln',A2='ktu tmn bng jlk wln',A3='tmn bng jlk',B1='ktu tmn bng jlk wln',C2='tmn bng jlk',D1='tmn bng jlk',D2='tmn bng jlk',E0='',E1='ktu wln',E2='bng jlk',E3='jlk bng wln',E4='tmn jlk wln',E5='wln',E6='tmn bng jlk',F1='tmn bng jlk',F2='',F3='tmn',G1='ktu tmn bng jlk',G2='ktu',G3='ktu tmn bng jlk',TH='tmn bng jlk')
if sh in KLS:
    ruangk(lalu=LL);panggil(*ORG[sh].split());P_=mc() if sh not in('E1','E2','E3','E4','E5','E0','F2') else None;G_=istri() if sh in('E0','F2','F3') else None
    TS=tasr() if P_ else None
    def tasmeja(rz=.15):TS.location=W(KR[0]-.14,KR[1]-.66,.735);TS.rotation_euler=(0,0,TP['r']+rz);TS.scale=(.82,)*3
    if G_:light('AREA',(9.2+1.4,-.6,2.5),(9.2+3.2,-.4,1.3),45,1.2,(1,.97,.92))
if sh=='A1':
    def upd(t):
        kelasdiam(t,G=(-1.0,1.3),k=ez((t-.75)/.35));q=min(1,t/1.70);v=2.75-1.95*q;taruh(P_,-1.14+.05*q,v,.04);p=jalankaki(P_,2*pi*t*1.75,.26);p['hand.R']=lp(p['hand.R'],((-.36,-.10,P_.top+.02),(-1,.4,-.7),(.35*sn(t*12),-.05,1),(0,-1,0)),ez((t-.35)/.3));p['curl.R']=.1;putarkepala(P_,p,.10,0);P_.pose(p);P_.eks('girang')
        dilokal(P_,TS,(0,.22,.98),(0,0,pi));TS.scale=(.82,)*3;kam((-.62,-2.35+.10*t,1.52),(-.98,1.3,1.16),35)
if sh=='A2':
    def upd(t):
        k=ez(t/.30);kelasdiam(t,G=KR,k=ez((t-.36)/.18));p=dud(P_,KR);r=p['root'];p['root']=((r[0][0],r[0][1],r[0][2]+.26*(1-k)-.03*sn(pi*min(1,max(0,(t-.30)/.16)))),r[1]);p['spine']=(.05,0,0);putarkepala(P_,p,.03*sn(t*5),-.03);P_.pose(p);P_.eks('senyum');tasmeja();TS.location.z+=.45*(1-ez((t-.05)/.28));kam((.02,-3.55,1.62),(.02,.1,1.02),33)
if sh=='A3':
    def upd(t):
        kelasdiam(t,G=KR,k=1.);tasmeja();TS.location=W(-1.0,-.9,.0);p=dud(P_,KR);putarkepala(P_,p,.32*ez((t-.40)/.22)-.50*ez((t-.80)/.2),.02);P_.pose(p);eksp(P_,t,[(0,'senyum'),(.16,'datar'),(.36,'kaku')]);kam((-.30,-1.72,1.34),(-.26,-.25,1.17),41)
if sh=='B1':
    MJ_=mulai_=2.30
    def upd(t):
        tasmeja();TS.location=W(0,30,0);j=ez((t-MJ_)/.75);kelasdiam(t,G=(-1.1,.8+1.*j),k=1.,eks={'ktu':'melotot','tmn':'bingung','bng':'lirik','wln':'lirik'});v=.35+2.75*max(0,(t-MJ_)/.9)*(t>MJ_);taruh(P_,-1.10,v,.10);b=(.42+.30*sn(t*7.6-1.2))*(1-ez((t-MJ_+.1)/.25))*ez(t/.2);p=dasarp(P_)
        if t>MJ_:p=jalankaki(P_,-2*pi*(t-MJ_)*2.2,.20)
        p['spine']=(b,0,0);putarkepala(P_,p,0,-.45*b);s_=sn(b);z=(0,-.33-.24*s_,1.30-.30*s_);p['hand.L']=((.022,z[1],z[2]),(1,.3,-.5),(-.05,-.35,1),(-1,0,0));p['hand.R']=((-.022,z[1],z[2]),(-1,.3,-.5),(.05,-.35,1),(1,0,0));p['curl.L']=p['curl.R']=.03;P_.pose(p);eksp(P_,t,[(0,'sedih'),(MJ_,'kaku')]);kam((-.35,-2.65,1.52),(-.78,.8,1.22),33)
if sh=='C2':
    def upd(t):
        kelasdiam(t,G=KR,k=1.);tasmeja(.10);TS.location=W(KR[0]-.02,KR[1]-.64,.735+.55*(1-ez(t/.16)));k=ez((t-.10)/.2);p=dud(P_,KR);p['hand.R']=((-.13,-.42,1.13+.35*(1-ez(t/.16))),(-1,.4,-.2),(.2,-1,-.2),(.1,0,-1));p['curl.R']=.35;putarkepala(P_,p,-.28,-.05);p['head']=(p['head'][0],.12*k,p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'datar'),(.25,'sok')]);kam((-.05,-2.35,1.42),(-.28,-.35,1.10),39)
if sh in('D1','D2'):
    BK=bukup();JG=WK.get('D2',.73)
    def upd(t):
        tasmeja();TS.location=W(-1.0,-.95,.0);k=ez((t-.15)/.45) if sh=='D1' else 1.;p=dud(P_,KR);n=.5-.5*cs(max(0,t-JG)*2*pi/.36) if sh=='D2' and t<JG+1.09 else 0;pegangbuku(P_,p,1.,.80+.17*k,-.43);z=tglk(P_).z;p['spine']=(.03+.05*n,0,0);putarkepala(P_,p,0,.02+.30*n);P_.pose(p);dilokal(P_,BK,(0,-.47,.80+.17*k),(-.10,pi,0));BK.scale=(1.1,)*3
        eksp(P_,t,[(0,'datar'),(.75,'mikir')] if sh=='D1' else [(0,'mikir'),(JG,'sok')]);kelasdiam(t,G=KR if sh=='D2' or t>.8 else None,k=1. if sh=='D2' else ez((t-.75)/.3),eks={'tmn':'bingung','bng':'mikir'});kam((-.33,-2.05,1.34),(-.33,-.3,1.08),40) if sh=='D1' else kam((-.02,-2.60,1.40),(-.06,-.2,1.10),37)
GU=(.55,-3.15)
def bugu(t,rz=pi,buka=1.,rx=.0,k=0):   # Bu Guru megang map absen di tangan kiri, pulpen di kanan
    taruh(G_,GU[0],GU[1],rz);p=dasarp(G_);p['hand.L']=((.12,-.27,1.13),(1,.5,-.6),(-.70,-.60,.05),(.05,.10,1));p['curl.L']=.25;p['hand.R']=((-.13+k*.02*sn(t*19),-.27+k*.012*sn(t*13),1.215),(-1,.4,-.5),(.55,-.65,-.25),(.3,.1,-1));p['curl.R']=.75;putarkepala(G_,p,.03*sn(t*1.6),rx);return p
def mapnya(M):dilokal(G_,M,(.04,-.37,1.20),(-.50,0,0));M.scale=(1,1,1)
def pulpen(PL):up();a=(G_.o.matrix_world@G_.pm['finger2-3.R']).translation;PL.location=a;PL.rotation_euler=(.5,.3,TP['r'])
if sh in('E0','F2','F3'):
    MA=mapabsen();PL=emp();cyl('pl',(0,0,.03),.005,.13,mat('plp',(.85,.05,.08),.4),par=PL)
if sh=='E0':
    def upd(t):
        k=ez((t-.95)/.3);p=bugu(t,pi,1.,.30-.30*k);p['head']=(p['head'][0],.05*sn(t*2),p['head'][2]);G_.pose(p);eksp(G_,t,[(0,'senyum'),(1.0,'ngomong')]);mapnya(MA);pulpen(PL);kam((.38,-1.10,1.54),(.50,-3.2,1.40),36)
CU=dict(E1=('ktu','kaget',.12),E2=('bng','girang',.12),E3=('jlk',None,.12),E4=('tmn','girang',.12),E5=('wln','girang',.12))
if sh in CU:
    nm_,ek_,_=CU[sh]
    def upd(t):
        kelasdiam(t,kc=(nm_,));h=MR[nm_];p=dud(h,DUD[nm_]);k=ez((t-.03)/.17)
        if sh=='E3':acung(h,p,k,t,'.R');acung(h,p,k,t+.2,'.L')
        elif sh=='E4':acung(h,p,k,t,'.L')
        else:acung(h,p,k,t,'.R',1 if sh=='E1' else 0)
        a=dict(E1=.0,E2=.14,E3=-.12,E4=.16,E5=-.12)[sh];putarkepala(h,p,-.05,-.03);p['head']=(p['head'][0],a*k,p['head'][2]);h.pose(p);ek_ and h.eks(ek_);u,v=DUD[nm_];kam((u+.10,v-1.62,1.42),(u-.0,v,1.27),43)
if sh=='E6':
    def upd(t):
        TS.location=W(-1.0,-.95,0);TS.rotation_euler=(0,0,TP['r']);k=ez((t-.75)/.25);kelasdiam(t,G=KR,k=ez((t-.35)/.25));p=dud(P_,KR);putarkepala(P_,p,-.42*ez((t-.1)/.2)+.85*k,.03);P_.pose(p);eksp(P_,t,[(0,'datar'),(.12,'lirik'),(.80,'takut')]);kam((-.30,-1.72,1.36),(-.28,-.25,1.19),40)
if sh=='F1':
    def upd(t):
        TS.location=W(-1.0,-.95,0);TS.rotation_euler=(0,0,TP['r']);kelasdiam(t,G=KR,k=1.);p=dud(P_,KR);acung(P_,p,ez((t-.08)/.25),t,'.R',1);p['spine']=(-.06,0,0);putarkepala(P_,p,.10,-.04);p['head']=(p['head'][0],.12*ez((t-.2)/.3),p['head'][2]);P_.pose(p);eksp(P_,t,[(0,'datar'),(.14,'sok')]);kam((-.12,-2.12,1.42),(-.22,-.25,1.20),39)
if sh=='F2':
    def upd(t):
        w=ez((t-1.45)/.3);b=(.13+.07*sn(t*8.))*(1-w)*ez((t-.1)/.2);p=bugu(t,pi+.06,1.,.12*w,w);p['spine']=(.03+b,0,0)
        q=((-.24,-.26,1.30),(-1,.4,-.7),(.05,-.15,1),(.15,-1,0));p['hand.R']=lp(q,p['hand.R'],w);p['curl.R']=lp(.05,.75,w);p['head']=(p['head'][0]-.5*b,.10*(1-w),p['head'][2]);G_.pose(p);eksp(G_,t,[(0,'mikir'),(.10,'maksa')]);mapnya(MA);pulpen(PL);PL.location=PL.location if w>.4 else V((0,0,-5));kam((.50,-1.05,1.56),(.52,-3.2,1.50),36)
if sh=='F3':
    def upd(t):
        TS.location=W(0,30,0);p=bugu(t,pi-.45,1.,.16,1.);p['head']=(p['head'][0],.10*sn(t*5.5),p['head'][2]);G_.pose(p);eksp(G_,t,[(0,'maksa'),(.55,'lirik'),(1.05,'maksa')]);mapnya(MA);pulpen(PL);k=ez((t-.75)/.25);p=dud(P_,KR);putarkepala(P_,p,2.0*k if 0 else 1.0*k,.03);P_.pose(p);P_.eks('senyum');p=dud(MR['tmn'],TM);MR['tmn'].pose(p);kam((1.30,-1.55,1.50),(.58,-3.2,1.44),40)
KTU=(-1.17,-.44)
def buku_kas():return mapabsen((.80,.10,.12),'KAS')
if sh in('G1','G3'):
    KS=buku_kas();CP=WK.get('G3',1.6)
    def upd(t):
        TS.location=W(.0,30,0);H=MR['ktu'];kelasdiam(t,kc=('ktu',),G=(-.8,-.45),k=1. if sh=='G1' else 0.,eks={'tmn':'datar','bng':'lirik'} if sh=='G1' else {'tmn':'girang','bng':'girang'},G0=KR);taruh(H,KTU[0],KTU[1],.62);p=dasarp(H);p['hand.L']=((.16,-.22,1.10),(1,.5,-.6),(-.70,-.55,.05),(.05,.10,1));p['curl.L']=.3
        if sh=='G1':
            k=ez((t-.42)/.28);w=.02*sn(t*12)*ez((t-1.0)/.3);raih(H,p,'.R',(-.78,-.76,1.14+w),(.85,-.45,.08),(0,-.05,1),k,.10,.08);p['spine']=(.10*k,0,.15*k);putarkepala(H,p,.12,.10);H.pose(p);eksp(H,t,[(0,'lesu'),(.55,'melotot')]);p=dud(P_,KR);putarkepala(P_,p,-.95*ez((t-.45)/.25),-.05);P_.pose(p);eksp(P_,t,[(0,'datar'),(.60,'takut')])
        else:
            k=ez((t-CP+.10)/.2);p['hand.R']=((-.02+.02*sn(t*19)*(t<CP),-.32,1.20),(-1,.4,-.5),(.4,-.75,-.25),(.3,.1,-1));p['curl.R']=.7;raih(H,p,'.R',(-.54,-.26,1.06),(.9,.1,-.25),(0,0,-1),k,.15,.10);putarkepala(H,p,.22*k,.28*(1-k));H.pose(p);eksp(H,t,[(0,'mikir'),(CP,'haru')])
            for i,(n,h) in enumerate(MR.items()):   # sekelas angguk
                if n!='ktu':q=dud(h,DUD[n]);lirik(h,q,KR,1.);x=q['head'];q['head']=(x[0]+.22*(.5-.5*cs(max(0,t-CP)*2*pi/.45+i*.4))*(t>CP),x[1],x[2]);h.pose(q)
            p=dud(P_,KR);putarkepala(P_,p,.05,-.03);p['hand.R']=lp(p['hand.R'],((-.17,-.34,1.10),(-1,.5,-.6),(.35,-.75,.25),(1,.30,0)),k);p['curl.R']=(.0,1.15,1.15,1.15,1.15) if k>.5 else .25;P_.pose(p);eksp(P_,t,[(0,'datar'),(CP,'senyum')])
        dilokal(H,KS,(.08,-.33,1.20),(-.50,0,0));kam((-.52,-3.0,1.52),(-.55,-.3,1.22),36)
if sh=='G2':
    UG=uang(.17,.075);[setattr(n,'image',bpy.data.images.load(RD+'uang2.png')) for n in UG.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE'];KS=buku_kas()
    def upd(t):
        TS.location=W(.0,30,0);H=MR['ktu'];taruh(H,KTU[0],KTU[1],.62);p=dasarp(H);p['hand.L']=((.16,-.22,1.10),(1,.5,-.6),(-.70,-.55,.05),(.05,.10,1));raih(H,p,'.R',(-.78,-.80,1.00),(.85,-.45,.08),(0,-.05,1),1.,.12 if t<.36 else .55,.08);p['spine']=(.10,0,.15);putarkepala(H,p,.12,.25);H.pose(p);H.eks('mikir');dilokal(H,KS,(.08,-.33,1.20),(-.50,0,0))
        k=ez(t/.26);b=ez((t-.42)/.25);p=dud(P_,KR);q_=.14*(1-k);G=(-.655+q_+.12*b,-.76+.10*b,1.06+.06*(1-k)+.03*b);raih(P_,p,'.R',G,(-.80,-.58,-.05),(.0,-.15,-1),1.,(.35,.7,.8,.9,.9) if b<.3 else .3,.09,(-.7,.4,-.7));p['spine']=(.10,0,-.25);putarkepala(P_,p,-.45,.12);P_.pose(p);P_.eks('datar');UG.location=W(-.745+q_,-.79,1.045+.06*(1-k));UG.rotation_euler=(0,-.05,TP['r']+.25);kam((-.80,-2.45,1.52),(-.68,-.60,1.13),42)
# ---------- depan sekolah ----------
if sh in('H1','I1','I2','I3'):
    gerbang('LULUS' if sh[0]=='I' else '',lalu=[('angkot',(.05,.32,.62),-1.75,4.5,-3.4),('mobil',(.85,.60,.08),1.55,-6.5,3.4)] if sh=='H1' else [],orang_=2 if sh=='H1' else 1);P_=mc();panggil(*('ktu tmn' if sh=='H1' else 'ktu tmn bng jlk wln' if sh!='I3' else 'tmn bng jlk').split())
    TG={n:toga() for n in [*MR,'aku']} if sh[0]=='I' else {}
    LT=light('AREA',tuple(W(0,-3.2 if sh[0]=='I' else 5.4,3.0)),tuple(W(0,.2 if sh[0]=='I' else 2.0,1.2)),110 if sh[0]=='I' else 260,2.2,(1,.96,.9))
if sh=='H1':
    TS=tasr()
    def upd(t):
        for i,(h,u,dv,f,e) in enumerate(((P_,.0,0,0,'girang'),(MR['ktu'],-.62,.10,1.2,'senyum'),(MR['tmn'],.62,.16,2.3,'girang'))):
            v=.55+.72*t-dv;taruh(h,u,v,pi);p=jalankaki(h,2*pi*t*1.55+f,.24)
            if h is P_:   # rangkulan
                for q,s in(('.L',1),('.R',-1)):p['hand'+q]=((s*.50,.10,1.41),(s*.3,.9,-.6),(s*1,-.30,-.12),(0,0,-1));p['curl'+q]=.3
            putarkepala(h,p,(0,.35,-.35)[i]*(.6+.4*sn(t*2)),-.02);h.pose(p);h.eks(e)
        TS.location=W(0,-30,0);kam((.0,5.05,1.50),(.0,.6,1.12),35)
if sh in('I1','I2'):
    PSF={'ktu':(-.42,.62,.05),'tmn':(.42,.62,-.05),'bng':(-.98,.50,.15),'wln':(.98,.50,-.15),'jlk':(0,.80,0)}
    DL_=1.6
    def upd(t):
        t0=t if sh=='I1' else t+2.37;c=ez((t0-1.62)/.2)
        for i,(n,h) in enumerate(MR.items()):
            u,v,rz=PSF[n];lo=.10*abs(sn((t0-1.6)*7+i*.8))*c*(sh=='I1');taruh(h,u,v,rz,lo);p=dasarp(h);s=(-1 if i%2 else 1);q='.L' if s>0 else '.R'
            for q_ in((q,) if n!='jlk' else ('.L','.R')):s_=1 if q_=='.L' else -1;p['hand'+q_]=lp(p['hand'+q_],((s_*.30,-.10,h.top+.16),(s_*1,.3,-.4),(0,-.1,1),(0,-1,0)),c if sh=='I1' else 1.);p['curl'+q_]=1.2
            k=ez((t-.35)/.2) if sh=='I2' else 0.;lirik(h,p,(0,-.1),.75*k,.12*k);h.pose(p);h.eks({'ktu':'haru','tmn':'girang','bng':'girang','wln':'girang','jlk':None}[n]) if n!='jlk' and k<.5 else None
            if k>.5 and n!='jlk':h.eks({'ktu':'mikir','tmn':'bingung','bng':'mikir','wln':'mikir'}[n])
            dikpl(h,TG[n],(0,0,.030),(-.05,0,.2*s))
        if sh=='I1':taruh(P_,0,-30,0);P_.pose(dasarp(P_));TG['aku'].location=(0,0,-9)
        else:   # kamu nongol dari bawah
            k=ez((t-.06)/.24);P_.o.scale=(.86,)*3;taruh(P_,1.55*(1-k),-.06,0,.30*sn(pi*k));p=dasarp(P_)
            for q,s in(('.L',1),('.R',-1)):p['hand'+q]=((s*.25,-.16,1.50),(s*1,.4,-.7),(s*.12,-.1,1),(0,-1,0));p['curl'+q]=(1.1,.0,.0,1.3,1.3)
            p['head']=(-.03,.12,0);P_.pose(p);P_.eks('girang');dikpl(P_,TG['aku'],(0,0,.030),(-.05,0,-.15));TG['aku'].scale=(1,1,1)
        kam((.0,-3.35,1.40),(.0,.5,1.38),34)
if sh=='I3':
    IJ=emp((0,0,-5));box('ij',(0,0,0),(.42,.006,.30),mat('ijz',(.97,.94,.82),.7),0,par=IJ);[box('bk',(x,-.004,z),s,mat('ijb',(.75,.50,.08),.5),0,par=IJ) for x,z,s in((0,.13,(.39,.003,.008)),(0,-.13,(.39,.003,.008)),(-.19,0,(.008,.003,.26)),(.19,0,(.008,.003,.26)))];teks('IJAZAH',(0,-.005,.070),.065,mat('ijt',(.55,.05,.06),.6),par=IJ);teks('LULUS KELAS 9',(0,-.005,.008),.036,mat('ijt2',(.08,.08,.10),.6),par=IJ);teks('(kamu)',(0,-.005,-.055),.042,mat('ijt2',(.08,.08,.10),.6),par=IJ)
    def upd(t):
        for n,(u,v,rz) in dict(tmn=(.62,.85,-.1),bng=(-.66,.80,.1),jlk=(.05,1.35,0)).items():h=MR[n];taruh(h,u,v,rz);p=dasarp(h);lirik(h,p,(0,0),.8*ez((t-.9)/.3),.03);h.pose(p);dikpl(h,TG[n],(0,0,.030));n!='jlk' and h.eks('mikir' if t>1. and n=='bng' else 'bingung' if t>1. else 'girang')
        taruh(P_,0,0,0);p=dasarp(P_)
        for q,s in(('.L',1),('.R',-1)):p['hand'+q]=((s*.235,-.26,1.17),(s*1,.5,-.8),(-s*.35,-.55,.55),(-s*.75,.55,.1));p['curl'+q]=.55
        putarkepala(P_,p,.35*ez((t-1.15)/.2)-.55*ez((t-1.65)/.2),.02);P_.pose(p);eksp(P_,t,[(0,'girang'),(.62,'datar'),(1.20,'lirik'),(1.68,'kaku')]);dilokal(P_,IJ,(0,-.36,1.22),(-.12,0,0));dikpl(P_,TG['aku'],(0,0,.030),(-.05,0,0));kam((.02,-1.95,1.50),(.0,.0,1.40),38)
# ---------- kelas 7B: bangku kosong ----------
if sh=='H2':
    ruangk('KELAS 7B',(.55,.86,.62),(.16,.36,.72),'tujuh',lalu=LL);panggil('tmn','jlk','wln');P_=None
    e=lk(KR[0]-.02,KR[1]-.42,0);kt=mat('krd',(1,.96,.80),.8);bk=emp((0,-.20,.735));bk.parent=e;pg=box('kr',(0,0,.19),(.36,.008,.40),kt,0,rot=(-.12,0,0),par=bk);im=mat('dcr',(1,1,1),.8)
    teks('DICARI',(0,-.030,.325),.085,mat('dct',(.85,.05,.05),.6),(pi/2-.12,0,0),par=bk);nt=im.node_tree;x_=nt.nodes.new('ShaderNodeTexImage');x_.image=bpy.data.images.load(MK+'kamu_datar.png',check_existing=True);x_.extension='CLIP';mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.66,.47,.36,1);nt.links.new(x_.outputs[1],mx.inputs[0]);nt.links.new(x_.outputs[0],mx.inputs[7]);nt.links.new(mx.outputs[2],bsdf(im).inputs['Base Color'])
    w_=.11;q_=ob('dcf',[V((-w_,0,0)),V((w_,0,0)),V((w_,0,2*w_)),V((-w_,0,2*w_))],[(0,1,2,3)],im,bk,False);q_.location=(0,-.020,.075);q_.rotation_euler=(-.12,0,0);uv=q_.data.uv_layers.new(name='u');a_=x_.image.size[0]/x_.image.size[1]
    for l in q_.data.loops:v_=q_.data.vertices[l.vertex_index].co;uu,vv=v_.x/w_/2,v_.z/w_/2-.5;uv.data[l.index].uv=(uu*max(1,1/a_)*1.0+.5,vv*max(1,a_)*1.0+.5)
    teks('udah 7 hari',(0,-.034,.035),.042,mat('dct2',(.1,.1,.12),.6),(pi/2-.12,0,0),par=bk)
    DUD.update(tmn=TM,jlk=JL,wln=BG)
    def upd(t):
        for i,(n,h) in enumerate(MR.items()):p=dud(h,DUD[n]);lirik(h,p,(KR[0],KR[1]-.5),.9 if n=='tmn' else .5,.22);x=p['head'];p['head']=(x[0],x[1]+.10*sn(t*1.2+i),x[2]);h.pose(p);n=='tmn' and h.eks('lesu');n=='wln' and h.eks('luluh')
        kam((-.18,-2.80+.10*t,1.42),(-.16,-.2,1.05),37)
# ---------- ruang guru ----------
if sh[0]=='Z':
    ruangk('RUANG GURU',(.96,.90,.76),(.45,.22,.12),'',lalu=LL,guru=1);P_=mc();MR.update(ktu=gurupak(),tmn=gurugalon(),bng=guruibu(),jlk=gurujual() if sh!='Z5' else None);MR={k:v for k,v in MR.items() if v};DUD.update(ktu=TM,tmn=(.35,1.05),bng=(-.35,1.05),jlk=(1.75,.0));TS=tasr();BK=bukup()
    GDS={'ktu':'lesu','tmn':'datar','bng':'lirik'};GMT={'ktu':'melotot','tmn':'bingung','bng':'mikir'}
    if sh=='Z4':light('AREA',tuple(W(-1.3,4.05,2.75)),tuple(W(-1.14,2.4,1.9)),30,.8,(1,.97,.92))
    def tas2():TS.location=W(KR[0]-.02,KR[1]-.64,.735);TS.rotation_euler=(0,0,TP['r']+.10);TS.scale=(.82,)*3
if sh=='Z1':
    def upd(t):
        kelasdiam(t,eks=GDS,G0=(0,-1.2),rx=.30);q=t/1.05;taruh(P_,-1.14+.05*q,3.35-2.1*q,.05);p=jalankaki(P_,2*pi*t*1.7,.27);p['spine']=(-.04,0,0);putarkepala(P_,p,.0,-.04);P_.pose(p);P_.eks('senyum');dilokal(P_,TS,(0,.22,.98),(0,0,pi));TS.scale=(.82,)*3;BK.location=(0,0,-9);kam((.10,-2.35,1.50),(-.74,1.3,1.30),30)
if sh=='Z2':
    def upd(t):
        kelasdiam(t,eks=GDS,G=KR,k=0.,G0=(0,-1.2),rx=.28);k=ez(t/.24);p=dud(P_,KR);r=p['root'];p['root']=((r[0][0],r[0][1],r[0][2]+.26*(1-k)-.03*sn(pi*min(1,max(0,(t-.24)/.16)))),r[1]);putarkepala(P_,p,.03*sn(t*5),-.03);P_.pose(p);P_.eks('senyum');tas2();TS.location.z+=.5*(1-ez((t-.05)/.26));BK.location=(0,0,-9);kam((-.05,-2.55,1.46),(-.16,-.2,1.10),38)
if sh=='Z3':
    def upd(t):
        k=ez((t-.16)/.14);kelasdiam(t*.3,G=KR,k=k,eks=GMT if k>.5 else GDS,G0=(0,-1.2),rx=.28);p=dud(P_,KR);putarkepala(P_,p,.0,-.02);P_.pose(p);eksp(P_,t,[(0,'senyum'),(.62,'datar')]);tas2();TS.location=W(-1.0,-.95,0);BK.location=(0,0,-9);kam((.06,-3.20,1.58),(.08,.1,1.06),33)
if sh=='Z4':
    def upd(t):kelasdiam(t*.3,G=KR,k=1.,eks=GMT);p=dud(P_,KR);putarkepala(P_,p,0,0);P_.pose(p);P_.eks('datar');TS.location=W(-1.0,-.95,0);BK.location=(0,0,-9);kam((-1.66,4.35,1.62),(-1.10,2.3,1.72),22)
if sh=='Z5':
    def upd(t):
        kelasdiam(t*.3,G=KR,k=1.,eks=GMT);k=ez((t-.42)/.38);n=.5-.5*cs(max(0,t-.90)*2*pi/.40);p=dud(P_,KR);pegangbuku(P_,p,1.,.80+.17*k,-.43);p['spine']=(.03,0,0);putarkepala(P_,p,.0,.02+.24*n*(t>.9));P_.pose(p);eksp(P_,t,[(0,'kaku'),(.85,'mikir')] if 0 else [(0,'kaku')]);dilokal(P_,BK,(0,-.47,.80+.17*k),(-.10,pi,0));BK.scale=(1.1,)*3;TS.location=W(-1.0,-.95,0);kam((-.30,-2.0,1.36),(-.26,-.3,1.10),39)
if sh=='TH':   # gambar thumbnail: kamu megang buku kebalik, sekelas ngeliatin
    BK=bukup()
    def upd(t):
        TS.location=W(0,30,0);p=dud(P_,KR);pegangbuku(P_,p,1.,.86,-.43);putarkepala(P_,p,.04,.02);p['head']=(p['head'][0],-.10,p['head'][2]);P_.pose(p);P_.eks('kaku');dilokal(P_,BK,(0,-.47,.86),(-.10,pi,0));BK.scale=(1.1,)*3
        kelasdiam(t,G=KR,k=1.,eks={'tmn':'bingung','bng':'maksa'});kam((-.10,-2.20,1.44),(-.13,-.2,1.22),40)
