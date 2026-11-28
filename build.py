import json,os,sys
ORDER=[('creatine',1),('protein',2),('fiber',3),('fat',4),('carbohydrates',5),('caffeine',6),('vitamin-d',7),('vitamin-a',8),('vitamin-c',9),('vitamin-e',10),('vitamin-k',11),('vitamin-b12',12),('folate',13),('b-complex',14),('omega-3',15),('magnesium',16),('iron',17),('electrolytes',18),('ashwagandha',19)]
cats=[]
for cid,shape in ORDER:
    p=f'enrich/{cid}.json'
    if not os.path.exists(p): print('missing',cid); continue
    d=json.load(open(p)); d['id']=cid; d['shape']=shape
    cats.append(d)
t=open('template.html').read()
js=json.dumps(cats,ensure_ascii=False).replace('</','<\\/')
body=open('assets/body-points.json').read().strip()
open('index.html','w').write(t.replace('/*DATA*/[]',js).replace('/*BODY*/[]',body))
print('built',len(cats),'categories')
