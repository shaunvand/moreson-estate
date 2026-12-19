import re,html,sys
s=open(sys.argv[1],encoding='utf-8').read()
m=re.search(r'<main.*?</main>',s,re.S); b=m.group(0) if m and len(sys.argv)<3 else s
b=re.sub(r'<(script|style|svg|noscript)\b.*?</\1>',' ',b,flags=re.S)
b=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>',r' [\1] ',b)
b=re.sub(r'</(p|div|li|h\d|section|tr)>|<br[^>]*>','\n',b)
b=html.unescape(re.sub(r'<[^>]+>',' ',b)); print(re.sub(r'[ \t]*\n\s*','\n',re.sub(r'[ \t]+',' ',b)))
