"""potong suara asli per kalimat; jeda di dalam kalimat dipendekkan"""
import numpy as np,soundfile as sf,json
x,sr=sf.read('suara/semua.wav');J={}
P=dict(N1=[(.08,3.65)],N2=[(4.33,5.74),(6.17,7.01)],N3=[(7.52,8.70),(9.08,10.23)],N4=[(10.71,11.54),(11.96,13.85)],N5=[(14.27,16.53)],N6=[(17.02,19.41)],N7=[(19.93,20.19),(20.71,21.75),(22.09,22.64)],N8=[(23.17,25.14)],N9=[(25.60,27.60)],N10=[(27.96,29.30),(29.64,30.39)],
 K1=[(31.0,33.26)],K2=[(33.83,35.47)],K3=[(35.86,37.06)],K4=[(37.60,38.87)],M1=[(39.30,40.27),(40.60,42.09)],M2=[(42.60,44.21)],M3=[(44.71,47.24)],M4=[(47.70,49.05)],M5=[(49.59,52.70)],M6=[(53.24,55.20),(55.55,56.99)],M7=[(57.46,58.51),(58.93,61.46)],R1=[(61.86,64.01)],R2=[(64.53,65.88)],L1=[(66.26,67.66),(67.99,69.59)],L2=[(70.07,73.35)])
G=dict(N7=.34,N2=.16)
for k,v in P.items():
    o=[]
    for i,(a,b) in enumerate(v):
        y=x[max(0,int((a-.03)*sr)):int((b+.07)*sr)].copy();n=int(.012*sr);y[:n]*=np.linspace(0,1,n);n=int(.05*sr);y[-n:]*=np.linspace(1,0,n);o+=([np.zeros(int((G.get(k,.17)-.10)*sr))] if i else [])+[y]
    y=np.r_[np.zeros(int(.06*sr)),*o,np.zeros(int(.15*sr))];sf.write(f'suara/{k}.wav',y,sr,subtype='PCM_16');J[k]=[f'/home/user/animasi/anakkecil/suara/{k}.wav',.07,round(len(y)/sr-.20,3)]
json.dump(J,open('suara_pakai.json','w'),indent=0)
