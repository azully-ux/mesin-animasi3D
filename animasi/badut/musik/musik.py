"""Backsound horor badut: melodi 'Love is in the Air? Pt. 2', semua instrumen diganti.
0:00-2:14 santai (kotak musik, harpa), 2:14 (sudden contrast) melambat & pelan: biola meliuk, piano rendah, gesek, gelap. Instrumen saja, tanpa efek suara.
Pakai: python3 musik.py HASIL.wav   (butuh fluidsynth + fluid-soundfont-gm, numpy, scipy, soundfile, mido)"""
import sys,os,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np,mido,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
SR=44100;T0=134.0;AKHIR=T0+72.6;DUR=210.;N=int(DUR*SR);B=1.32   # B = ketukan bagian 2 (aslinya .94, jadi lebih lambat)
SF2='/usr/share/sounds/sf2/FluidR3_GM.sf2'
GELAP=-7.6   # keras-pelannya bagian 2
rng=np.random.default_rng(7);S={}
def n(st,t,d,p,v=90): S.setdefault(st,[]).append((t,d,p,int(np.clip(v,1,127))))
db=lambda x:10**(x/20)

# ---------- BAGIAN 1: kotak musik (waktu frasa ngikutin lagu asli) ----------
FR=7.56;P=[T0-.15-FR*(15-i) for i in range(16)]
MA=[(0,1,75),(1,1,74),(2,1.3,72)]                                  # Eb D C
MB=[(0,1,77),(1,1,75),(2,.5,78),(2.5,.5,79),(3,.5,74),(3.5,.9,75)] # F Eb F# G D Eb
BENTUK='AZB'*5   # A = jawaban di Eb, Z = jawaban pindah ke Ab
JAWAB={'A':[(3,70),(4,67),(5,70),(6,67),(7,70)],'Z':[(3,70),(4,68),(5,70),(6,68),(7,70)],'B':[(4,67),(5,70),(6,67),(7,70)]}
for i,k in enumerate(BENTUK):
  b=(P[i+1]-P[i])/8
  for o,d,p in (MB if k=='B' else MA):
    t=P[i]+o*b+rng.normal(0,.008)
    n('kotak',t,d*b+1.2,p,88+rng.integers(-6,6)); n('kotak2',t+.012,d*b+1,p+12,50)
    if i//3 in(1,3,4): n('celes',t+.02,d*b+.6,p-12,60)
    if i//3==2: n('celes',t+.02,d*b+.6,p,74);n('celes',t+.03,d*b+.6,p-12,60)
  for o,p in JAWAB[k]:
    if i==14: break
    n('kotak',P[i]+o*b+rng.normal(0,.01),b*1.2,p,56+rng.integers(-5,5))
    if i>=1: n('petik',P[i]+o*b,.3,p-12,58)
  if 6<=i<14:                                                       # harpa ngalir santai, 2 petikan per ketuk
    for h in range(16):
      ab=(k=='Z' and h>=8) or (k=='B' and h<8);c=(44,51,56,60,63,60,56,51) if ab else (39,46,55,58,63,58,55,46)
      n('harpa',P[i]+h*b/2+rng.normal(0,.008),b*1.5,c[h%8]+12,58+(8 if h%8==0 else 0)+rng.integers(-4,4))
# pembuka: jawaban Bb-G pelan dari jauh
for j in range(16): n('kotak',P[0]-(16-j)*FR/8,1.2,70 if j%2==0 else 67,26+j)
# trill D-Eb, pegasnya makin lemes, nyambung halus ke bagian 2
t=P[14]+3.83
for j,g in enumerate([.47,.48,.52,.6,.74,1.]):
  n('kotak',t,1.2,74 if j%2==0 else 75,74-5*j); t+=g
n('kotak',t-.35,.5,74,40)
# alas: dengung rendah + harmonium jauh
alas1=[];a=0
for c in range(5):
  z=P[3*c+1]+FR/2;x=P[3*c+2]+FR/2 if c<4 else T0-.8
  alas1+=[(a,z,(39,46,55,58)),(z,x,(44 if c<4 else 32,51 if c<4 else 44,56,63 if c<4 else 51))];a=x
for a,b_,ps in alas1:
  n('dengung',a,b_-a,ps[0],70); n('dengung',a,b_-a,ps[0]+ (0 if ps[0]<36 else 12),35)
  for p in ps[1:]: n('harmo',a+.02,b_-a,p,46)

# ---------- BAGIAN 2: pelan, lambat, gelap (piano, gesek, bas, gema kotak musik) ----------
AK={'A':[(0,4,36,(48,51,55)),(4,4,36,(48,51,54))],'Z':[(0,4,36,(48,51,55)),(4,4,32,(47,51,56))],
    'B':[(0,2,41,(48,53,56)),(2,1,38,(48,54,57)),(3,1,31,(47,53,55)),(4,4,36,(48,51,55))]}
for i,k in enumerate('AZBAZBA'):
  q=T0+i*8*B;akhir=i==6
  for o,d,p in (MB if k=='B' else MA):
    t=q+o*B*(1.12 if akhir else 1)+rng.normal(0,.012);L=d*B*1.25
    n('piano',t,L+(6.5 if akhir and o==2 else 0),p-12,70+rng.integers(-5,5));n('piano',t+.015,L,p-24,50)
    if i>=1: n('selo',t,d*B*1.03,p-24,70)
    if i>=3: n('kotak3',t+B*.5,1.5,p,54)                           # kotak musik nyaut telat, kayak dari kamar lain
  if not akhir:
    for o,p in JAWAB[k]: n('piano',q+o*B+rng.normal(0,.014),B*1.2,p-12,50+rng.integers(-4,4))
  for a,e,bass,ch in AK[k]:
    if akhir and a: continue
    L=e*B*(2.1 if akhir else 1.03)
    n('bas',q+a*B,L,bass,72)
    for p in ch: n('alas',q+a*B,L,p,64)
  # biola: melodi meliuk (nada diseret), jawabannya rintihan setengah nada
  for o,d,p in (MB if k=='B' else MA):
    t=q+o*B*(1.12 if akhir else 1);n('biola',t,d*B*.98+(5 if akhir and o==2 else 0),p,88)
    if i>=3: n('biola2',t+.09,d*B*.98+(5 if akhir and o==2 else 0),p-12,80)
  if not akhir:
    for o,p in JAWAB[k]: n('biola',q+o*B,B*.97,p,70)
  # gerombolan biola getar + dua nada tinggi yang nempel setengah nada
  a=80 if k=='Z' else 79;L=8*B*(1.02 if not akhir else .9)
  n('tipis',q,L,a,60);n('tipis',q+2*B,L-2*B,a-1,54)
  if i>=3: n('tipis',q+4*B,L-4*B,a+5,44)
  for o,e,ba,ch in AK[k]:
    if akhir and o: continue
    for p in (ch[0]+12,ch[1]+12,ch[1]+13): n('getar',q+o*B,e*B*(2 if akhir else 1.02),p,66)

for p in (78,79): n('tipis',T0-2.4,2.6,p,44)
for p in (48,51,55): n('alas',T0-2.8,2.9,p,44)
n('bas',T0-1.6,1.7,36,46)

PROG=dict(kotak=10,kotak2=10,kotak3=10,celes=8,petik=45,dengung=43,harmo=20,piano=0,selo=42,bas=43,alas=49,tipis=49,biola=40,biola2=40,getar=44,harpa=46)
SERET={'biola':1.6,'biola2':1.6}   # nada masuk diseret (setengah nada), ujungnya melorot
# gain dB, pan (-1..1), kelompok
MIX=dict(kotak=(0,-.1,1),kotak2=(-13,.35,1),celes=(-11,.3,1),petik=(-13,-.4,1),dengung=(-9,0,1),harmo=(-15,.2,1),
  piano=(-3,-.08,2),selo=(-11,.25,2),bas=(-10,0,2),alas=(-12,-.2,2),tipis=(-15,.4,2),biola=(-6,.2,2),biola2=(-12,-.35,2),getar=(-7,-.45,2),harpa=(-9,-.3,1),kotak3=(-13,.5,2))
def render(st):
  ch=9 if PROG[st]<0 else 0;ev=[]
  for t,d,p,v in S[st]: t=max(0,t);ev+=[(t+max(.03,d),0,p,0),(t,1,p,v)]
  ev.sort(key=lambda e:e[:2]);m=mido.MidiFile(ticks_per_beat=1000);tr=mido.MidiTrack();m.tracks.append(tr)
  tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
  if ch==0: tr.append(mido.Message('program_change',program=PROG[st],channel=0))
  now=0
  if st in SERET:
    g=SERET[st];L=sorted(S[st]);bl=[];lalu=None
    for t,d,p,v in L:
      a=0 if lalu is None else np.clip(lalu-p,-g,g)
      if a==0: a=-.6
      for u in np.linspace(0,1,24): bl.append((t+u*.42,2,a*(1-(3*u*u-2*u**3)),0))       # seret masuk
      for u in np.linspace(0,1,10):
        if d>1.2: bl.append((t+d-.3+u*.28,2,-.45*u,0))                                    # ujung melorot
      lalu=p
    ev=sorted(ev+bl,key=lambda e:(round(e[0]*1000),{0:0,2:1,1:2}[e[1]]))
  for t,o,p,v in ev:
    x=round(t*1000)
    if o==2: tr.append(mido.Message('pitchwheel',pitch=int(np.clip(p/2*8191,-8191,8191)),channel=ch,time=x-now));now=x;continue
    tr.append(mido.Message('note_on',note=p,velocity=v,channel=ch,time=x-now));now=x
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
def rata(y,kuat,f=1.2):
  e=np.sqrt(np.maximum(sosfiltfilt(butter(1,f,'low',fs=SR,output='sos'),(y if y.ndim==1 else y.mean(1))**2),1e-9));ref=np.percentile(e[int(T0*SR):int(AKHIR*SR)],75)
  k=np.clip((ref/e)**kuat,.25,1.6);return y*(k if y.ndim==1 else k[:,None])
def main(out):
  bus={1:np.zeros((N,2)),2:np.zeros((N,2))}
  with ThreadPoolExecutor(4) as ex:
    for st,y in ex.map(render,S):
      g,pan,k=MIX[st]
      if st in('kotak','kotak2','celes'): y=.75*goyang(y,3,.55)+.4*goyang(y,8,.31,1.3)   # dua kotak musik sumbang tipis
      if st=='kotak3': y=fil(.7*goyang(y,14,.43)+.6*goyang(y,24,.9,2),2600,'low')
      if st in('biola','biola2'): y=rata(fil(.8*goyang(y,5,.5)+.35*goyang(y,15,.33,2),5200,'low'),.4)
      if st in('getar','tipis'): y=y*(.52+.48*np.sin(2*np.pi*(T-T0)/(4*B)-1.6))   # ngembang-ngempis kayak napas
      if st=='piano': y=rata(fil(.75*goyang(y,3,.4)+.4*goyang(y,9,.27,1),2400,'low'),.55)   # piano tua, agak fals
      bus[k]+=db(g)*y[:,None]*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.41
  bus[2]=rata(bus[2],.6)
  b1=bus[1]*.8+.55*gema(bus[1],3.6,3800,1)
  b1*=np.interp(T,[0,1.5,T0-2.5,T0+2.5],[0,1,1,0])[:,None]         # memudar sambil bagian 2 masuk: tanpa hentakan
  b2=bus[2]*.75+.75*gema(bus[2],4.2,2600,2)
  b2*=np.interp(T,[AKHIR-6,DUR-.3],[1,0])[:,None]
  y=b1+b2*db(GELAP)
  y=sosfiltfilt(butter(2,28,'high',fs=SR,output='sos'),y,axis=0)
  y*=np.interp(T,[DUR-.4,DUR],[1,0])[:,None]
  sf.write(out,y/abs(y).max()*.9,SR,subtype='PCM_24')
if __name__=='__main__': main(sys.argv[1])
