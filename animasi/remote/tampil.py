def _mat(s,r,g,b,k,o):   # jenuh, pengali rgb, kontras, geser
    l=(.2126,.7152,.0722);M=[]
    for i,q in enumerate((r,g,b)):M+=[q*k*((1-s)*l[j]+(s if i==j else 0)) for j in(0,1,2)]+[0,o+(1-k)*.5*q]
    return skia.ColorFilters.Matrix(M+[0,0,0,1,0])
def GR(sh,t):
    if BSK<=t<BSK2 or sh=='B9':return skia.Paint(ColorFilter=_mat(.62,.95,1.0,1.05,.96,.012))
    if BEKU<=t<BEKU2:q=ease((t-BEKU)/.12);return skia.Paint(ColorFilter=_mat(1-.45*q,1-.05*q,1,1+.07*q,1,0))
    if t<TEKAN:return skia.Paint(ColorFilter=_mat(1.10,1.02,1.0,.97,1.03,.004))
    if t>=BSK2:return skia.Paint(ColorFilter=_mat(1.02,1.0,.98,.96,1.04,-.012))
    return skia.Paint()
def tulis_(c,tx,x,y,sz,col=0xFFFFFFFF,al=1,rata=0,garis=9):
    f=skia.Font(TF,sz);w=f.measureText(tx);x-=w*rata;c.saveLayerAlpha(None,int(255*al));c.drawString(tx,x,y+4,f,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=garis));c.drawString(tx,x,y,f,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=garis,StrokeJoin=skia.Paint.kRound_Join));c.drawString(tx,x,y,f,skia.Paint(AntiAlias=True,Color=col));c.restore();return w
def ikon(c,nm,x,y,s,al,P_):
    c.saveLayerAlpha(None,int(255*al));c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,4,84,skia.Paint(AntiAlias=True,Color=0x60000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)));c.drawCircle(0,0,80,P_(0xC815110F));w=P_(0xFFFFFFFF)
    if nm=='jeda':[c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(a,-36,22,72),5,5),w) for a in(-32,10)]
    else:
        g=1 if nm=='cepat' else -1
        for a in(-38,4):
            p=skia.Path();p.moveTo(g*a,-34);p.lineTo(g*(a+40),0);p.lineTo(g*a,34);p.close();c.drawPath(p,w)
    c.restore();c.restore()
def garisvhs(c,t,k):
    r=np.random.default_rng(int(t*30))
    for i in range(int(16*k)):y=r.uniform(0,1920);h=r.uniform(2,9);c.drawRect(skia.Rect.MakeXYWH(r.uniform(-300,500),y,r.uniform(300,1200),h),skia.Paint(Color=skia.Color(255,255,255,int(r.uniform(20,95)*k))))
    y=(t*2600)%2300-200;c.drawRect(skia.Rect.MakeXYWH(0,y,1080,90),skia.Paint(Color=skia.Color(255,255,255,int(28*k))))
_W0={s[0]:s for s in SH};EVT=lambda n:[q for m,q in EV if m==n]
def tampil(c,sh,u,t,kotak,P_):
    muncul=lambda a,b,q=.10:ease((t-a)/q)*(1-ease((t-b+.18)/.18))
    if BEKU<=t<BEKU+1.3:ikon(c,'jeda',540,330,.7+.3*spring(t-BEKU),muncul(BEKU,BEKU+1.3),P_)
    if sh=='A3':   # batang volume
        a=KECIL[1]-.25;b=_W0['A3'][1]+_W0['A3'][2]
        if t>a:
            al=ease((t-a)/.15);n=max(0,12-3*sum(t>=KECIL[1]+i for i in(0,.35,.75,1.2)));c.saveLayerAlpha(None,int(255*al));kotak(210,262,660,112,56,0xC815110F);w=P_(0xFFFFFFFF);p=skia.Path();p.moveTo(252,304);p.lineTo(272,304);p.lineTo(298,282);p.lineTo(298,354);p.lineTo(272,332);p.lineTo(252,332);p.close();c.drawPath(p,w);q=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF if n else 0xFFFF5A4D,Style=skia.Paint.kStroke_Style,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap)
            if n:c.drawArc(skia.Rect.MakeXYWH(288,296,40,44),-48,96,False,q)
            else:c.drawLine(312,304,340,332,q);c.drawLine(340,304,312,332,q)
            for i in range(12):kotak(368+38*i,296,24,44,7,0xFFFFCE2E if i<n else 0x40FFFFFF)
            c.restore()
    for q in EVT('mundur'):
        if q<=t<q+.95 and t<TOT:k=muncul(q,q+.95,.06);garisvhs(c,t,k);ikon(c,'mundur',540,330,.8+.2*spring(t-q),k,P_)
    if TEKAN<=t<BSK:k=ease((t-TEKAN)/.10);garisvhs(c,t,k);ikon(c,'cepat',540,330,.8+.2*spring(t-TEKAN),k,P_)
    q=t-BSK
    if 0<=q<.22:c.drawPaint(skia.Paint(Color=skia.Color(255,255,255,int(235*(1-ease(q/.22))))))
    q=t-BSK2
    if 'H4' in _W0 and 0<=q<.30:c.drawPaint(skia.Paint(Color=skia.Color(255,236,205,int(150*(1-ease(q/.30))))))
    def penanda(a,b,atas,bawah,col):   # penanda waktu
        if a<=t<b:
            k=muncul(a,b,.14);s=.85+.15*spring(t-a);c.save();c.translate(540,250);c.scale(s,s);tulis_(c,atas,0,0,62,col,k,.5);tulis_(c,bawah,0,122,128,0xFFFFFFFF,k,.5,13);c.restore()
    a5=_W0['A5'][1];penanda(a5+.12,TEKAN+.02,'HARI INI','18.55',0xFFFFCE2E);penanda(BSK+.10,BSK+3.2,'BESOK','09.00',0xFF9FD0FF);c1=_W0['C2'][1];penanda(_W0['B9'][1]+.05,_W0['B9'][1]+_W0['B9'][2],'BESOK','09.00',0xFF9FD0FF) if 'B9' in _W0 else 0;penanda(_W0['A1'][1]+.10,_W0['A1'][1]+2.6,'HARI INI','16.30',0xFFFFCE2E) if 'B9' in _W0 else 0;penanda(c1+.10,c1+_W0['C2'][2],'HARI INI','18.55',0xFFFFCE2E);'H4' in _W0 and penanda(BSK2+.12,BSK2+2.9,'HARI INI','18.55',0xFFFFCE2E)
    if sh=='C4':
        for i,(h,tx,col) in enumerate((('A','Ikut temen',0xFF2FA8FF),('B','Diam di rumah',0xFFFFB020),('C','Lari keluar',0xFFFF4D5E))):
            v=t-PIL[i]
            if v<=0:continue
            sp=spring(v);dn=.03*max(0,math.sin((t-KOMEN)*7-i*1.1)) if t>KOMEN else 0;k_=.9+.1*sp+dn;c.save();c.translate(540-110*(1-min(1,sp)),640+208*i);c.scale(k_,k_);c.saveLayerAlpha(None,int(255*ease(v/.12)));kotak(-455,-84,910,184,92,0x60000000);kotak(-455,-92,910,184,92,0xEE15110F);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-451,-88,902,176),88,88),skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style,StrokeWidth=8));c.drawCircle(-361,0,72,P_(col));f=skia.Font(TF,96);c.drawString(h,-361-f.measureText(h)/2,34,f,P_(0xFFFFFFFF));c.drawString(tx,-258,29,skia.Font(TF,84),P_(0xFFFFFFFF));c.restore();c.restore()
        if t>KOMEN-.3 and t<SUBS:tulis_(c,'Komen pilihan kamu!',540,490,80,0xFFFFCE2E,ease((t-KOMEN+.3)/.2)*(1-ease((t-SUBS+.15)/.15)),.5)
        v=t-SUBS
        if v>0:
            sp=spring(v);kl=v-.55;tk=.08*math.exp(-((kl)/.06)**2);on=kl>.05;s=(.7+.3*sp)*(1-tk);c.save();c.translate(540,452);c.scale(s*1.35,s*1.35);c.saveLayerAlpha(None,int(255*ease(v/.10)));kotak(-215,-50,430,108,54,0x50000000);kotak(-215,-54,430,108,54,0xFF4A4A50 if on else 0xFFE8202A);tx='SUBSCRIBED' if on else 'SUBSCRIBE';f=skia.Font(TF,50);c.drawString(tx,-f.measureText(tx)/2,17,f,P_(0xFFFFFFFF));c.restore();c.restore()
