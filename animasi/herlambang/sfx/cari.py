import re,subprocess,time,sys,html,urllib.parse
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36'
def get(u,o=None):
    r=subprocess.run(['curl','-sL','-m','25','-A',UA,u]+(['-o',o] if o else []),capture_output=True);return r.stdout.decode('utf8','ignore')
for q in sys.argv[1:]:
    k,q=q.split('=');h=get('https://freesound.org/search/?q='+urllib.parse.quote(q)+'&f='+urllib.parse.quote('license:"Creative Commons 0" duration:[0.3 TO 14]')+'&s='+urllib.parse.quote('Downloads (most first)'))
    it=re.findall(r'data-sound-id="(\d+)".*?data-mp3="([^"]+)".*?data-title="([^"]*)"',h,re.S) or []
    if not it:
        b=re.findall(r'<div[^>]*class="bw-player[^>]*>',h,re.S);it=[(re.search(r'data-sound-id="(\d+)"',x).group(1),re.search(r'data-mp3="([^"]+)"',x).group(1),(re.search(r'data-title="([^"]*)"',x) or [0,''])[1]) for x in b if 'data-mp3' in x]
    print('##',k,len(h),len(it),flush=True)
    for i,m,t in it[:4]:
        time.sleep(1.2);get(m,f'{k}_{i}.mp3');print(k,i,html.unescape(t)[:70],flush=True)
    time.sleep(9)
