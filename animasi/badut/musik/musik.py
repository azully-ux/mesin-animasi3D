"""Backsound horor badut: melodi 'Love is in the Air? Pt. 2', semua instrumen diganti.
0:00-1:04 kotak musik pelan, 1:04 (sudden contrast) orkes sirkus rusak sampai habis.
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

# ---------- BAGIAN 2: orkes sirkus rusak ----------
Cm,Cd,Abm,Fm,D7,G7=(60,63,67),(60,63,66),(59,63,68),(60,65,68),(60,66,69),(59,65,67)
def akor(k,b,s):
  if k=='A': return (36,Cm) if (b<3 or s==0) else (36 if b%2 else 42,Cd if b in(4,6) and s==2 else Cm)
  if k=='Z': return (36,Cm) if b<4 else (32,Abm)
  return [(41,Fm),(41,Fm),(38,D7),(31,G7)][b] if b<4 else (36,Cm)
for i in range(9):
  s,k=divmod(i,3);k='AZB'[k];q=T0+i*8*B
  for o,d,p in (MB if k=='B' else MA):
    t=q+o*B;L=d*B*.96
    for st,tr,v in (('calliope',0,112),('calliope',12,84),('orgel',0,108),('orgel',-12,100),('terompet',-12,112)): n(st,t,L,p+tr,v)
    n('tromb',t,L,p-24,118); n('xilo',t,.3,p+12,110)
    if s>0: n('biola',t,L,p,110);n('biola',t,L,p+12,100)
    if s==2: n('koor',t,L,p-12,115);n('koor',t,L,p,110)
  for o,p in JAWAB[k]:
    t=q+o*B
    for st,tr,v in (('calliope',0,104),('orgel',0,96),('orgel',-12,92),('terompet',-12,104)): n(st,t,B*.8,p+tr,v)
    n('tromb',t,B*.8,p-24,108)
  for b in range(8):
    bass,ch=akor(k,b,s);t=q+b*B
    jeda=i in(2,5) and b==7      # 1 ketuk kosong tiap ganti putaran, lalu dihajar lagi
    if jeda: n('kotak3',t+.08,.5,75,105);n('kotak3',t+.08+.3,.5,74,95);continue
    if i==8 and b>=4: break
    for h in (0,.5):
      n('tuba',t+h*B,B*.24,bass if h==0 else bass+(6 if (s==2 and k!='B') else 7),120)
      n('timp',t+h*B,.3,bass+12 if bass<36 else bass,118 if h==0 else 98); n('drum',t+h*B,.2,36,122)
      for c in ch: n('akordion',t+(h+.25)*B,B*.17,c,112); n('stakato',t+(h+.25)*B,B*.15,c-12,112)
      n('drum',t+(h+.25)*B,.1,38,88)
      if s>=1: n('drum',t+(h+.375)*B,.1,38,62)
    if s>=1 and b>=3:            # lari kromatis turun-naik, bikin pusing
      top=84 if b%2 else 90
      for j in range(8): n('xilo',t+j*B/8,.12,(top-j) if b%2 else (top-6+j),92); n('piko',t+j*B/8,.11,(top-j) if b%2 else (top-6+j),84)
    if b==7:
      for j in range(8): n('drum',t+j*B/8,.08,38,70+7*j)
  for a,e,c in ((0,4,Cm if k!='B' else Fm),(4,8,Abm if k=='Z' else Cm)):
    e2=e if not(i in(2,5) and e==8) else 7
    for p in c: n('tremolo',q+a*B,(e2-a)*B,p+12,100)
    n('tremolo',q+a*B,(e2-a)*B,c[0]+13,70 if s else 45)          # setengah nada nyelip = sumbang
  if i%3==0:
    for p in (36,48,51,54,60): n('hit',q,1.2,p,127)
    n('drum',q,1.5,49,127);n('drum',q,1.5,57,120)
  else: n('drum',q,1.2,49,104)
# ekor: klaster nahan, melorot kayak lagu aslinya, putus mendadak
q=T0+68*B
for p in (36,48,60,63,66,67,72,75,78): n('orgel',q,AKHIR-q+.3,p,122);n('koor',q,AKHIR-q+.3,p,122)
for j in range(int((AKHIR-q)/.06)): n('timp',q+j*.06,.1,36,60+j*1.2);n('drum',q+j*.06,.05,38,50+j*1.2)
for p in (72,73,78,79): n('tremolo',q,AKHIR-q+.3,p,120)

PROG=dict(kotak=10,kotak2=10,kotak3=10,celes=8,petik=45,dengung=43,harmo=20,calliope=82,orgel=19,terompet=59,tromb=57,xilo=13,biola=48,
  koor=52,tuba=58,timp=47,drum=-1,akordion=21,stakato=61,piko=72,tremolo=44,hit=55)
# gain dB, pan (-1..1), kelompok
MIX=dict(kotak=(0,-.1,1),kotak2=(-13,.35,1),celes=(-11,.3,1),petik=(-13,-.4,1),dengung=(-9,0,1),harmo=(-15,.2,1),
  kotak3=(-7,0,3),calliope=(-5,.15,2),orgel=(-3,-.15,2),terompet=(-7,.3,2),tromb=(-6,-.3,2),xilo=(-13,.5,2),biola=(-7,-.4,2),koor=(-6,0,2),
  tuba=(-4,0,2),timp=(-5,.1,2),drum=(-3,0,2),akordion=(-10,-.5,2),stakato=(-11,.45,2),piko=(-17,-.55,2),tremolo=(-10,.4,2),hit=(-4,0,2))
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
      if st in('kotak','kotak2','celes'): y=.75*goyang(y,7,.55)+.45*goyang(y,16,.31,1.3)   # dua kotak musik sumbang tipis
      if st in('calliope','akordion'): y=.7*goyang(y,14,4.8)+.6*goyang(y,30,.7,2)
      if st in('orgel','calliope','tromb','terompet'): y=np.tanh(2.6*y)/1.05
      bus[k]+=db(g)*y[:,None]*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.41
  r=np.random.default_rng(3)
  # suasana bagian 1: angin + derit pelan, ngembang di intro
  w=fil(fil(r.normal(size=(N,2)),700,'low'),180,'high');w/=abs(w).max()
  env=np.interp(T,[0,2,10,17,24,58,63],[0,.25,.6,.3,.12,.16,0])*(1+.35*np.sin(2*np.pi*.13*T))
  b1=bus[1]+.5*w*env[:,None]
  b1=b1*.8+.55*gema(b1,3.6,3800,1)
  b1*=np.interp(T,[0,1.5,63.35,63.6],[0,1,1,0])[:,None]        # hening total sebelum 1:04
  # hantaman 1:04 dan tiap putaran
  for t0,g in((T0,1.),(T0+24*B,.75),(T0+48*B,.85)):
    i=int(t0*SR);m=int(2.6*SR);t=np.arange(m)/SR
    f=34+70*np.exp(-t*9);sub=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.9)
    cr=np.tanh(3*r.normal(size=(m,2)))*np.exp(-t*7)[:,None]*.35
    je=sum(np.sin(2*np.pi*np.cumsum(fr*(1-.12*t/2.6)*(1+.012*np.sin(2*np.pi*7*t)))/SR) for fr in(1244,1318,1760,1865,2637))*np.exp(-t*2.2)*.09  # jerit biola/besi
    bus[2][i:i+m]+=g*(.95*sub[:,None]+cr+je[:,None])
  b2=bus[2]
  b2=np.tanh(.62*b2)                                                # digencet, kasar
  b2=b2+.28*gema(b2,1.7,5200,2)
  # jeda 1 ketuk: orkes dibungkam
  for i in(2,5):
    a=T0+(i*8+7)*B;b2*=np.interp(T,[a,a+.05,a+B-.004,a+B],[1,.03,.03,1])[:,None]
  b2*=(T>=T0-.001)[:,None]
  b3=bus[3]+.5*gema(bus[3],2.,4000,4);b3*=np.interp(T,[T0+24*B-.02,T0+24*B,T0+40*B,T0+40*B+.01,T0+48*B-.02,T0+48*B],[1,0,0,1,1,0])[:,None]
  y=b1*db(-10)+b2*db(-3)+b3*db(-9)
  # ekor melorot 1,6 nada lalu putus
  q=int((T0+68*B)*SR);e=int(AKHIR*SR);m=N-q
  lari=np.interp(np.arange(m),[0,e-q],[0,-1.6]);pos=q+np.cumsum(2**(lari/12))
  for c in(0,1): y[q:,c]=np.interp(pos,np.arange(N),y[:,c])
  tail=y[q:]*np.interp(T[q:],[T[q],AKHIR,AKHIR+.02],[.8,1.25,0])[:,None];y[q:]=tail
  y+=.35*gema(np.where((T>AKHIR-.12)[:,None],y,0),1.9,2500,5)*(T>AKHIR)[:,None]
  y=sosfiltfilt(butter(2,28,'high',fs=SR,output='sos'),y,axis=0)
  y*=np.interp(T,[DUR-.4,DUR],[1,0])[:,None]
  sf.write(out,y/abs(y).max()*.9,SR,subtype='PCM_24')
if __name__=='__main__': main(sys.argv[1])
