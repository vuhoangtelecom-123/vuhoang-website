import json,os,subprocess,time
os.makedirs('all',exist_ok=True)
from concurrent.futures import ThreadPoolExecutor as T
B='https://vuhoangtelecom.vn/wp-json/wc/store/v1/products'
def g(a):
    n,u=a
    for t in range(3):
        r=subprocess.run(['curl','-s','-m','40',u],capture_output=True)
        try:
            d=json.loads(r.stdout);json.dump(d,open(n,'w'),ensure_ascii=False);return len(d)
        except Exception:time.sleep(2)
    return -1
F='&_fields=id,name,sku,permalink,short_description,prices,images,categories,is_in_stock,is_purchasable'
J=[(f'all/c{p}.json',f'{B}/categories?per_page=100&page={p}') for p in range(1,21)]+[(f'all/p{p}.json',f'{B}?per_page=100&page={p}{F}') for p in range(1,68)]
import os
J=[j for j in J if not os.path.exists(j[0])]
with T(6) as e:R=list(e.map(g,J))
print(len(J),'bad',[j[0] for j,r in zip(J,R) if r<0],'sum',sum(r for j,r in zip(J,R) if '/p' in j[0]))
