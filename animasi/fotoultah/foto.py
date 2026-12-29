"""python3 foto.py : render mentah jadi foto cetak lama (warna pudar, bintik, sudut gelap) + tulisan di balik foto"""
import cv2,numpy as np,skia,os
P={'F0':(1,'1'),'F4':(4,'4'),'F5':(5,'5'),'F6':(6,'6'),'F7':(7,'7'),'F8':(8,'8'),'F8k':(8,'8'),'FA':(10,'10'),'FB':(13,'13')};os.makedirs('foto',exist_ok=True)
for k,(u,_) in P.items():
    f=f'fmentah/{k[:2]}{"n" if k=="F8k" else ""}_0000.png'   # F8k = umur 8 di Part 1: pagarnya kosong
    if not os.path.exists(f):print('belum',k);continue
    x=cv2.imread(f)[:,:,:3].astype(np.float32)/255;h,w=x.shape[:2];r=np.random.default_rng(u);tua=max(.35,1-(u/16))
    f2=f'fmentah/{k}n_0000.png'
    if os.path.exists(f2):   # sosoknya samar: dicampur dengan gambar tanpa sosok
        y=cv2.imread(f2)[:,:,:3].astype(np.float32)/255;al={4:.46,5:.40,6:.27,7:.31,8:.42,10:.50,13:.62}[u];d_=np.abs(x-y).max(2);m_=cv2.GaussianBlur((d_>.012).astype(np.float32),(0,0),2.5)[...,None];q_=cv2.GaussianBlur(x,(0,0),1.6);x=y*(1-m_*al)+q_*m_*al
    x=np.clip(x*1.22,0,1)**.92
    g=x.mean(2,keepdims=True);x=g+(x-g)*(1-.35*tua);x=x*(1-.05*tua)+.030*tua;x=np.clip(x,0,1)**np.array([1.10,1.0,.93],np.float32);x*=np.array([1-.13*tua,1-.02*tua,1.04],np.float32)
    x=cv2.GaussianBlur(x,(0,0),.9);n=cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),.9);x+=n[...,None]*.030
    Y,X=np.mgrid[0:h,0:w];d=((X/w-.5)**2+(Y/h-.5)**2)**.5;x*=(1-.75*np.clip(d-.38,0,1)**1.3*1.6)[...,None];x=(np.clip(x,0,1)*255).astype(np.uint8)
    for _ in range(int(5*tua)):p=r.integers(0,[w,h]);a=r.uniform(0,6.3);cv2.line(x,tuple(map(int,p)),(int(p[0]+90*np.cos(a)),int(p[1]+90*np.sin(a))),(200,210,214),1,cv2.LINE_AA)
    s=skia.Surface(w,h);c=s.getCanvas();c.drawImage(skia.Image.fromarray(cv2.cvtColor(x,cv2.COLOR_BGR2RGBA)),0,0)
    t=skia.Typeface('DejaVu Sans Mono');F=skia.Font(t,40);F.setEmbolden(True);c.drawString(f'ULTAH KE-{u}',w-330,h-46,F,skia.Paint(Color=0xE8FF8A2A,AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,1.6)))
    s.makeImageSnapshot().save(f'foto/{k}.png',skia.kPNG)
# balik foto: tulisan anak kecil, goresan tangan
w,h=1200,1600;r=np.random.default_rng(3);a=np.full((h,w,3),(214,222,226),np.float32);z=cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),60)*900;a-=z[...,None]*np.array([.9,.5,.3]);a+=r.normal(size=(h,w,1))*4;a=np.clip(a,0,255).astype(np.uint8)
s=skia.Surface(w,h);c=s.getCanvas();c.drawImage(skia.Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGBA)),0,0)
H={'M':[[(0,1),(.12,0),(.5,.6),(.86,0),(1,1)]],'A':[[(0,1),(.5,0),(1,1)],[(.2,.62),(.8,.6)]],'H':[[(0,0),(.03,1)],[(1,0),(.97,1)],[(0,.5),(1,.47)]],'Y':[[(0,0),(.5,.5)],[(1,0),(.35,1)]],'N':[[(0,1),(.03,0),(.95,1),(1,0)]],'G':[[(.95,.18),(.55,0),(.08,.35),(.12,.8),(.55,1),(.95,.8),(.95,.55),(.55,.55)]],'D':[[(0,0),(.02,1),(.65,.92),(.98,.5),(.6,.06),(-.05,0)]],'I':[[(.5,0),(.5,1)]],'R':[[(0,1),(.02,0),(.8,.1),(.8,.42),(.05,.52),(.95,1)]],'U':[[(0,0),(.08,.85),(.5,1),(.92,.85),(1,0)]],'T':[[(0,.02),(1,0)],[(.5,0),(.48,1)]],'B':[[(0,1),(0,0),(.7,.1),(.7,.4),(.02,.48),(.9,.6),(.85,.92),(0,1)]],'K':[[(0,0),(.02,1)],[(.9,0),(.05,.52),(.95,1)]],',':[[(.4,.9),(.25,1.2)]],'.':[[(.4,.95),(.45,1)]]}
p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,Color=0xE0202634)
def tulis(t,y,sz):
    lw=[.55*sz if q in'I,. ' else sz*.82 for q in t];x=(w-sum(lw)-sz*.22*(len(t)-1))/2
    for q,b in zip(t,lw):
        dy=r.normal()*sz*.05;m=r.normal()*.07
        for g in H.get(q,[]):
            for u in range(2):   # digores dua kali
                P_=skia.Path();Q=[(x+(px+m*(1-py))*b+r.normal()*sz*.022,y+dy+py*sz+r.normal()*sz*.022) for px,py in g];P_.moveTo(*Q[0]);[P_.quadTo(*[(Q[i-1][j]*.5+Q[i][j]*.5)+r.normal()*sz*.02 for j in(0,1)],*Q[i]) for i in range(1,len(Q))];p.setStrokeWidth(sz*(.075 if u==0 else .04));c.drawPath(P_,p)
        x+=b+sz*.22
for t,y,sz in(('MAH,',230,190),('YANG DI',500,140),('RUMAH ITU',720,122),('BUKAN',950,215),('AKU.',1240,235)):tulis(t,y,sz)
s.makeImageSnapshot().save('foto/BALIK.png',skia.kPNG);print('foto jadi')
