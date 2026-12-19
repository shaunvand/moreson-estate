import json,re,html,sys
d=json.load(open('products.json',encoding='utf-8'))['products']
print(len(d))
st=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
for p in d:
    v=p['variants'][0]
    print('##',p['title'],'|',p['handle'],'|',p['product_type'],'| R',v['price'],'avail',[x['available'] for x in p['variants']],'| imgs',[(i['width'],i['height'],i['src'].split('/')[-1][:60]) for i in p['images']][:4])
    print('   ',st(p['body_html'])[:700])
for f in('sm_pages.xml','sm_art.xml','sm_col.xml'):
    print(f,re.findall(r'<loc>(.*?)</loc>',open(f,encoding='utf-8').read()))
