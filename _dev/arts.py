import re,html,glob,os
out=open('raw/arts.txt','w',encoding='utf-8'); imgs={}
for p in sorted(glob.glob('raw/art/*.html')):
    s=open(p,encoding='utf-8').read()
    if len(s)<2000: continue
    n=os.path.basename(p)[:-5]
    s=s.split('promotional text',1)[-1].split('Home to Miss Molly',1)[0]
    s=re.sub(r'<(script|style|svg|noscript)\b.*?</\1>',' ',s,flags=re.S)
    for u in re.findall(r'(?:src|data-src|href)="([^"]+\.(?:jpe?g|png)[^"]*)"',s,re.I):
        imgs.setdefault(u.split('?')[0],n)
    t=re.sub(r'</(p|div|li|h\d)>|<br[^>]*>','\n',s); t=html.unescape(re.sub(r'<[^>]+>',' ',t))
    t=re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',t)).strip()
    out.write(f'\n#### {n}\n{t}\n')
out.close()
open('raw/imgs.txt','w',encoding='utf-8').write('\n'.join(f'{v} {k}' for k,v in imgs.items()))
print(len(imgs))
