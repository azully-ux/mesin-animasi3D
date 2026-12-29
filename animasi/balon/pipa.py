"""python3 pipa.py : encode tiap shot begitu gambarnya lengkap (jalan barengan garap.py), terus gabung + suara -> hasil/BALON_PULANG.mp4"""
import os,json,subprocess,time,sys
N=json.load(open('jumlah.json'));S_=list(json.load(open('waktu.json'))['_d']);os.makedirs('ruas',exist_ok=True);os.makedirs('hasil',exist_ok=True)
lama=lambda p:os.path.exists(p) and os.path.getmtime(p)<time.time()-3
siap=lambda s:s[0]=='X' or all(lama(f'akhir/{s}_{f:04d}.png') for f in range(N[s]))
sisa=[s for s in S_ if not os.path.exists(f'ruas/{s}.mp4')]
while sisa:
    for s in list(sisa):
        if siap(s):
            c=subprocess.run(['python3','ruas.py','akhir',s,f'ruas/_{s}.mp4'],capture_output=True,text=True);print(s,c.returncode,c.stdout.strip()[-60:],c.stderr[-300:] if c.returncode else '',flush=True)
            if c.returncode:sys.exit(1)
            os.replace(f'ruas/_{s}.mp4',f'ruas/{s}.mp4');sisa.remove(s)
    time.sleep(5)
subprocess.run(['python3','gabung.py','suara'],check=True);open('ruas/daftar.txt','w').write(''.join(f"file '{s}.mp4'\n" for s in S_))
subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i ruas/daftar.txt -i jadi/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -t 180 -movflags +faststart hasil/BALON_PULANG.mp4',shell=True,check=True);print('PIPA SELESAI',flush=True)
