"""Tokoh Petak Umpet: Arka kecil & dewasa (kaos biru langit), Bapak (kemeja kotak marun, kumis), Om penolong (rompi + helm)"""
PT='/home/user/animasi/petak/'
_b=open(RT+'bocil.py').read();_s=_b.split("def rambutgumpal(",1)[1].split("\ndef ",1)[0]
_s=_s.replace("G=dict(riki=","G=dict(arka=dict(tb=.15,pj=.40,dahi=.56,sis=-.02,bl=-.62,w=.105,acak=.42,n=280,naik=.22),arkag=dict(tb=.12,pj=.36,dahi=.70,sis=.02,bl=-.60,w=.090,acak=.40,n=330,naik=.40),bapak=dict(tb=.075,pj=.24,dahi=.80,sis=.06,bl=-.50,w=.080,acak=.50,n=380,naik=.30),om=dict(tb=.05,pj=.14,dahi=.76,sis=.10,bl=-.45,w=.075,acak=.25,n=300,naik=.2),riki=")
_s=_s.replace("    if gaya=='ucup':   # poni","    if gaya in('arka','arkag'):   # poni acak menyamping\n        k=1 if gaya=='arka' else .8\n        for i in range(13):x=-.66+.11*i;p,n_=muka(V((x,-1.0,.98 if k==1 else 1.12)).normalized());gumpal(p,n_,V((-.55+x*.45,-.8,-.72+.22*sn(i*2.3))),Rz*(.50+.09*sn(i*1.9))*k,Rz*.125*k**.5,.20,U(-.3,.2))\n    if gaya=='ucup':   # poni",1)
exec(compile("def rambutgumpal("+_s,'rambut','exec'))
_rj=RT
def _gbr(f,*a,**k):
    global RT
    if not os.path.exists(RT+'baju/'+k.get('png','')) or 1:pass
exec(compile(("def bajugambar("+_b.split("def bajugambar(",1)[1].split("\ndef ",1)[0]).replace("RT+'baju/'","PT+'gbr/'"),'bjg','exec'))
BIRUL=(.045,.34,.86);RB=(.020,.013,.010)
def kumis(h,col=RB,tb=1.,lb=1.):   # kumis: dua gumpal meruncing di atas bibir
    K=h.K;F=K.F;vs=[];fs=[];n=12
    for sg in(1,-1):
        b=len(vs)
        for i in range(n):
            u=i/(n-1);x=sg*(.015+F['ml']*1.02*lb*u);z=F['mul']+.125-.055*u**1.6;w=K.R*.062*tb*(sn(pi*min(1,.30+u*.68))**.6);p,nn=K.muka(x,z)
            for k in range(8):a=2*pi*k/8;vs.append(p+V((0,0,1))*w*cs(a)+nn*(K.R*(.040*sn(a)+.015)))
            if i:fs+=[(b+8*(i-1)+k,b+8*(i-1)+(k+1)%8,b+8*i+(k+1)%8,b+8*i+k) for k in range(8)]
        fs+=[tuple(b+k for k in range(8)),tuple(b+8*n-1-k for k in range(8))]
    h.headobj('kumis',vs,fs,mat(h.name+'_kms',col,.7),1)
def arka():
    h=bocil('arka',dict(bahu=.09,kaki=.88),BDN,(.62,.34,.20),-.35,1.14,.45,muka=dict(R=.150,tinggi=1.0,Re=.315,mx=.405,rahang=(.86,.80,.58),rz=-.34,pipi=.42,px=.50,pz=-.36,dagu=.22,dz=-.72,mul=-.49,ml=.21,hid=.108,kup=.28));kaus(h,(.045,.34,.86),'arka.png',BIRUL,lb=.028,bawah=-.07,mel=.030,celana=(.42,.30,.17));h.K.alis(RB,1.0,.9,.04,1.1);rambutgumpal(h,RB,'arka',11);return h
def bapak():
    h=bocil('bapak',dict(kaki=.98,bahu=-.02),[],(.44,.225,.125),.15,1.68,0,'young',muka=dict(R=.142,tinggi=1.06,rahang=(.88,.82,.74),rz=-.42,pipi=.32,px=.46,pz=-.36,dagu=.31,dz=-.95,mul=-.60,Re=.245,my=-.775,mx=.375,ml=.29,kup=.29,hid=.150,hz=-.24,lt=.70,pipi_=.25));kaus(h,(.36,.035,.04),'kotak.png',(.33,.035,.042),lb=.018,mel=.014,bawah=-.07,celana=(.075,.065,.055),lutut=.03);h.K.alis(RB,1.55,1.05,-.04,.7,.05);rambutgumpal(h,RB,'bapak',6);kumis(h);return h
def arkag():
    h=bocil('arkag',dict(kaki=1.,bahu=.0),[('torso/torso-scale-horiz-decr',.3)],(.58,.315,.185),-.15,1.70,0,'young',muka=dict(R=.139,tinggi=1.04,rahang=(.82,.80,.70),rz=-.39,pipi=.30,px=.44,dagu=.28,dz=-.90,mul=-.56,Re=.268,my=-.755,mx=.385,ml=.26,kup=.27,hid=.128,hz=-.22,pipi_=.3));kaus(h,BIRUL,None,None,lb=.015,mel=.012,bawah=-.03,celana=(.030,.032,.042),lutut=-.36);sepatu(h,mat('sptg',(.55,.53,.50),.5));h.K.alis(RB,1.3,1.0,0,.85,.08);rambutgumpal(h,RB,'arkag',11);return h
def omt():
    h=bocil('omt',dict(kaki=.98,bahu=-.06),[('stomach/stomach-pregnant-incr',.25)],(.36,.18,.10),.55,1.72,0,'young',muka=dict(R=.146,tinggi=1.0,rahang=(.98,.86,.74),rz=-.40,pipi=.38,px=.50,pz=-.38,dagu=.34,dz=-.84,mul=-.56,Re=.240,my=-.785,mx=.385,ml=.28,kup=.27,hid=.155,hz=-.22,lt=.68,pipi_=.25));kaus(h,(.80,.10,.01),'rompi.png',(.035,.045,.07),lb=.040,lg=.98,mel=.0,bawah=.02,celana=(.03,.035,.05),lutut=-.36);h.K.alis(RB,1.7,.95,-.05,.7);rambutgumpal(h,RB,'om',7)
    c=h.K.c;R=h.K.R;m=mat('helm',(.80,.10,.01),.30,coat=.6);vs=[];fs=[];n=40
    for j in range(13):
        a=j/12*pi*.52;r=R*1.20*sn(a);z=R*(.36+1.02*cs(a));[vs.append(V((c[0]+r*cs(2*pi*i/n)*.96,c[1]+.10*R+r*1.08*sn(2*pi*i/n),c[2]+z))) for i in range(n)]
        if j:fs+=[((j-1)*n+i,(j-1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i) for i in range(n)]
    b=len(vs)-n;[vs.append(V((c[0]+R*1.30*cs(2*pi*i/n),c[1]+.02*R+R*(1.62 if sn(2*pi*i/n)<0 else 1.32)*sn(2*pi*i/n),c[2]+R*.33))) for i in range(n)];fs+=[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)];o=h.headobj('helm',vs,fs,m,1);d=o.modifiers.new('S','SOLIDIFY');d.thickness=.01;h.headobj('hlp',*ell((c[0],c[1]-R*1.12,c[2]+R*.72),(R*.17,R*.12,R*.17),16,10),NS('hlpm',(1,.93,.75),5),0);return h
def peluit(par=None,s=1.):   # peluit merah + tali
    e=emp();m=mat('plt',(.85,.03,.03),.25,coat=.6);cyl('p1',(0,0,0),.013*s,.016*s,m,rot=(0,pi/2,0),bev=.002,par=e,N=24);box('p2',(0,-.017*s,.0075*s),(.0145*s,.034*s,.011*s),m,.002,par=e);box('p3',(0,-.010*s,.0145*s),(.010*s,.006*s,.002*s),mat('plh',(.02,.0,.0),.6),0,par=e);cyl('p4',(0,.016*s,.004*s),.004*s,.003*s,mat('plr',(.8,.8,.8),.2,metal=1),rot=(0,pi/2,0),bev=0,par=e,N=14);MV.append(e)
    if par:e.parent=par
    return e
def kalung(h,s=1.5):   # peluit digantung di leher (menempel tulang dada)
    u=uk(h);k=h.H['neck01'];R=u['R'];m=mat('tlpl',(.85,.84,.80),.7);zb=u['s'].z-u['L']*.42;P=[]
    for q in np.linspace(-1,1,21):
        x=q*R*.62*(1-.0*q);z=zb+(k.z+.03*0-zb)*abs(q)**1.25;r=h.H['spine01']
        P.append(V((x*abs(q)**.6,0,z)))
    dg=bpy.context.evaluated_depsgraph_get();o=h.shirt;sw=h.P[:,1];Q=[]
    for p in P:
        d=(np.abs(h.P[:,0]-p.x)<.05/h.f)&(np.abs(h.P[:,2]-p.z)<.05/h.f)&(h.W['head']<.5);y=float(h.P[d][:,1].min()) if d.any() else k.y;Q.append(V((p.x,y-.030/h.f,p.z)))
    for i in range(3):Q=[Q[0]]+[(Q[j-1]+Q[j]*2+Q[j+1])/4 for j in range(1,len(Q)-1)]+[Q[-1]]
    vs=[];fs=[];_tabung(vs,fs,Q,.0035/h.f,n=6);a=h.headobj('tali',vs,fs,m,0);a.vertex_groups['head'].name='spine01';e=peluit(None,s);c=Q[10];h.plt=(e,c)
    def f():
        up();e.matrix_world=h.o.matrix_world@h.pm['spine01']@h.rest['spine01'].inverted()@M.Translation(c+V((0,-.012/h.f,-.02/h.f)))@Euler((.9,0,0)).to_matrix().to_4x4()@M.Scale(1/h.f,4)
    return f
