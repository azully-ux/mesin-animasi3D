EVS=.0
def upd(t):pass
if shot[0]=='X':
    box('lt',(0,0,-.03),(8,8,.06),mat('a',(.20,.19,.18),.9),0);box('dn',(0,1.6,2),(8,.1,4),mat('b',(.24,.25,.25),.9),0);dunia((.3,.34,.42),.25);light('AREA',(-1.3,-1.6,2.6),(0,.4,1.5),60,.9,(1,.86,.70));light('AREA',(1.6,.6,2.2),(0,.4,1.5),35,.6,(.5,.7,1))
    A={'1':hantu,'2':hantu,'3':mamahh,'4':bocah,'5':hantu,'6':remaja}[shot[1]]();A.o.location=(0,.4,0)
    def upd(t):
        if shot=='X1':A.o.rotation_euler=(0,0,pi);dirih(A,0,t=t);cam((0,-4.2,1.5),(0,.4,1.12),42)
        if shot in('X2','X5'):
            A.o.rotation_euler=(0,0,pi);dirih(A,pi*min(1,t),t=t);c=mata_(A);cam((c.x,c.y-(1.1 if shot=='X2' else 4),c.z-.05),c-V((0,0,.08 if shot=='X2' else .6)),42)
        if shot in('X3','X4','X6'):diri(A,senyum=.6,look=(0,0),jaw=.1);c=mata_(A);cam((.05,c.y-(1.15 if t<.5 else 3.2),c.z),c-V((0,0,.08 if t<.5 else .55)),42)

elif shot[0]=='F':   # ---------- foto ulang tahun jam 00:00 (dipotret sekali; HANTU=0 = tanpa sosok, dicampur di foto.py)
    EVS=.95;u_={'0':1,'4':4,'5':5,'6':6,'7':7,'8':8,'A':10,'B':13}[shot[1]];pestafoto(min(u_,9))
    if u_==13:K=remaja();K.o.scale=(.93,)*3
    else:K=bocah(s={1:.80,4:.80,5:.84,6:.88,7:.92,8:.96,10:1.04}[u_],nm='bocah1',botak=u_==1);topiultah(K)
    K.o.location=(.16,.90,0);HB=None
    if os.environ.get('HANTU')!='0':
        if 4<=u_<=7:HB=hantu();HB.o.rotation_euler=(0,0,pi)
        if u_>=8:HB=bocah(sedih=1,s=1.,nm='bocah2')
    P_={4:(-.98,6.3),5:(-.70,3.75),6:(-.52,2.55),7:(-.10,1.34),8:(-.92,5.7),10:(-.68,3.5),13:(-.42,1.75)}
    if HB:HB.o.location=(*P_[u_],0)
    q=K.top/1.66;T_=lambda s,x,y,z,pol,ar,tl:((s*x*q,y*q,z*q),(s*pol[0],pol[1],pol[2]),(s*ar[0],ar[1],ar[2]),(s*tl[0],tl[1],tl[2]))
    TPK=dict([('hand'+a,T_(b,.045,-.30,1.22,(1,.3,-.5),(-.25,-.35,.9),(-1,.1,.1))) for a,b in(('.L',1),('.R',-1))]+[('curl.L',.08),('curl.R',.08)])   # tepuk tangan
    ATS=dict([('hand'+a,T_(b,.30,-.10,1.72,(1,.3,-.3),(.15,-.1,1),(0,-1,.1))) for a,b in(('.L',1),('.R',-1))]+[('curl.L',.12),('curl.R',.12)])   # dua tangan ke atas
    DMP=lambda s:T_(s,.17,-.20,1.03,(1,.4,-.6),(-.35,-.85,.1),(-.1,.1,-1))
    PCE={'hand.R':T_(-1,.22,-.26,1.40,(1,.3,-.6),(.1,-.1,1),(0,-1,.1)),'curl.R':(.75,.02,.02,.95,.95),'hand.L':DMP(1),'curl.L':.3}
    KKU={'hand.L':T_(1,.24,-.04,.86,(.5,1,0),(0,-.05,-1),(-1,0,0)),'hand.R':T_(-1,.24,-.04,.86,(.5,1,0),(0,-.05,-1),(-1,0,0)),'curl.L':.12,'curl.R':.12}
    JMP={'hand.R':T_(-1,.17,-.33,1.22,(1,.3,-.6),(.75,-.55,.15),(.1,.5,.9)),'curl.R':(.02,.95,.95,.95,.95),'hand.L':T_(1,.20,-.02,1.0,(1,.5,-.2),(-.5,-.3,-.6),(-1,0,0)),'curl.L':.5}
    POSE={1:dict(TPK,head=(.06,0,.05),senyum=1.0,naik=.9),4:dict(PCE,head=(-.02,.10,.06),senyum=1.1,naik=.8),5:dict(ATS,head=(-.10,-.05,0),jaw=.35,senyum=1.3,naik=1.1),6:dict(spine=(.34,0,0),neck=(.10,0,0),head=(-.05,0,0),jaw=.10,senyum=-.7,naik=.6,lid=.2,**{'hand.L':DMP(1),'hand.R':DMP(-1),'curl.L':.3,'curl.R':.3}),7:dict(KKU,head=(0,-.07,.10),senyum=.2,naik=.5,cemas=.6,look=(.25,0)),8:dict(KKU,head=(.03,0,0),senyum=2.2,naik=.1,lid=-.5),10:dict(JMP,head=(.02,.12,0),senyum=2.2,naik=.1,lid=-.4),13:dict(TPK,head=(.08,0,-.04),senyum=1.9,naik=.0,lid=-.3)}[u_]
    def upd(t):
        diri(K,**POSE)
        if HB:
            if u_<8:
                kw={'hand.R':((-.22,.40,1.13),(-1,.5,-.2),(-.1,.85,-.45),(0,-.45,-1)),'curl.R':.12} if u_==7 else {};dirih(HB,1.25 if u_==7 else 0,bungkuk=.30 if u_==7 else .42,**kw)
            else:diri(HB,spine=(.10,0,0),head=(.02,0,0),jaw=.10,senyum=-1.6,naik=1.2,cemas=2.,lid=.1)
        cam((-.18,-1.62,1.36),(-.18,1.0,1.26),37,None)
elif shot[0] in 'ABCDEG':
    exec(compile(open(RD+'adegan2.py').read(),'adegan2','exec'))
