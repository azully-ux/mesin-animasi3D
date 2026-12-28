"""Musik penutup buatan sendiri: pad gesek + piano + lonceng, naik perlahan (D mayor)."""
import mido,subprocess,random,numpy as np,soundfile as sf
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';SR=48000
def epik(wav,d):
    r=random.Random(7);b=60/76;m=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=500000));e=[]
    for ch,pr,pan,vol in((0,48,64,84),(1,0,58,92),(2,42,74,82),(3,9,84,58),(4,60,48,66),(5,52,64,62)):e+=[(0,0,mido.Message('program_change',channel=ch,program=pr)),(0,1,mido.Message('control_change',channel=ch,control=10,value=pan)),(0,1,mido.Message('control_change',channel=ch,control=7,value=vol)),(0,1,mido.Message('control_change',channel=ch,control=91,value=80))]
    def n(ch,bt,p,q,v):
        a=max(0,bt*b+r.gauss(0,.006));z=min(d+.4,a+q*b)
        if a<d-.05:e.extend([(a,3,mido.Message('note_on',channel=ch,note=p,velocity=int(max(1,min(127,v+r.gauss(0,3)))))),(z,2,mido.Message('note_off',channel=ch,note=p))])
    A=[(38,(62,66,69)),(35,(59,62,66)),(31,(59,62,67)),(33,(57,61,64))];B=int(d/b/4)+1;ML=[[(0,78),(2,76)],[(0,74),(1.5,76),(3,78)],[(0,79),(2,78),(3,76)],[(0,76),(2,81)]]
    for br in range(B):
        o=br*4;k=min(1,(br+1)/max(2,B-1.5));a,c=A[br%4]
        for p in c:n(0,o,p,4.1,50+38*k);n(1,o,p,3.5,44+18*k)
        n(2,o,a+12,4,60+25*k);n(2,o,a,4,50+25*k)
        for i in range(8):n(1,o+i*.5,(c+(c[1]+12,))[(0,1,2,3,2,1,2,1)[i]]+12*(i in(3,)),.7,38+26*k)
        for q,p in ML[br%4]:n(3,o+q,p,1.6,44+22*k);br>=1 and n(4,o+q,p-12,1.9,46+34*k)
        if br>=2:
            for p in c:n(5,o,p+12,4,48+30*k)
            for q in(0,2):n(9,o+q,41,.6,58+30*k)
            n(9,o,49,2,50+25*k)
    e.sort(key=lambda x:(x[0],x[1]));w=0
    for a,_,g in e:k=int(round(a*1920));g.time=k-w;w=k;t.append(g)
    t.append(mido.MetaMessage('end_of_track',time=1920));m.save(wav+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-R','1','-C','0','-F',wav,SF,wav+'.mid'],check=True,capture_output=True)
    x,_=sf.read(wav);k=int(.9*SR);i=int(d*SR);x=x[:i+k];x[i:]*=(np.linspace(1,0,k)**1.5)[:len(x)-i,None];return x
