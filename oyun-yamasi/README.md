# Yeni eskici ve mobilyacı binaları (12.96 üzerine yama)

Bu klasördeki dosyalar 12.96 APK'sının `assets/` klasörüne konacak şekilde hazırlandı.
APK henüz yeniden imzalanmadı: güncelleme olarak kurulabilmesi için oyunun kendi
imza anahtarıyla (COPTEN) imzalanması gerekiyor.

## Neler değişti

- **Yeni binalar:** Haritadaki bütün ikinci el dükkânları yeni `Eskici90`, mobilyacı da
  yeni `Mobilya90` binasıyla değişti. Binaların içi hazır geliyor, kapıdan yürüyerek
  girilir; kapılar yaklaşınca kayarak açılır. Kasada bir kasiyer durur.
- **Kasalar:** Kasalar yana dönük, eskisinin %75'i büyüklüğünde ve üstünde lamba yok
  (yalnızca yazar kasa var).
- **İkinci el dükkânı:** Kasaya dokununca **🛒 Ürün al** ve **💵 Ürün sat** seçenekleri
  çıkıyor. "Ürün sat" eski satış/tamir ekranı. "Ürün al" ikinci el eşya listesi
  (radyo, tekli koltuk, sehpa, abajur, bitki, kitap rafı, daktilo, tüplü TV, kanepe,
  dolap, büfe, bisiklet, spor aletleri, çamaşır makinesi, buzdolabı).
- **Mobilyacı:** Kasaya dokununca alışveriş açılıyor. Modeldeki eşyalar satışa eklendi
  (oyuncak sandığı, lambader, komodin, orta sehpa, kilim, ansiklopedi, çocuk dolabı,
  ranza, yazı masası, berjer, TV ünitesi, gardırop, karyola, porselen, yemek masası,
  vitrin, konsol, bilgisayar masası).
- Yeni eşyaların her biri evde uyurken ⚡+1 verir (eski mobilyalar gibi).
- Mobilyacı ve ikinci elci haritada daha büyük arsalara alındı, binalar sığsın diye.
- Oyunun eski bir hatası düzeltildi: "Yeni Oyun"dan sonra sayfa yenilenmeden bir eşya
  satın alınca oyun hata veriyordu.

## Dosyalar

- `assets/index.html`: yamalı oyun kodu.
- `assets/models/dukkan/eskici90.json`, `mobilya90.json`: yeni binalar (glTF, gömülü).
- `araclar/yama_eskici_mobilya.py`: aynı değişiklikleri 12.96'nın `index.html`'ine
  uygulayan betik (`python3 yama_eskici_mobilya.py index.html`).
- `araclar/glb2json.py`: `.glb` modeli oyunun kullandığı `.json` biçimine çevirir.
- `araclar/kasa_yan_kucuk.py`: kasayı yana çeviren, küçülten ve lambayı kaldıran betik.

## APK'ya koymak

1. 12.96 APK'sını aç, `META-INF/` imza dosyalarını çıkar.
2. `assets/index.html` dosyasını buradakiyle değiştir, iki `.json` modeli
   `assets/models/dukkan/` içine ekle.
3. Paketle, hizala (zipalign) ve COPTEN anahtarıyla imzala (v1 + v2).
4. `surum.json`'u yeni sürüm numarası ve notlarla güncelle, APK'yı parçalara bölüp
   `apk/` klasörüne koy.
