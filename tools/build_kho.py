# Bước 1: python3 tools/get_kho.py (tải vào thư mục all/). Bước 2: python3 tools/build_kho.py. Sau đó xóa all/.
import json,glob,re,html,os,collections as Q
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';S=''
C={c['id']:c for f in glob.glob(S+'all/c*.json') for c in json.load(open(f))}
P=[p for f in glob.glob(S+'all/p*.json') for p in json.load(open(f))]
def anc(i):
    r=set()
    while i in C:r.add(i);i=C[i]['parent']
    return r
# (danh mục, hình vẽ dự phòng, mã danh mục gốc) theo thứ tự ưu tiên
M=[('Dịch vụ trọn gói',[('Lắp đặt trọn bộ','cam',[29088])]),
('Camera, đầu ghi',[('Đầu ghi','srv',[73]),('Phụ kiện camera','cam',[81]),('Camera','cam',[62])]),
('Kiểm soát cửa',[('Máy chấm công','srv',[12279]),('Khóa cửa','srv',[338,24541,28170]),('Kiểm soát ra vào','srv',[152]),('Cổng từ an ninh','srv',[153])]),
('Chuông cửa, văn phòng',[('Chuông cửa màn hình','cam',[135,218]),('Webcam','cam',[28917]),('Màn hình tương tác','mon',[28347]),('Màn hình quảng cáo','mon',[18398])]),
('Máy tính, lưu trữ',[('Màn hình','mon',[29654]),('Bộ lưu điện','srv',[105]),('Ổ cứng, thẻ nhớ','srv',[343]),('Cáp HDMI, cáp kết nối','sw',[348,29391])]),
('Thiết bị mạng',[('Wifi và router','rou',[186,189,31873,187,188,30148]),('Switch','sw',[196,6191,31907,30544]),('USB Wifi, card mạng','rou',[197,193,192]),('Thiết bị mạng khác','rou',[101])]),
('Báo trộm, báo cháy',[('Báo cháy','srv',[124]),('Báo trộm','srv',[114,113])]),
('Tổng đài, bộ đàm, cáp',[('Bộ đàm','srv',[163]),('Tổng đài, điện thoại','srv',[156]),('Dây cáp','sw',[21331]),('Thiết bị quang','sw',[171]),('Truyền hình cáp','sw',[177])]),
('Nhà thông minh',[('Đèn năng lượng mặt trời','cam',[12300]),('Công tắc, ổ cắm','sw',[212,214]),('Cảm biến','cam',[216,217]),('Đèn thông minh','cam',[213]),('Robot, lọc không khí','srv',[23866,23872,26003,23989]),('Điều khiển thông minh','rou',[104])]),
('Hội nghị truyền hình',[('Thiết bị hội nghị','cam',[134])]),
('Âm thanh, tivi, gia dụng',[('Tivi','mon',[29675]),('Loa','srv',[18285,29826,29676,31455]),('Gia dụng','srv',[29681,29674])]),
('Y tế, sức khỏe',[('Thiết bị y tế','srv',[103])])]
subs=[(g,n,k,set(i)) for g,a in M for n,k,i in a]
other=('Thanh lý','Hàng thanh lý, khác','srv',set());subs.append(other)
MENU=[[g,[n for n,_,_ in a]] for g,a in M]
for g in MENU:
    if g[0]=='Máy tính, lưu trữ':g[1]=['Laptop','Máy bộ','Máy in']+g[1]
MENU.append(['Thanh lý',['Hàng thanh lý, khác']])
top={61:'Camera'}
cl=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))).strip()
UP='https://vuhoangtelecom.vn/wp-content/uploads/'
brands=[];rows=[];D={};cnt=Q.Counter();und=[]
for p in P:
    A=set().union(*[anc(c['id']) for c in p['categories']]) if p['categories'] else set()
    j=next((i for i,s in enumerate(subs) if s[3]&A),None)
    if j is None:
        n=p['name'].lower()
        w='Đầu ghi' if 'đầu ghi' in n else 'Camera' if 61 in A and 'camera' in n else 'Phụ kiện camera' if 61 in A else 'Máy chấm công' if 'chấm công' in n else 'Kiểm soát ra vào' if 99 in A else 'Bộ lưu điện' if 'lưu điện' in n else 'Tổng đài, điện thoại' if 100 in A else 'Thiết bị mạng khác' if 342 in A else 'Hàng thanh lý, khác'
        j=next(i for i,s in enumerate(subs) if s[1]==w);und.append((w,p['name']))
    nm=cl(p['name']);N=nm.upper()
    bs=[C[c['id']]['name'].upper() for c in p['categories'] if c['id'] in C and C[c['id']]['name'].upper()==C[c['id']]['name'] or C.get(c['id'],{}).get('name')=='PHGLock']
    b=next((x for x in bs if x in N),bs[0] if bs else '')
    if b and b not in brands:brands.append(b)
    pr=int(p['prices']['price'] or 0);rg=int(p['prices']['regular_price'] or 0)
    im='';th=0
    if p['images']:
        s=p['images'][0]['src'];assert s.startswith(UP),s
        im=s[len(UP):];a,e=im.rsplit('.',1);th=int(p['images'][0]['thumbnail']==UP+a+'-300x300.'+e)
    cnt[subs[j][1]]+=1
    rows.append((not p['is_in_stock'],pr==0,-p['id'],[p['id'],nm,p['sku'],j,pr,rg if rg>pr>0 else 0,brands.index(b) if b else -1,int(p['is_in_stock']),im,th]))
    d=p['short_description'];L=[cl(x) for x in re.split(r'</li>|<br\s*/?>|</p>|\n',d)]
    L=[re.sub(r'^[–\-•*+\s]+','',x)[:220] for x in L];L=[x for x in L if len(x)>2][:12]
    if L:D[str(p['id'])]=L
rows.sort(key=lambda r:r[:3])
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
with open(W+'kho.js','w') as f:
    f.write('// Kho hàng Vũ Hoàng, tạo tự động từ vuhoangtelecom.vn ngày 27/12/2026. Mỗi dòng: mã, tên, model, danh mục, giá (0 = liên hệ), giá niêm yết, hãng, còn hàng, ảnh, có ảnh nhỏ\n')
    f.write('window.KHO={up:'+j(UP)+',subs:'+j([[s[1],s[2]] for s in subs])+',brands:'+j(brands)+',rows:[\n'+',\n'.join(j(r[3]) for r in rows)+']};window.khoReady?.();\n')
os.makedirs(W+'mota',exist_ok=True)
for n in range(64):open(W+f'mota/{n}.json','w').write(j({k:v for k,v in D.items() if int(k)%64==n}))
print(j(MENU));print(cnt);print(len(und),und[:12],Q.Counter(u[0] for u in und));print('brands',len(brands),'nobrand',sum(r[3][6]<0 for r in rows),os.path.getsize(W+'kho.js'))
print([r[3][1] for r in rows if subs[r[3][3]][1]=='Hàng thanh lý, khác'][:20])
