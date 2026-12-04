import json
src=open('src.html').read()
data=json.load(open('data.json'))
land=open('node_modules/world-atlas/land-110m.json').read()
out=src.replace('__DATA__',json.dumps(data,ensure_ascii=False)).replace('__LAND__',land)
open('index.html','w').write(out)
print(len(out))
