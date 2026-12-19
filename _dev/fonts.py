import urllib.request,re
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
css=g('https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..700&family=Hanken+Grotesk:wght@300..700&display=swap').decode()
out=''
for sub,blk in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})',css,re.S):
    if sub!='latin':continue
    fam=re.search(r"font-family: '([^']+)'",blk)[1];it='italic' in re.search(r'font-style: (\w+)',blk)[1]
    n=fam.lower().replace(' ','-')+('-i' if it else '')+'.woff2'
    d=g(re.search(r'url\((.*?)\)',blk)[1]);open('../../assets/fonts/'+n,'wb').write(d);print(n,len(d))
    out+=re.sub(r'url\(.*?\)',f'url(../fonts/{n})',blk)+'\n'
open('../../assets/css/fonts.css','w').write(out)
