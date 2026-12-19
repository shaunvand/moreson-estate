import re,html,urllib.request,concurrent.futures as cf,os,time
def get(u):
    for i in range(2):
        try:
            return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read().decode('utf-8','replace')
        except Exception as e: err=e; time.sleep(2+i*3)
    return 'ERR %s'%err
urls=[]
for f in('sm_pages.xml','sm_art.xml','sm_col.xml'): urls+=re.findall(r'<loc>(.*?)</loc>',open('raw/'+f,encoding='utf-8').read())
def job(u):
    n=u.split('moreson.co.za/')[1].replace('/','_'); p='raw/art/'+n+'.html'
    if not os.path.exists(p) or os.path.getsize(p)<500:
        open(p,'w',encoding='utf-8').write(get(u))
    return n,os.path.getsize(p)
with cf.ThreadPoolExecutor(2) as ex: r=list(ex.map(job,urls))
print(len(r),[x for x in r if x[1]<500])
