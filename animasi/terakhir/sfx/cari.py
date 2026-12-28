import re,subprocess,time,sys,html,urllib.parse,os
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36';D='/home/user/animasi/terakhir/sfx/cari/'
def get(u,o=None):r=subprocess.run(['curl','-sL','-m','25','-A',UA,u]+(['-o',o] if o else []),capture_output=True);return r.stdout.decode('utf8','ignore')
for q in sys.argv[1:]:
    k,q=q.split('=');q,dr=q.split('@') if '@' in q else (q,'0.3 TO 14');h=get('https://freesound.org/search/?q='+urllib.parse.quote(q)+'&f='+urllib.parse.quote(f'license:"Creative Commons 0" duration:[{dr}]')+'&s='+urllib.parse.quote('Downloads (most first)'));it=[]
    for x in re.findall(r'<div[^>]*class="bw-player[^>]*>',h,re.S):
        a=re.search(r'data-sound-id="(\d+)"',x);b=re.search(r'data-mp3="([^"]+)"',x);c=re.search(r'data-title="([^"]*)"',x)
        if a and b:it.append((a.group(1),b.group(1),html.unescape(c.group(1)) if c else ''))
    print('##',k,len(h),len(it),flush=True)
    for i,m,t in it[:4]:time.sleep(1);get(m,f'{D}{k}_{i}.mp3');open(D+'LISENSI.txt','a').write(f'{k}_{i}.mp3 | {t} | freesound.org/s/{i} | CC0\n');print(k,i,t[:70],flush=True)
    time.sleep(6)
