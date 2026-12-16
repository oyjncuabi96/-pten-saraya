import sys
p=sys.argv[1];t=open(p,encoding='utf-8').read()
def rep(a,b,cnt=1):
    global t
    n=t.count(a)
    assert n==cnt,(n,a[:80])
    t=t.replace(a,b)

# 1) modelleri yükle
rep("const L=new THREE.GLTFLoader(),F=['gecekondu','ev','dukkan','apartman','otel','insaat'];let n=0;F.forEach(k=>L.load('models/bina_'+k+'.json',g=>{",
    "const L=new THREE.GLTFLoader(),F=['gecekondu','ev','dukkan','apartman','otel','insaat','eskici90','mobilya90'];let n=0;F.forEach(k=>L.load(CUSTF[k]||('models/bina_'+k+'.json'),g=>{")

# 2) özel dükkân binaları (eskici ve mobilyacı) yardımcıları
CUST=r"""
/* ===== Yeni eskici (ikinci el) ve mobilyacı binaları: içi hazır, yürüyerek girilir ===== */
const CUSTF={eskici90:'models/dukkan/eskici90.json',mobilya90:'models/dukkan/mobilya90.json'};
const CUSTB={ikinci:{m:'eskici90',sx0:-5.95,sx1:5.95,zb:-9.0,zf:0,doorX:0,doorW:2.6,dz:-1.25},mobilya:{m:'mobilya90',sx0:-7.9,sx1:7.9,zb:-12.0,zf:0,doorX:0,doorW:3.5,dz:-1.68}};
const CUSTX=/^(Bina|Ic\d|Tabela|Parke|Tavan|Kasa_levhas|Gösterge|Dokuma|Sandalyeler|Halı_levhas)|_pano$/;
function custPrep(C,M0){if(C.bb)return;M0.updateMatrixWorld(true);M0.children.forEach(o=>{if(!/^Bina/.test(o.name||''))o.traverse(q=>{if(q.isMesh)q.castShadow=false})});const bb=new THREE.Box3().setFromObject(M0);C.bb=bb;C.ox=-(bb.min.x+bb.max.x)/2;C.oz=-(bb.min.z+bb.max.z)/2;C.obs=[];C.tall=[];C.cash=null;
 M0.children.forEach(o=>{const n=o.name||'',b=new THREE.Box3().setFromObject(o);if(b.isEmpty())return;
  if(/^Kasa_tezgah/.test(n))C.cash={x:(b.min.x+b.max.x)/2,z:(b.min.z+b.max.z)/2,mx:b.max.x};
  if(CUSTX.test(n)||b.min.y>.6||b.max.y-b.min.y<.12)return;if(b.max.x<C.sx0||b.min.x>C.sx1||b.max.z<C.zb||b.min.z>C.zf)return;
  C.obs.push([b.min.x+.04,b.min.z+.04,b.max.x-.04,b.max.z-.04]);if(b.max.y>2)C.tall.push([b.min.x,b.min.z,b.max.x,b.max.z])})}
function custShop(T,fw,fd){const C=CUSTB[T],M0=C&&BM.m[C.m];if(!M0)return null;custPrep(C,M0);const bb=C.bb,W=bb.max.x-bb.min.x,D=bb.max.z-bb.min.z,s=Math.min(1,fw/W,fd/D),ox=C.ox,oz=C.oz;
 const c=M0.clone(true),b=new THREE.Group();c.position.set(ox,0,oz);b.add(c);b.scale.setScalar(s);
 b.userData.zone={sx0:C.sx0+ox,sx1:C.sx1+ox,zb:C.zb+oz,zf:C.zf+oz,doorX:C.doorX+ox,doorW:C.doorW,dz:C.dz};
 b.userData.cust={T,c,obs:C.obs.map(e=>[e[0]+ox,e[1]+oz,e[2]+ox,e[3]+oz]),tall:C.tall.map(e=>[e[0]+ox,e[1]+oz,e[2]+ox,e[3]+oz]),cash:C.cash&&{x:C.cash.x+ox,z:C.cash.z+oz,mx:C.cash.mx+ox}};
 const d=[];[['Bina4',-1],['Bina8',1]].forEach(([n,sg])=>{const q=c.getObjectByName(n);if(q)d.push({g:q,x0:q.position.x,s:sg})});if(d.length)b.userData.doors=d;
 b.userData.h=bb.max.y*s;return {b,s,W:W*s,D:D*s,H:bb.max.y*s,zf:(C.zf+oz)*s,zb:(bb.min.z+oz)*s}}
// içerideki kasiyer ve ışık: bina yakına gelince bir kez eklenir
function custLive(z){const U=z.cust;if(U.lit||!U.cash)return;U.lit=1;try{const L=new THREE.PointLight(0xfff1d6,.9,16,1.6);L.position.set((z.sx0+z.sx1)/2,3.2,(z.zb+z.zf)/2);z.b.add(L)}catch(e){}}
function custStaff(z){const U=z.cust;if(U.npc||!U.cash||!(typeof KEM!=='undefined'&&KEM.ready&&KEM.skin))return;U.npc=1;try{const w=kemVariant(KVAR[(DZ.indexOf(z)*5+3)%KVAR.length],1.76),m=w.userData;if(m.a){m.a.time=kemIdleT();m.a.timeScale=0;m.mix.update(0)}w.position.set(U.cash.mx+.5,0,U.cash.z);w.rotation.y=-Math.PI/2;w.name='Kasiyer';z.b.add(w)}catch(e){console.warn('kasiyer',e)}}
"""
rep("const PETM={ready:false,m:{}};", CUST+"const PETM={ready:false,m:{}};")

# 3) mobilyacı ve ikinci elciye uygun büyüklükte arsa (ada haritası)
rep("ids.push('galeri','otel','otel','kulup','kulup','isci');ids.forEach((id,i)=>{const p=near[i];if(p){p.k='S';p.sid=id}});",
    "ids.push('galeri','otel','otel','kulup','kulup','isci');ids.forEach((id,i)=>{const p=near[i];if(p){p.k='S';p.sid=id}});\n {const Ps=pads.filter(p=>p.k==='S'&&!['berber','galeri','otel','kulup'].includes(p.sid)),fit=(p,w,d)=>Math.min(1,(p.W-1.6)/w,(p.D-1.6)/d),used=new Set();[['mobilya',22.4,19],['ikinci',16.8,14.3]].forEach(([id,w,d])=>{const m=Ps.find(p=>p.sid===id);if(!m)return;const big=Ps.filter(p=>!used.has(p)).sort((a,b)=>fit(b,w,d)-fit(a,w,d))[0];if(big&&big!==m&&fit(big,w,d)>fit(m,w,d)+.02){const t0=m.sid;m.sid=big.sid;big.sid=t0;used.add(big)}else used.add(m)})}")
# 4) yerleştirme: S arsaları ve apartman dükkânları
rep("const aptPlace=(p,fw,fd)=>{",
    "const custPlace=(p,sh,lk,fw,fd)=>{if(!CUSTB[sh.id])return false;const r=custShop(sh.id,fw,fd);if(!r)return false;const b=r.b,dx=Math.sin(p.rot),dz=Math.cos(p.rot),off=p.D/2-r.D/2-1.2,cx=p.x+dx*off,cz=p.z+dz*off;b.position.set(cx,p.y,cz);b.rotation.y=p.rot;g.add(b);\n  try{found(cx,cz,p.rot,r.W,r.D,p.y)}catch(e){}rectW(cx,cz,p.rot,r.W/2+1.5,r.D/2+1.5,i=>KILL[i]=1);rectW(cx,cz,p.rot,r.W/2+.3,r.D/2+.3,i=>{if(PG[i]<0)PG[i]=p.i});\n  const bc=(r.zf+r.zb)/2,R=rotAABB(cx+dx*bc,cz+dz*bc,r.W,r.zf-r.zb,p.rot,.97);R.h=p.y+r.H+.5;rects.push(R);const z=dzReg(b,sh.id,sh,lk);if(z)z.rect=R;\n  shops.push({x:cx+dx*(r.D/2+1.3),z:cz+dz*(r.D/2+1.3),r:3,sh,lk,bx:cx,bz:cz,br:1,g3:b,dzf:z});return true};\n const aptPlace=(p,fw,fd)=>{")
rep("lk=S.lv<sh0.lv}\n  const b=aptBuild(T,{name:nm,lk})",
    "lk=S.lv<sh0.lv}\n  if(shc&&custPlace(p,shc,lk,fw,fd))return;\n  const b=aptBuild(T,{name:nm,lk})")
rep("const lk=S.lv<sh.lv,KC=sh.id==='kulup'&&CLUBX,",
    "if(custPlace(p,sh,S.lv<sh.lv,fw,fd))return;const lk=S.lv<sh.lv,KC=sh.id==='kulup'&&CLUBX,")

# 5) yürüyerek girme bölgesi
rep("z.walk=(b.scale.x>.84)&&T!=='bos';DZ.push(z);",
    "z.walk=(b.scale.x>.84||!!b.userData.cust)&&T!=='bos';DZ.push(z);if(b.userData.cust){const U=b.userData.cust;z.cust=U;z.obs=U.obs;z.ready=true;if(U.cash)z._c0={c:{x:U.cash.x,z:U.cash.z,ry:-Math.PI/2},sx:0,sz:0};return z}")
rep("const L=DZ.filter(z=>DSH.has(z.T)).map(",
    "for(const z of DZ)if(z.cust&&Math.abs(P.x-z.cx)<40&&Math.abs(P.z-z.cz)<40){custLive(z);custStaff(z)}\n const L=DZ.filter(z=>DSH.has(z.T)&&!z.cust).map(")

# 6) kasaya dokununca (ev kontrolünden önce: evi olmayan oyuncuda da çalışsın)
rep("const hit=ray.intersectObjects(objs,true)[0];if(!hit)return;{const pl=(HD.plots||[])",
    "const hit=ray.intersectObjects(objs,true)[0];if(!hit)return;{let o=hit.object;while(o&&!objs.includes(o))o=o.parent;const x=o&&HD.shops.find(q=>q.g3===o);if(x&&x.dzf&&x.dzf.cust&&DZIN===x.dzf){let k=false;for(let q=hit.object;q&&q!==o;q=q.parent)if(/^(Kasa|Kasiyer|Gösterge)/.test(q.name||'')){k=true;break}const ik=x.sh.id==='ikinci';if(!k){toast(ik?'🧾 Ürün almak ya da satmak için kasaya dokun.':'🧾 Alışveriş için kasaya dokun.');return}if(hit.distance>11){toast('🧾 Kasaya biraz yaklaş.');return}if(!shopOpenNow(x.sh.id)){hoodOpenShop(x);return}SFX.click();say(ik?'🧾 Kasiyer: Hoş geldin! Bir şey mi alacaksın, yoksa satacak mısın?':'🧾 Kasiyer: Hoş geldiniz! Ne almak istersiniz?',false,true);openShop(x.sh.id);return}}{const pl=(HD.plots||[])")
rep("say(`${x.sh.ic} ${x.sh.n} · Hoş geldin! İşlem için görevlilerin olduğu yere dokun.`,false,true);return}",
    "say(z.cust?`${x.sh.ic} ${x.sh.n} · Hoş geldin! ${x.sh.id==='ikinci'?'Ürün almak ya da satmak':'Alışveriş'} için kasaya dokun.`:`${x.sh.ic} ${x.sh.n} · Hoş geldin! İşlem için görevlilerin olduğu yere dokun.`,false,true);return}")

# 6b) içeride kamera yüksek bölmelerin (oda duvarları, dolaplar) içine girmesin
rep("  c.dist=Math.max(1.4,Math.min(4.2,t/sc));",
    "  if(z.cust&&z.cust.tall)for(const e of z.cust.tall){let t0=0,t1=t,ok=true;for(const [o,d,a,b] of [[lx0,dlx,e[0]-m,e[2]+m],[lz0,dlz,e[1]-m,e[3]+m]]){if(Math.abs(d)<1e-6){if(o<a||o>b){ok=false;break}}else{let ta=(a-o)/d,tb=(b-o)/d;if(ta>tb){const q=ta;ta=tb;tb=q}t0=Math.max(t0,ta);t1=Math.min(t1,tb);if(t0>t1){ok=false;break}}}if(ok&&t0>0)t=Math.min(t,t0)}\n  c.dist=Math.max(1.4,Math.min(4.2,t/sc));")
# 6c) kapıdan girişte karakter vitrin eşyalarının içine düşmesin
rep("const z=x.dzf,p=new THREE.Vector3(z.doorX,0,z.zf+z.dz-1.0).applyMatrix4(z.b.matrixWorld)","const z=x.dzf,p=new THREE.Vector3(z.doorX,0,z.zf+z.dz-(z.cust?.5:1.0)).applyMatrix4(z.b.matrixWorld)")
# 7) ikinci el: Ürün al / Ürün sat
rep("function openShop(tab){","let IKM=null;\nfunction openShop(tab){IKM=null;")
rep(" if(sh.id==='ikinci'){const ids=Object.keys(S.inv).filter(id=>S.inv[id]>0&&IT[id].g==='S');",
    " if(sh.id==='ikinci'&&!IKM){h+=`<div class=\"ikm\"><button class=\"go\" data-ikm=\"al\">🛒 Ürün al<small>İkinci el eşya satın al</small></button><button class=\"go\" data-ikm=\"sat\">💵 Ürün sat<small>Çöpten bulduklarını sat ya da tamir ettir</small></button></div>`;$('spBody').innerHTML=h;return}\n if(sh.id==='ikinci')h+=`<button class=\"shback ikb\" data-ikm=\"x\">← Al / Sat</button>`;\n if(sh.id==='ikinci'&&IKM==='sat'){const ids=Object.keys(S.inv).filter(id=>S.inv[id]>0&&IT[id].g==='S');")
rep("$('spBody').onclick=e=>{const b=e.target.closest('button');if(!b||b.disabled)return;",
    "$('spBody').onclick=e=>{const b=e.target.closest('button');if(!b||b.disabled)return;\n if(b.dataset.ikm){IKM=b.dataset.ikm==='x'?null:b.dataset.ikm;SFX.click();drawShopP();return}")
rep(".shback{flex:none;min-height:38px;padding:0 10px;font-size:13px}",
    ".shback{flex:none;min-height:38px;padding:0 10px;font-size:13px}\n.ikm{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:8px 0}.ikm button{min-height:92px;font-size:19px;font-weight:800;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}.ikm small{font-size:12.5px;font-weight:600;opacity:.92}.ikb{margin:2px 0 4px}")

# 8) ürünler
rep("const furnBonus=()=>SHOPS2.find(x=>x.id==='mobilya').items.reduce((a,i)=>a+(has(i.id)?i.cf:0),0);",
    "const furnBonus=()=>SHOPS2.filter(x=>x.id==='mobilya'||x.id==='ikinci').reduce((a,s)=>a+s.items.reduce((b,i)=>b+(i.cf&&has(i.id)?i.cf:0),0),0);")
IK="""[
  {id:'e_radyo',k:'own',ic:'📻',n:'Eski Lambalı Radyo',p:1200,cf:1,lv:1,d:'İkinci el, çalışır durumda. Evde uyuyunca ⚡+1.'},
  {id:'e_tekli',k:'own',ic:'🪑',n:'Tekli Koltuk',p:1500,cf:1,lv:1,d:'İkinci el, biraz eski ama rahat. Evde uyuyunca ⚡+1.'},
  {id:'e_sehpa',k:'own',ic:'🪵',n:'Ahşap Orta Sehpa',p:800,cf:1,lv:1,d:'İkinci el. Evde uyuyunca ⚡+1.'},
  {id:'e_abajur',k:'own',ic:'💡',n:'Sehpa ve Abajur',p:900,cf:1,lv:1,d:'İkinci el. Evde uyuyunca ⚡+1.'},
  {id:'e_bitki',k:'own',ic:'🪴',n:'Salon Bitkisi',p:400,cf:1,lv:1,d:'Evine biraz yeşil. Evde uyuyunca ⚡+1.'},
  {id:'e_kitaplik',k:'own',ic:'📚',n:'Eski Kitap Rafı',p:1400,cf:1,lv:1,d:'İkinci el, kitaplarıyla birlikte. Evde uyuyunca ⚡+1.'},
  {id:'e_daktilo',k:'own',ic:'⌨',n:'Tamirli Daktilo',p:2600,cf:1,lv:2,d:'Eskici tamir etmiş, tıkır tıkır çalışıyor. Evde uyuyunca ⚡+1.'},
  {id:'e_tv',k:'own',ic:'📺',n:'Tüplü Televizyon',p:3200,cf:1,lv:2,d:'İkinci el, renkli. Evde uyuyunca ⚡+1.'},
  {id:'e_kanepe',k:'own',ic:'🛋',n:'İkinci El Kanepe',p:4500,cf:1,lv:2,d:'Kumaşı biraz solmuş ama sağlam. Evde uyuyunca ⚡+1.'},
  {id:'e_dolap',k:'own',ic:'🗄',n:'Eski Ahşap Dolap',p:2800,cf:1,lv:2,d:'İkinci el. Evde uyuyunca ⚡+1.'},
  {id:'e_bufe',k:'own',ic:'🍶',n:'Antika Büfe',p:5500,cf:1,lv:2,d:'Eskicinin en güzel parçası. Evde uyuyunca ⚡+1.'},
  {id:'e_bisiklet',k:'own',ic:'🚲',n:'Tamirli Bisiklet',p:3800,cf:1,lv:2,d:'Hafta sonu gezintisi için. Evde uyuyunca ⚡+1.'},
  {id:'e_spor',k:'own',ic:'🏋',n:'Spor Aletleri',p:2400,cf:1,lv:2,d:'İkinci el dambıl ve top. Evde uyuyunca ⚡+1.'},
  {id:'e_camasir',k:'own',ic:'🧺',n:'İkinci El Çamaşır Makinesi',p:8000,cf:1,lv:3,d:'Eski model ama yıkıyor. Evde uyuyunca ⚡+1.'},
  {id:'e_buzdolabi',k:'own',ic:'🧊',n:'İkinci El Buzdolabı',p:10000,cf:1,lv:3,d:'Eski model ama soğutuyor. Evde uyuyunca ⚡+1.'}]"""
rep("{id:'ikinci',n:'İkinci El Dükkânı',ic:'📻',lv:1,d:'Çöpten bulduğun televizyon, radyo ve antikaları burada satarsın. Olduğu gibi satabilir ya da tamir ettirip çok daha pahalıya satabilirsin. Seviye atladıkça çöpte daha çok ve daha değerli eşya çıkar.',items:[]},",
    "{id:'ikinci',n:'İkinci El Dükkânı',ic:'📻',lv:1,d:'Kasaya dokun: ikinci el eşya alabilir ya da çöpten bulduğun televizyon, radyo ve antikaları satabilirsin. Olduğu gibi satabilir ya da tamir ettirip çok daha pahalıya satabilirsin. Seviye atladıkça çöpte daha çok ve daha değerli eşya çıkar.',items:"+IK+"},")
MOB=""",
  {id:'m_oyuncak',k:'own',ic:'🧸',n:'Oyuncak Sandığı',p:1200,cf:1,lv:1,d:'Çocuk odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_lambader',k:'own',ic:'💡',n:'Lambader',p:2200,cf:1,lv:2,d:'Oturma odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_komodin',k:'own',ic:'🗄',n:'Komodin',p:2800,cf:1,lv:2,d:'Yatak odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_sehpa',k:'own',ic:'🪵',n:'Orta Sehpa',p:3200,cf:1,lv:2,d:'Oturma odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_kilim',k:'own',ic:'🟫',n:'El Dokuma Kilim',p:4500,cf:1,lv:2,d:'Halı bölümünden. Evde uyuyunca ⚡+1.'},
  {id:'m_ansiklopedi',k:'own',ic:'📚',n:'Ansiklopedi Takımı',p:3800,cf:1,lv:2,d:'Çalışma odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_cdolap',k:'own',ic:'🚪',n:'Çocuk Dolabı',p:6500,cf:1,lv:2,d:'Çocuk odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_ranza',k:'own',ic:'🛏',n:'Ranza',p:9500,cf:1,lv:3,d:'Çocuk odası için iki katlı yatak. Evde uyuyunca ⚡+1.'},
  {id:'m_yazimasa',k:'own',ic:'✍',n:'Yazı Masası ve Daktilo',p:8500,cf:1,lv:3,d:'Çalışma odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_berjer',k:'own',ic:'🪑',n:'Berjer',p:9000,cf:1,lv:3,d:'Oturma odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_tvunite',k:'own',ic:'📺',n:'TV Ünitesi',p:7500,cf:1,lv:3,d:'Oturma odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_gardirop',k:'own',ic:'🚪',n:'Gardırop',p:15000,cf:1,lv:3,d:'Yatak odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_karyola',k:'own',ic:'🛏',n:'Ahşap Karyola',p:17000,cf:1,lv:3,d:'Yatak odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_porselen',k:'own',ic:'🍽',n:'Porselen Takımı',p:5500,cf:1,lv:3,d:'Yemek odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_yemek',k:'own',ic:'🍽',n:'Yemek Masası Takımı',p:22000,cf:1,lv:4,d:'Yemek odası için masa ve sandalyeler. Evde uyuyunca ⚡+1.'},
  {id:'m_vitrin',k:'own',ic:'🪞',n:'Vitrin',p:16000,cf:1,lv:4,d:'Yemek odası için camlı dolap. Evde uyuyunca ⚡+1.'},
  {id:'m_konsol',k:'own',ic:'🪞',n:'Aynalı Konsol',p:12000,cf:1,lv:4,d:'Yemek odası için. Evde uyuyunca ⚡+1.'},
  {id:'m_pcmasa',k:'own',ic:'🖥',n:'Bilgisayar Masası',p:13000,cf:1,lv:4,d:'Çalışma odası için. Evde uyuyunca ⚡+1.'}]},"""
rep("  {id:'akilliev',k:'own',ic:'🏠',n:'Kalorifer ve Alarm Sistemi',p:800000,cf:3,lv:5,d:'Kaloriferli, alarmlı, diafonlu lüks ev. Evde uyuyunca ⚡+3.'}]},",
    "  {id:'akilliev',k:'own',ic:'🏠',n:'Kalorifer ve Alarm Sistemi',p:800000,cf:3,lv:5,d:'Kaloriferli, alarmlı, diafonlu lüks ev. Evde uyuyunca ⚡+3.'}"+MOB)
# 9) ikinci el artık yeni binanın içinde: eski ayrı iç mekâna ışınlanma yok
rep("ICSHOP[id]=id;ICKAS[id]=/^(Kasiyer|Kasa_)/;delete ICFILE[id];delete ICAUTO[id]});","ICSHOP[id]=id;ICKAS[id]=/^(Kasiyer|Kasa_)/;delete ICFILE[id];delete ICAUTO[id]});delete ICM.ikinci;")
# 10) yeni oyunda satın alınca 'own' tanımsız kalmasın
rep("NEW=()=>({money:50,econ2:1,","NEW=()=>({own:{},money:50,econ2:1,")
rep("if(b.dataset.own){const i=SHOPIT[b.dataset.own];","if(b.dataset.own){S.own=S.own||{};const i=SHOPIT[b.dataset.own];")
open(p,'w',encoding='utf-8').write(t);print('ok')
