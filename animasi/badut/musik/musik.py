"""Backsound horor badut: melodi 'Love is in the Air? Pt. 2', semua instrumen diganti.
0:00-1:04 kotak musik pelan, 1:04 (sudden contrast) meledak jadi gelap & mencekam sampai habis.
Pakai: python3 musik.py HASIL.wav   (butuh fluidsynth + fluid-soundfont-gm, numpy, scipy, soundfile, mido)"""
import sys,os,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np,mido,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
SR=44100;T0=64.0;AKHIR=136.3;DUR=138.6;N=int(DUR*SR);B=.9375
SF2='/usr/share/sounds/sf2/FluidR3_GM.sf2'
rng=np.random.default_rng(7);S={}
def n(st,t,d,p,v=90): S.setdefault(st,[]).append((t,d,p,int(np.clip(v,1,127))))
db=lambda x:10**(x/20)

# ---------- BAGIAN 1: kotak musik (waktu frasa ngikutin lagu asli) ----------
P=[18.45,25.93,33.57,41.18,48.71,56.26,63.80]
MA=[(0,1,75),(1,1,74),(2,1.3,72)]                                  # Eb D C
MB=[(0,1,77),(1,1,75),(2,.5,78),(2.5,.5,79),(3,.5,74),(3.5,.9,75)] # F Eb F# G D Eb
BENTUK='AZBAZB'   # A = jawaban di Eb, Z = jawaban pindah ke Ab
JAWAB={'A':[(3,70),(4,67),(5,70),(6,67),(7,70)],'Z':[(3,70),(4,68),(5,70),(6,68),(7,70)],'B':[(4,67),(5,70),(6,67),(7,70)]}
for i,k in enumerate(BENTUK):
  b=(P[i+1]-P[i])/8
  for o,d,p in (MB if k=='B' else MA):
    t=P[i]+o*b+rng.normal(0,.008)
    n('kotak',t,d*b+1.2,p,88+rng.integers(-6,6)); n('kotak2',t+.012,d*b+1,p+12,50)
    if i>=3: n('celes',t+.02,d*b+.6,p-12,60)
  for o,p in JAWAB[k]:
    if i==5: break
    n('kotak',P[i]+o*b+rng.normal(0,.01),b*1.2,p,56+rng.integers(-5,5))
    if i>=1: n('petik',P[i]+o*b,.3,p-12,58)
# trill D-Eb, pegasnya makin lemes, berhenti di D (nggantung) lalu hening
t=59.62+.47
for j,g in enumerate([.47,.48,.52,.6,.74,1.]):
  n('kotak',t,1.2,74 if j%2==0 else 75,74-5*j); t+=g
n('kotak',t-.35,.5,74,40)
# alas: dengung rendah + harmonium jauh
for a,b_,ps in [(0,29.75,(39,46,55,58)),(29.75,37.4,(44,51,56,58)),(37.4,52.5,(39,46,55,58)),(52.5,63.2,(32,44,51,56))]:
  n('dengung',a,b_-a,ps[0],70); n('dengung',a,b_-a,ps[0]+ (0 if ps[0]<36 else 12),35)
  for p in ps[1:]: n('harmo',a+.02,b_-a,p,46)

# ---------- BAGIAN 2: gelap, mencekam (tanpa irama sirkus) ----------
# nada melodi sama, akornya digelapin; pedal C di bawah + setengah nada nyelip
def akor(k,b,s):
  if k=='B': return [(41,(53,56,60)),(41,(53,56,60)),(38,(54,57,60)),(31,(55,59,62))][b] if b<4 else (36,(48,51,55))
  if k=='Z' and b>=4: return 32,(56,59,63)
  return (36,(48,51,55)) if b<4 else ((42,(48,51,54)) if s else (36,(48,51,55)))
for i in range(9):
  s,k=divmod(i,3);k='AZB'[k];q=T0+i*8*B
  for o,d,p in (MB if k=='B' else MA):
    t=q+o*B;L=d*B*1.02
    n('koor',t,L,p-12,122);n('koor',t,L,p-24,118);n('orgel',t,L,p-12,112);n('orgel',t,L,p-24,112)
    n('senar',t,L,p-12,122);n('senar',t,L,p,108);n('tromb',t,L,p-24,122)
    n('kotak3',t+.01,1.2,p+12,100)                                # kotak musik tadi, sekarang rusak
    if s>=0: n('senar',t,L,p+12,108)
    if s==2: n('tremolo',t,L,p+12,124);n('koor',t,L,p,122)
  for o,p in JAWAB[k]:
    t=q+o*B
    for st,tr,v in (('koor',-12,104),('koor',-24,104),('orgel',-24,92),('senar',-12,106)): n(st,t,B,p+tr,v)
    n('kotak3',t+.01,1.,p,84)
    if s==2: n('tremolo',t,B,p+12,110)
  for a,e in ((0,2),(2,3),(3,4),(4,8)) if k=='B' else ((0,4),(4,8)):
    bass,ch=akor(k,a,s)
    n('bas',q+a*B,(e-a)*B,bass,122);n('bas',q+a*B,(e-a)*B,bass-12 if bass>=40 else bass+12,110)
    for p in ch: n('alas',q+a*B,(e-a)*B,p,96)
    n('getar',q+a*B,(e-a)*B,ch[0]+37,72+18*s);n('getar',q+a*B,(e-a)*B,ch[0]+36,72+18*s)
  for b in range(8):
    if i==8 and b>=4: break
    bass,ch=akor(k,b,s);t=q+b*B
    if b%4==0: n('taiko',t,1.5,36,127);n('taiko',t,1.5,43,120)     # detak jantung raksasa: DUM-dum
    if b%2==0: n('taiko',t,1.,40,118);n('taiko',t+.28,1.,38,96)
    if s>=1 or k!='A':                                             # gesekan rendah ngejar
      for j in range(4): n('kejar',t+j*B/4,B*.2,bass+12+(1 if j==3 else 0),122 if j==0 else 96);n('kejar',t+j*B/4,B*.2,bass+24+(1 if j==3 else 0),112 if j==0 else 84)
    if s==2:
      n('taiko',t+B*.5,.6,43,112);n('taiko',t+B*.75,.6,45,104)
  if k=='B':                                                       # gulungan naik ke putaran berikut
    for j in range(16): n('taiko',q+6*B+j*B/8,.3,41,50+5*j) if i<8 else None
q=T0+68*B
for p in (24,36,48,49,54,60,61,66): n('orgel',q,AKHIR-q+.3,p,122);n('koor',q,AKHIR-q+.3,p+12,124)
for p in (75,76,81,82,87,88): n('getar',q,AKHIR-q+.3,p,122)
for j in range(int((AKHIR-q)/.117)): n('taiko',q+j*.117,.3,38,60+j)

PROG=dict(kotak=10,kotak2=10,kotak3=10,celes=8,petik=45,dengung=43,harmo=20,koor=52,orgel=19,senar=48,tromb=57,tremolo=44,bas=43,alas=49,getar=44,taiko=116,kejar=48)
# gain dB, pan (-1..1), kelompok
MIX=dict(kotak=(0,-.1,1),kotak2=(-13,.35,1),celes=(-11,.3,1),petik=(-13,-.4,1),dengung=(-9,0,1),harmo=(-15,.2,1),
  kotak3=(-3,.3,3),koor=(4,0,2),orgel=(-1,-.15,2),senar=(3,-.25,2),tromb=(-3,.2,2),tremolo=(-2,.4,2),bas=(-10,0,2),alas=(-16,.3,2),getar=(-11,-.5,2),taiko=(2,0,2),kejar=(-6,.15,2))
def render(st):
  ch=9 if PROG[st]<0 else 0;ev=[]
  for t,d,p,v in S[st]: t=max(0,t);ev+=[(t+max(.03,d),0,p,0),(t,1,p,v)]
  ev.sort();m=mido.MidiFile(ticks_per_beat=1000);tr=mido.MidiTrack();m.tracks.append(tr)
  tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
  if ch==0: tr.append(mido.Message('program_change',program=PROG[st],channel=0))
  now=0
  for t,o,p,v in ev:
    x=round(t*1000);tr.append(mido.Message('note_on',note=p,velocity=v,channel=ch,time=x-now));now=x
  with tempfile.TemporaryDirectory() as d:
    m.save(d+'/a.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.35','-r',str(SR),'-F',d+'/a.wav',SF2,d+'/a.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    y,_=sf.read(d+'/a.wav')
  y=y.mean(1)[:N];y=np.pad(y,(0,N-len(y)));return st,y/(abs(y).max()+1e-9)
T=np.arange(N)/SR
def geser(y,sen):              # goyang nada (sen), kayak pita/pegas rusak
  pos=np.cumsum(2**(sen/1200))-1;return np.interp(pos+(np.arange(N)-pos)*0,np.arange(N),y)
def goyang(y,dalam,f,ph=0): return np.interp(np.arange(N)+dalam/1200*np.log(2)*SR/(2*np.pi*f)*np.sin(2*np.pi*f*T+ph),np.arange(N),y)
def fil(y,f,j): return sosfilt(butter(2,f,j,fs=SR,output='sos'),y,axis=0)
def gema(y,det,gelap,seed):
  r=np.random.default_rng(seed);m=int(det*SR);t=np.arange(m)/SR
  ir=r.normal(size=(m,2))*np.exp(-6.9*t/det)[:,None];ir=fil(fil(ir,gelap,'low'),180,'high');ir/=np.sqrt((ir**2).sum(0))
  return np.stack([fftconvolve(y[:,c],ir[:,c])[:N] for c in(0,1)],1)
def main(out):
  bus={1:np.zeros((N,2)),2:np.zeros((N,2)),3:np.zeros((N,2))}
  with ThreadPoolExecutor(4) as ex:
    for st,y in ex.map(render,S):
      g,pan,k=MIX[st]
      if st in('kotak','kotak2','celes'): y=.75*goyang(y,3,.55)+.4*goyang(y,8,.31,1.3)   # dua kotak musik sumbang tipis
      if st=='kotak3': y=.7*goyang(y,38,.43)+.6*goyang(y,55,.9,2)     # pita kusut
      if st in('koor','senar'): y=.7*goyang(y,9,.7)+.6*goyang(y,16,.37,1)
      if st in('orgel','tromb','bas','kejar'): y=np.tanh(3*y)/1.1
      bus[k]+=db(g)*y[:,None]*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.41
  r=np.random.default_rng(3)
  # suasana bagian 1: angin + derit pelan, ngembang di intro
  w=fil(fil(r.normal(size=(N,2)),700,'low'),180,'high');w/=abs(w).max()
  env=np.interp(T,[0,2,10,17,24,58,63],[0,.25,.6,.3,.12,.16,0])*(1+.35*np.sin(2*np.pi*.13*T))
  b1=bus[1]+.28*w*env[:,None]
  b1=b1*.8+.55*gema(b1,3.6,3800,1)
  b1*=np.interp(T,[0,1.5,63.35,63.6],[0,1,1,0])[:,None]        # hening total sebelum 1:04
  fx=np.zeros((N,2))
  def taruh(t0,x,g=1,pan=0):
    i=int(t0*SR);x=x[:max(0,N-i)];fx[i:i+len(x)]+=g*x[:,None]*np.array([1-pan,1+pan])
  def wkt(d): return np.arange(int(d*SR))/SR
  def gergaji(f,d,sen=(-14,0,11)):                                # suara tebal agak fals
    t=wkt(d);fr=np.broadcast_to(f,t.shape);return sum(2*((np.cumsum(fr*2**(c/1200))/SR+.31*j)%1)-1 for j,c in enumerate(sen))/len(sen)
  def braam(f,d=3.4):                                              # terompet kiamat, melorot di ujung
    t=wkt(d);fr=f*2**(-np.clip(t-1.4,0,9)*.9/12);x=gergaji(fr,d)+.8*gergaji(fr*2,d)+.35*gergaji(fr*2*2**(6/12),d)
    x=np.tanh(2.5*x);g=np.exp(-t*2.2);x=fil(x,2600,'low')*g+fil(x,520,'low')*(1-g);return x*np.minimum(t/.012,1)*np.exp(-t*.75)
  def dentum(d=3.):
    t=wkt(d);return np.sin(2*np.pi*np.cumsum(31+85*np.exp(-t*11))/SR)*np.exp(-t*1.6)+.5*fil(r.normal(size=len(t)),900,'low')*np.exp(-t*9)
  def jerit(d,naik=1):                                             # gerombolan biola menjerit, nadanya merayap
    t=wkt(d);x=0
    for c in range(9):
      f=1050*2**(c*.93/12)*2**(naik*(t/d)**1.5*(3+c*.35)/12)*(1+.011*np.sin(2*np.pi*(5+.5*c)*t+c));x=x+gergaji(f,d,(0,))
    x=fil(fil(x/9,900,'high'),5200,'low');return 3*x*np.minimum(t/.03,1)*np.minimum((d-t)/.08,1)*(.65+.35*np.sin(2*np.pi*13*t))
  def napas(d):                                                    # bisikan/napas dekat telinga
    t=wkt(d);x=r.normal(size=len(t));y=sum(sosfilt(butter(2,(a,b),'band',fs=SR,output='sos'),x) for a,b in((700,1000),(1900,2500),(3300,4000)))
    return y*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*6.3*t+2*np.sin(2*np.pi*1.7*t)))
  for i in range(9):
    s,k=divmod(i,3);q=T0+i*8*B
    taruh(q,dentum(),1.15 if k==0 else .8);taruh(q,braam(32.7),.62 if k==0 else .5)
    if i<8: taruh(q+4*B,dentum(),.6);taruh(q+4*B,braam([32.7,25.96,32.7][k]*(2**.5 if k==0 and s else 1)),.42)
    if k==0: taruh(q,jerit(2.6,-1),1.0,.2)
    if s>=1: taruh(q+3*B,jerit(1.6,1),.38,-.6)
    if s==2: taruh(q+5*B,jerit(1.3,1),.45,.6)
    for o,pn in((3.2,-.8),(5.6,.8)): taruh(q+o*B,napas(1.9),.35,pn)
    if k==2 and i<8: taruh(q+6*B,jerit(2*B,3)*np.linspace(.1,1,int(2*B*SR))**2,.8)
  t=wkt(AKHIR-T0-68*B);taruh(T0+68*B,jerit(AKHIR-T0-68*B,2)*np.linspace(.3,1,len(t)),.9);taruh(T0+68*B,braam(32.7,8),.6)
  t=wkt(AKHIR-T0);dr=np.tanh(2*(gergaji(32.7*(1+.004*np.sin(2*np.pi*.21*t)),AKHIR-T0)+.6*gergaji(34.65,AKHIR-T0)))
  taruh(T0,fil(dr,240,'low')*(.8+.2*np.sin(2*np.pi*1.07*t)),.2)      # dengung C lawan Des: gelisah
  b2=bus[2]*.95+.8*fx+.6*bus[3]
  b2=np.tanh(.85*b2)                                                # pecah, digencet
  b2=b2+.42*gema(b2,3.2,3600,2)
  b2=b2+.5*fil(b2,1800,'high')                                 # atasnya digelapin
  # jaga tekanan: bagian yang kendor diangkat, biar intens terus sampai habis
  e=np.sqrt(np.maximum(sosfiltfilt(butter(1,.8,'low',fs=SR,output='sos'),(b2**2).mean(1)),1e-6));ref=np.percentile(e[int(T0*SR):int(AKHIR*SR)],90)
  b2=b2*np.clip((ref/e)**.65,.8,2.2)[:,None];b2=1.15*np.tanh(b2/1.15)
  b2*=(T>=T0-.001)[:,None]
  y=b1*db(-5)+b2*db(-3)
  # ekor melorot 1,6 nada lalu putus
  q=int((T0+68*B)*SR);e=int(AKHIR*SR);m=N-q
  lari=np.interp(np.arange(m),[0,e-q],[0,-1.6]);pos=q+np.cumsum(2**(lari/12))
  for c in(0,1): y[q:,c]=np.interp(pos,np.arange(N),y[:,c])
  tail=y[q:]*np.interp(T[q:],[T[q],AKHIR,AKHIR+.02],[.8,1.25,0])[:,None];y[q:]=tail
  y+=.35*gema(np.where((T>AKHIR-.12)[:,None],y,0),1.9,2500,5)*.6*np.clip((T-AKHIR)/.03,0,1)[:,None]
  y=sosfiltfilt(butter(2,28,'high',fs=SR,output='sos'),y,axis=0)
  y*=np.interp(T,[DUR-.4,DUR],[1,0])[:,None]
  sf.write(out,y/abs(y).max()*.9,SR,subtype='PCM_24')
if __name__=='__main__': main(sys.argv[1])
