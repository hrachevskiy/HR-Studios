# site copy -> offline copy (local fonts, nothing from the network, only the files the deck uses)
import os,re,shutil,subprocess,sys
S='/home/claude/hr-studios/lastmile-v2';D='/home/claude/offline/LastMile/presentation'
shutil.rmtree(D,ignore_errors=True); shutil.copytree(S,D,ignore=shutil.ignore_patterns('build','.git','index.orig.html'))
for f in ('JetBrainsMono-Regular.ttf','JetBrainsMono-Bold.ttf'): shutil.copy('/home/claude/exe/'+f,D+'/assets/fonts/')
for f in('door-data.js','lm-city.js'):
    p=f'{D}/assets/js/{f}'; os.path.exists(p) and os.remove(p)
F='''<style>@font-face{font-family:"Noto Sans Armenian";src:url(assets/fonts/NotoSansArmenian.ttf) format("truetype");font-weight:100 900;font-display:block}
@font-face{font-family:"JetBrains Mono";src:url(assets/fonts/JetBrainsMono-Regular.ttf) format("truetype");font-weight:300 500}
@font-face{font-family:"JetBrains Mono";src:url(assets/fonts/JetBrainsMono-Bold.ttf) format("truetype");font-weight:600 900}</style>'''
p=D+'/index.html';s=open(p).read();n=len(re.findall(r'<link[^>]*fonts\.g[^>]*>',s));s=re.sub(r'<link[^>]*fonts\.g[^>]*>\n?','',s).replace('</title>','</title>\n'+F,1);open(p,'w').write(s)
ids=set(re.findall(r'data-v(?:id(?:eo)?)?="(\d+)"',s))|set(re.findall(r'data-new="(\d+)"',s))
txt=s+' '.join(f'video-{i}.' for i in ids)+''.join(open(os.path.join(r,f),errors='ignore').read() for r,_,fs in os.walk(D) for f in fs if f.endswith(('.js','.css')) and os.path.getsize(os.path.join(r,f))<2e6)
for d in('video','poster'):
    for f in os.listdir(f'{D}/assets/{d}'):
        k=re.escape(os.path.splitext(f)[0]); 
        if d=='video' and not re.search(k+r'(?!\d)',txt): os.remove(f'{D}/assets/{d}/{f}');print('drop',f)
print('font links',n,'remote refs:',sorted(set(re.findall(r'https?://[^\s"\')<>]+',s)))[:20])
