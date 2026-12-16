import sys,json,struct,math
src,dst=sys.argv[1],sys.argv[2]
S=0.75; A=-math.pi/2  # yana çevir (ön yüz dükkânın ortasına bakar), %75 boyut
d=open(src,'rb').read()
l=struct.unpack('<I',d[12:16])[0]
j=json.loads(d[20:20+l]); rest=d[20+l:]
qr=[0,math.sin(A/2),0,math.cos(A/2)]
def qmul(a,b):
  ax,ay,az,aw=a;bx,by,bz,bw=b
  return [aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz]
N={n.get('name'):i for i,n in enumerate(j['nodes'])}
c=j['nodes'][N['Kasa tezgahı']]; cx,cy,cz=c['translation']
bottom=cy-0.51
def xf(n):
  t=n.get('translation',[0,0,0]); rx,ry,rz=t[0]-cx,t[1]-cy,t[2]-cz
  # Y etrafında A kadar döndür
  x2=rx*math.cos(A)+rz*math.sin(A); z2=-rx*math.sin(A)+rz*math.cos(A)
  n['translation']=[cx+x2*S, bottom+0.51*S+(ry)*S, cz+z2*S]
  n['rotation']=qmul(qr,n.get('rotation',[0,0,0,1]))
  n['scale']=[v*S for v in n.get('scale',[1,1,1])]
xf(j['nodes'][N['Gösterge']]); xf(c)
# tezgâhın üstündeki lambayı kaldır
sc=j['scenes'][j.get('scene',0)]; sc['nodes']=[i for i in sc['nodes'] if i!=N['Kasa lambası']]
js=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode()
js+=b' '*((4-len(js)%4)%4)
out=struct.pack('<III',0x46546C67,2,12+8+len(js)+len(rest))+struct.pack('<I',len(js))+b'JSON'+js+rest
open(dst,'wb').write(out)
print(dst,'ok')
