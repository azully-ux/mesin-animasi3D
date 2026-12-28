_c='cari/'
REK=dict(geser=(_c+'geser_235808.mp3',.5,1.3,.13,dict(masuk=.05,hi=8000)),kardus=(_c+'kardus_235807.mp3',0,1.3,.15,dict(hi=9000)),sapu=(_c+'sapu_118975.mp3',0,4.3,.10,dict(potong=1,masuk=.05,ekor=.2,hi=9000)),
 gumam=(_c+'gumam_653920.mp3',4,5,.10,dict(potong=1,masuk=.4,ekor=.3,hi=6000)),isak=(_c+'isak.mp3',0,1.4,.07,dict(masuk=.05,hi=7000)),langkah=(_c+'langkah.mp3',0,3.2,.11,dict(potong=1,masuk=.1,hi=6000,gema=0)),
 bersin1=(_c+'bersin_383786.mp3',1.35,.9,.17,dict(hi=9000)),bersin2=(_c+'bersin_505250.mp3',.95,.95,.17,dict(hi=9000,p=.3)),balik=(_c+'balik_397548.mp3',0,.5,.10),kunci=(_c+'kunci.mp3',0,.9,.10,dict(hi=9000)),
 pintubesi=(_c+'pintubesi_214233.mp3',1.15,2.6,.17,dict(hi=7000,masuk=.03)),pintu=(_c+'pintu_219492.mp3',0,1.4,.10,dict(hi=6000)),sepatu=(_c+'sepatu_571801.mp3',.4,3.,.12,dict(potong=1,hi=8000)),palu=(_c+'palu_173941.mp3',.2,.45,.16,dict(hi=7000)),
 kertas=(_c+'kertas_211246.mp3',.3,1.5,.10,dict(masuk=.05)),gerbang=(_c+'gerbang_336888.mp3',0,4.5,.12,dict(potong=1,ekor=.6,masuk=.2,hi=3500)),dug=(_c+'dug.mp3',0,2.8,.22,dict(hi=1200)))
import glob as _g
for _n,(_f,*_r) in list(REK.items()):   # nama tanpa nomor: ambil unduhan pertama yang ada
    if not os.path.exists(HERE+'sfx/'+_f):
        _L=sorted(_g.glob(HERE+'sfx/'+_f[:-4]+'_*.mp3'));_L=[q for q in _L if os.path.getsize(q)>3000]
        if _L:REK[_n]=(_L[0][len(HERE+'sfx/'):],*_r)
        else:REK.pop(_n)
