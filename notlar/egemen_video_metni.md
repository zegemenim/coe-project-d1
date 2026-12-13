# Video çekim metni (Egemen)

Süre hedefi: toplam 8 dakikayı geçmesin. Terminal proje klasöründe açık olsun:
`cd coe-project-d1`. Yazı boyutunu büyüt (Cmd + birkaç kez), kayıt için Cmd+Shift+5.

---

## 1. Giriş (~30 sn)

**Söyle:** "Merhaba, ben Egemen. Grupta A rolündeyim: bellek (memory.py) ve
program yükleyici (vole.py). Bellek 256 hücre, her hücre 0-255 arası değer tutuyor.
Yükleyici `ADRES: DEGER ; açıklama` biçimindeki dosyayı okuyup belleğe yazıyor."

## 2. Örnek programlar (~2 dk)

```
python3 vole.py ornekler/ornek1.txt
```
**Söyle:** "R1'e 41 yükleniyor, F komutuyla üç farklı modda yazdırılıyor:
hex 41, onluk 65, ASCII A. Sonunda FINAL STATE'te yazmaçları ve değişen belleği görüyoruz."

```
python3 vole.py ornekler/ornek2.txt
```
**Söyle:** "FB değeri onlukta -5 çıkıyor, çünkü ikiye tümleyen kullanılıyor.
Son satır kayan nokta modu, Esra'nın float8 modülünü kullanıyor."

```
python3 vole.py ornekler/ornek3.txt
```
**Söyle:** "İki harf yüklenip ASCII yazdırılıyor, ekranda alt alta H ve i çıkıyor."

## 3. Kendi testlerim ve hatalı dosya (~3 dk)

```
python3 vole.py tests/test_bellek.txt --trace
```
**Söyle:** "Bu benim bellek testim. --trace ile her adımı görüyoruz.
E komutu R0'daki adrese, yani 80'e, R1'i yazıyor (dolaylı yazma).
D komutu R3'teki adresten, yani 81'den okuyor (dolaylı okuma).
Beklenen çıktıyı elle hesapladım: 7 ve 07. Simülatör de aynısını veriyor."

```
cat tests/test_bellek_expected.txt
```

```
cat tests/test_hatali.txt
python3 vole.py tests/test_hatali.txt
```
**Söyle:** "İkinci testim hocanın videosundaki 3. örnek, bozuk dosya. 4. satırda
G hex rakamı değil, 5. satırda iki nokta eksik. Yükleyici bütün hataları satır
numarasıyla LOAD ERRORS başlığı altında listeliyor, sonda kaç hata olduğunu yazıyor
ve programı hiç çalıştırmıyor. Yarım yüklenmiş program çalışmasın diye bellek boş kalıyor."

## 4. Bütün testler (~1 dk)

```
python3 tests/run_tests.py
```
**Söyle:** "Esra'nın test çalıştırıcısı 6 testin hepsini çalıştırıp beklenen
çıktıyla karşılaştırıyor. Hepsi TAMAM, toplam hata 0."

## 5. Git geçmişi (~1 dk)

```
git log --oneline --format="%h %an %ad %s" --date=short | head -20
```
**Söyle:** "Git geçmişinde üçümüzün de commit'leri görünüyor. Benim commit'lerim
bellek, yükleyici, A komutları ve testler."

## 6. Kapanış (~15 sn)

**Söyle:** "Benim bölümüm bu kadar, teşekkürler."

---

Not: Dosya adları ve çıktılar 13 Aralık'taki duruma göre. Çekmeden önce
`git pull` yap; yeni test eklendiyse buraya ekle.
