"""Tokoh Anak di Dalam Kardus: Nara kecil & dewasa (biru langit), Bapak muda & tua, Bang Codet, dua napi, Pak Sipir"""
KD='/home/user/animasi/kardus/'
_b=open(RT+'bocil.py').read();_s=_b.split("def rambutgumpal(",1)[1].split("\ndef ",1)[0]
_s=_s.replace("G=dict(riki=","G=dict(nara=dict(tb=.10,pj=.40,dahi=.72,sis=-.05,bl=-.66,w=.100,acak=.07,n=330,naik=.0),nara0=dict(tb=.13,pj=.62,dahi=.70,sis=-.25,bl=-.72,w=.115,acak=.22,n=330,naik=.05),narag=dict(tb=.10,pj=.42,dahi=.80,sis=.0,bl=-.66,w=.085,acak=.06,n=400,naik=.0),pak=dict(tb=.06,pj=.20,dahi=.82,sis=.02,bl=-.50,w=.070,acak=.14,n=460,naik=.10),spr=dict(tb=.03,pj=.10,dahi=.76,sis=.10,bl=-.45,w=.065,acak=.2,n=300,naik=.1),tmp=dict(tb=.05,pj=.20,dahi=.70,sis=.14,bl=-.40,w=.070,acak=.35,n=330,naik=1.3),riki=")
_s=_s.replace("        if gaya=='ucup':dr=","        if gaya in('nara','narag'):q_=1 if p.x>=0 else -1;dr=V((q_*(.9-.5*abs(p.x)/xk),.45,-.85)) if gaya=='nara' else V((q_*.35,1.0,-.45))\n        elif gaya=='nara0':q_=1 if p.x>=0 else -1;dr=V((q_*.55,.12,-1.05))\n        elif gaya=='pak':dr=V((-.85,-.05,-.25))*at+V((0,.35,-.75))*(1-at)\n        elif gaya=='ucup':dr=",1)
_s=_s.replace("    if gaya=='ucup':   # poni","    if gaya in('nara','nara0'):   # poni tipis terbelah\n        for i in range(15):x=-.70+.1*i;p,n_=muka(V((x,-1.0,1.0)).normalized());gumpal(p,n_,V(((.30 if x>0 else -.30)+x*.45,-.75,-.80+.12*sn(i*2.3))),Rz*(.40+.07*sn(i*1.9)),Rz*.10,.16,U(-.2,.2))\n    if gaya=='ucup':   # poni",1)
exec(compile("def rambutgumpal("+_s,'rambut','exec'))
exec(compile(("def bajugambar("+_b.split("def bajugambar(",1)[1].split("\ndef ",1)[0]).replace("RT+'baju/'","KD+'gbr/'"),'bjg','exec'))
exec(compile(("def kacamatabulat("+_b.split("def kacamatabulat(",1)[1].split("\ndef ",1)[0]).replace("(.03,.10,.42),.22","(.05,.035,.03),.3").replace("R_=h.eyeR*1.22","R_=h.eyeR*1.16"),'kcm','exec'))
BIRUL=(.045,.34,.86);RB=(.018,.012,.010);UBAN=(.50,.48,.45);ORN=(.62,.090,.012);MRH=(.75,.05,.08)
def lonjong(vs,fs,c,r,R3=None,nu=14,nv=9):
    b=len(vs);v,f=ell((0,0,0),r,nu,nv);vs+=[V(c)+(R3@V(q) if R3 else V(q)) for q in v];fs+=[tuple(b+i for i in q) for q in f]
def kepang(h,col,sg,n=7,awal=None,pj=1.,miring=0.,k=1.,pita=MRH,tl='head'):   # kepang: gumpalan berselang-seling mengecil + pita
    c=h.K.c;R=h.K.R;p0=V(awal) if awal else V((c[0]+sg*R*.93,c[1]+R*.30,c[2]-R*.34));vs=[];fs=[];P=[p0+V((sg*R*(.20*sn(i/n*2.2)+miring*.5*i/n),-R*.10*i/n,-R*(.19*i)*pj+R*miring*.25*i/n)) for i in range(n+1)]
    for i,p in enumerate(P[:-1]):
        d=(P[i+1]-p).normalized();w=R*(.185-.055*i/n)*k
        for s in(1,-1):
            z=d;x=V((0,1,0)).cross(z).normalized();y=z.cross(x);A=M((x,y,z)).transposed();lonjong(vs,fs,p+x*s*w*.42+z*s*w*.30,(w*.72,w*.80,w*1.05),A@Euler((0,s*.55,0)).to_matrix())
    m=mat(h.name+'_kpg',col,.40,noise=.25,scale=26,sheen=.15,coat=.12);h.headobj('kpg',vs,fs,m,0).vertex_groups['head'].name=tl
    e=P[-1];vs=[];fs=[];lonjong(vs,fs,e+V((0,0,-R*.14*k)),(R*.10*k,R*.10*k,R*.17*k));h.headobj('kpu',vs,fs,m,0).vertex_groups['head'].name=tl
    vs=[];fs=[];lonjong(vs,fs,e,(R*.13*k,R*.13*k,R*.055*k));[lonjong(vs,fs,e+V((s*R*.17*k,-R*.05,R*.03)),(R*.16*k,R*.05*k,R*.10*k),Euler((0,s*.5,0)).to_matrix()) for s in(1,-1)];h.headobj('pita',vs,fs,mat('pita',pita,.6,sheen=.3),0).vertex_groups['head'].name=tl
def ratabelakang(h):   # kain belakang jatuh lurus, tidak mengikuti lekuk badan
    hip=h.H['upperleg01.L'].z;k=h.H['neck01'].z/1.05
    for o in(h.shirt,h.pants):
        X=np.array([v.co for v in o.data.vertices]);yc=float(h.H['upperleg01.L'].y);z=X[:,2];Y=X[:,1].copy();bd=(z>hip-.20*k)&(z<hip+.24*k)&(X[:,1]>yc)&(np.abs(X[:,0])<.30*k)
        for i in np.where(bd)[0]:
            n=bd&(np.abs(z-z[i])<.022*k);hw=np.abs(X[n,0]).max()+1e-6;ym=X[n,1].max();e=yc+(ym-yc)*max(0,1-(abs(X[i,0])/hw)**3)**.6;w=min(1,(hip+.24*k-z[i])/(.08*k));Y[i]=max(Y[i],Y[i]+(e-Y[i])*w)
        for i in np.where(bd)[0]:o.data.vertices[i].co.y=Y[i]
def nara(kp=1):
    h=bocil('nara',dict(bahu=.09,kaki=.88),BDN,(.62,.345,.21),-.35,1.12,.45,female=True,muka=dict(R=.152,tinggi=1.0,Re=.325,mx=.41,rahang=(.86,.80,.56),rz=-.34,pipi=.43,px=.50,pz=-.36,dagu=.21,dz=-.71,mul=-.48,ml=.20,hid=.100,kup=.24,wd=.92));kaus(h,(.045,.34,.86),'nara.png',BIRUL,lb=.028,bawah=-.09,mel=.036,celana=(.36,.10,.13));h.K.alis(RB,.75,.85,.06,1.2);rambutgumpal(h,RB,'nara' if kp else 'nara0',12)
    if kp:kepang(h,RB,1);kepang(h,RB,-1,miring=.55)
    ratabelakang(h)
    return h
def narag(tg=1):   # dewasa: jubah pengacara / kaos biru langit
    h=bocil('narag' if tg else 'narak',dict(kaki=.98,bahu=.02),[('torso/torso-scale-horiz-decr',.2)],(.62,.345,.21),-.25,1.60,0,'young',female=True,muka=dict(R=.136,tinggi=1.03,rahang=(.80,.79,.64),rz=-.38,pipi=.33,px=.45,dagu=.22,dz=-.82,mul=-.53,Re=.290,my=-.735,mx=.390,ml=.235,kup=.22,hid=.102,hz=-.20,pipi_=.45,wd=.93));kaus(h,(.012,.012,.016) if tg else BIRUL,'toga.png' if tg else None,(.010,.010,.013) if tg else BIRUL,lb=.026 if tg else .014,lg=1.35 if tg else .62,mel=.045 if tg else .012,bawah=-.22 if tg else -.05,celana=(.020,.020,.028),lutut=-.36);sepatu(h,mat('spng',(.02,.018,.018),.35,coat=.4));h.K.alis(RB,.95,.95,.02,1.0,.05);rambutgumpal(h,RB,'narag',8);kepang(h,RB,1,n=8,awal=(h.K.c[0]+h.K.R*.62,h.K.c[1]+h.K.R*.55,h.K.c[2]-h.K.R*.70),k=1.0,pj=.95);ratabelakang(h);return h
def bapak(tua=0,bj="napi"):
    r=tuple(a*(1-tua)+b*tua for a,b in zip(RB,UBAN));h=bocil("bapak",dict(kaki=.96,bahu=.06),[('torso/torso-scale-horiz-decr',.55)],(.40,.200,.112),-.55,1.64,0,'young',muka=dict(R=.140,tinggi=1.07,rahang=(.80,.79,.70),rz=-.42,pipi=.27 if tua else .31,px=.44,pz=-.35,dagu=.25,dz=-.93,mul=-.575,Re=.262,my=-.755,mx=.38,ml=.26,kup=.33,hid=.128,hz=-.22,pipi_=.25));kaus(h,ORN if bj=='napi' else (.13,.22,.12),bj+'.png',ORN if bj=='napi' else (.13,.22,.12),lb=.030,mel=.022,bawah=-.08,celana=(.055,.045,.040) if bj!='napi' else (.50,.075,.012),lutut=-.36);h.K.alis(r,1.15,.95,.06,.9,-.22);rambutgumpal(h,r,'pak',6)
    if tua==1:kacamatabulat(h)
    ratabelakang(h)
    return h
def kumisan(h,col,tb=1.,lb=1.,jatuh=1.):   # kumis; jatuh=1 turun di samping mulut
    F=h.K.F;R=h.K.R;K=h.K;vs=[];fs=[];n=16
    for sg in(1,-1):
        b=len(vs);L=[]
        for i in range(n):
            u=i/(n-1)
            if u<.5 or not jatuh:v=u*2 if jatuh else u;x=sg*(.015+F['ml']*1.12*lb*v);z=F['mul']+.13-.06*v**1.6
            else:v=(u-.5)*2;x=sg*(F['ml']*1.12*lb+.05*sn(v*2)+.015);z=F['mul']+.07-.40*v
            p,nn=K.muka(x,z);L.append((p,nn,R*.062*tb*(sn(pi*min(1,.30+u*.66))**.6)))
        for i,(p,nn,w) in enumerate(L):
            d=(L[min(n-1,i+1)][0]-L[max(0,i-1)][0]).normalized();y=nn.cross(d).normalized()
            for k in range(8):a=2*pi*k/8;vs.append(p+y*w*cs(a)+nn*(R*(.045*tb**.5*sn(a)+.015)))
            if i:fs+=[(b+8*(i-1)+k,b+8*(i-1)+(k+1)%8,b+8*i+(k+1)%8,b+8*i+k) for k in range(8)]
        fs+=[tuple(b+k for k in range(8)),tuple(b+8*n-1-k for k in range(8))]
    h.headobj('kumis',vs,fs,mat(h.name+'_kms',col,.7),1)
def garis(h,L,w,col,nm='codet'):   # bekas luka: garis timbul mengikuti kulit
    vs=[];fs=[];P=[h.K.muka(x,z)[0] for x,z in L];_tabung(vs,fs,P,w,n=8);h.headobj(nm,vs,fs,mat(h.name+nm,col,.45,sss=.1),0)
def codet(tua=0):
    r=UBAN if tua else RB;h=bocil('codet',dict(kaki=.92,bahu=-.16),[('torso/torso-scale-horiz-incr',.7),('stomach/stomach-pregnant-incr',.35)],(.33,.155,.080),.75,1.82,0,'young',muka=dict(R=.166,tinggi=1.02,rahang=(1.02,.88,.80),rz=-.42,pipi=.34,px=.50,pz=-.38,dagu=.38,dz=-.90,mul=-.56,Re=.215,my=-.80,mx=.36,ml=.30,kup=.29,hid=.165,hz=-.20,lt=.66,pipi_=.2));kaus(h,ORN,'napi.png',ORN,lb=.018,lg=.40,mel=.004,bawah=-.02,celana=(.50,.075,.012),lutut=-.36);h.K.alis(r,2.3,1.15,-.14,.45,.10);kumisan(h,r,1.45,1.05,1)
    garis(h,[(.36+.10*i/8+.02*sn(i),.42-.86*i/8) for i in range(9)],h.K.R*.022,(.62,.26,.20));[garis(h,[(.36+.10*u-.075,.42-.86*u+.01),(.36+.10*u,.42-.86*u),(.36+.10*u+.075,.42-.86*u-.01)],h.K.R*.013,(.62,.26,.20)) for u in(.62,.76,.90)];ratabelakang(h);return h
def kribo():
    h=bocil('kribo',dict(kaki=1.0,bahu=.05),[('torso/torso-scale-horiz-decr',.6)],(.27,.125,.065),-.75,1.74,0,'young',muka=dict(R=.132,tinggi=1.08,rahang=(.76,.78,.72),rz=-.42,pipi=.26,px=.42,dagu=.24,dz=-.96,mul=-.58,Re=.270,mx=.375,ml=.29,kup=.24,hid=.150,hz=-.23,lt=.60,pipi_=.2));kaus(h,ORN,'napi.png',ORN,lb=.034,bawah=-.08,celana=(.50,.075,.012),lutut=.0);h.K.alis(RB,1.0,1.0,.10,1.1)
    c=h.K.c;R=h.K.R;o=sph('kr',(0,0,0),1,mat('krb',RB,.85,bump=1.,bscale=60,noise=.3,scale=30,sheen=.3),noise=.22,seed=3);P=[V((v.co.x*R*1.52,v.co.y*R*1.42,v.co.z*R*1.36))+V((c[0],c[1]+R*.36,c[2]+R*.70)) for v in o.data.vertices];F_=[tuple(p.vertices) for p in o.data.polygons];bpy.data.objects.remove(o);h.headobj('krb',P,F_,mat('krb2',RB,.85,bump=1.2,bscale=70,sheen=.4),1);ratabelakang(h);return h
def tompel():
    h=bocil('tompel',dict(kaki=.90,bahu=.0),[('stomach/stomach-pregnant-incr',.9)],(.50,.265,.155),1.1,1.58,0,'young',muka=dict(R=.156,tinggi=.98,rahang=(1.04,.90,.70),rz=-.38,pipi=.46,px=.52,pz=-.38,dagu=.33,dz=-.78,mul=-.53,Re=.235,my=-.785,mx=.38,ml=.24,kup=.25,hid=.140,hz=-.20,pipi_=.45));kaus(h,ORN,'napi.png',ORN,lb=.022,bawah=-.02,celana=(.50,.075,.012),lutut=-.1);h.K.alis(RB,1.3,.8,.05,1.2);rambutgumpal(h,RB,'tmp',5);p,n=h.K.muka(-.60,-.38);vs,fs=ell(tuple(p),(h.K.R*.085,h.K.R*.035,h.K.R*.075),16,10);h.headobj('tp',vs,fs,mat('tpl',(.030,.014,.010),.6),0);ratabelakang(h);return h
def sipir():
    h=bocil('sipir',dict(kaki=1.0,bahu=.0),[],(.42,.215,.125),.10,1.76,0,'young',muka=dict(R=.138,tinggi=1.10,rahang=(.86,.80,.76),rz=-.44,pipi=.27,px=.45,pz=-.36,dagu=.33,dz=-.98,mul=-.62,Re=.225,my=-.785,mx=.365,ml=.27,kup=.27,hid=.155,hz=-.24,lt=.64,pipi_=.15));kaus(h,(.19,.15,.062),'sipir.png',(.185,.145,.060),lb=.018,mel=.004,bawah=-.02,celana=(.045,.036,.022),lutut=-.36);sepatu(h,mat('spsp',(.015,.013,.012),.3,coat=.5));h.K.alis(RB,1.5,1.05,-.10,.5,.12);rambutgumpal(h,RB,'spr',7);kumisan(h,RB,1.5,.72,0)
    c=h.K.c;R=h.K.R;m=mat('tpi',(.16,.125,.050),.8,sheen=.2);vs=[];fs=[];n=40;prof=((1.02,.44),(1.03,.66),(1.22,.92),(1.24,1.02),(1.05,1.13),(.55,1.18),(.02,1.19))
    for j,(r,z) in enumerate(prof):
        for i in range(n):a=2*pi*i/n;vs.append(V((c[0]+R*r*cs(a)*.98,c[1]+.06*R+R*r*1.05*sn(a),c[2]+R*(z+.10*(-sn(a))*(j>1)))))
        if j:fs+=[((j-1)*n+i,(j-1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i) for i in range(n)]
    h.headobj('topi',vs,fs,m,1);vs=[];fs=[]
    for i in range(21):
        a=pi+pi*(i/20);k=sn(pi*i/20)
        for r,z in((1.02,.50),(1.02+.42*k**.7,.40),(1.02+.42*k**.7,.37),(1.0,.46)):vs.append(V((c[0]+R*r*cs(a)*.98,c[1]+.06*R+R*r*1.05*sn(a),c[2]+R*z)))
        if i:fs+=[(4*i-4+k_,4*i-4+(k_+1)%4,4*i+(k_+1)%4,4*i+k_) for k_ in range(4)]
    h.headobj('topi2',vs,fs,mat('tpi2',(.012,.011,.010),.25,coat=.6),0);p=(c[0],c[1]-R*1.16,c[2]+R*.88);h.headobj('lbg',*ell(p,(R*.13,R*.05,R*.15),16,10),mat('emas',(.75,.52,.16),.25,metal=1),0);ratabelakang(h);return h
