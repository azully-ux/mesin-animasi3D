cd /home/user/animasi/tidur; python3 - <<'E'
s=open('tokoh_tidur.py').read();r=open('rambut.py').read();a,b=r.split('def rambutberdiri(');b='def rambutberdiri('+b
i=s.index('def garisrambut(');j=s.index('def kulitkepala(');s=s[:i]+a+s[j:]
i=s.index('def rambutberdiri(');j=s.index('def alishelai(');s=s[:i]+b+s[j:]
s=s.replace("if (z<e.z-.12*R and yy<.60) or h.kup(x,y,z):continue","if h.kup(x,y,z):continue").replace("if z<e.z-R:continue","if z<e.z-1.2*R:continue")
open('tokoh_tidur.py','w').write(s)
E
P=/home/user/animasi/alat; export RX=400 RY=533 SP=24
r(){ python3 cek.py $P/$1.png kamu $2 2>&1 | grep -E "Error|line [0-9]|hilang"; }
r p0 "-1.2 muka" & r p1 "0 muka" & r p2 "-.6 muka" & r p3 "2.5 muka" & wait
for i in 0 1 2 3; do ffmpeg -y -loglevel error -i $P/p$i.png -vf "crop=300:345:13:55,scale=391:450" -frames:v 1 $P/q$i.png; done
ffmpeg -y -loglevel error -i $P/ref_s.png -i $P/q0.png -i $P/q1.png -i $P/q2.png -i $P/q3.png -filter_complex "[0]scale=391:450[r];[r][1][2][3][4]hstack=5" -frames:v 1 $P/u1.png
