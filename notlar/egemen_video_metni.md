# Video çekim metni (Egemen)

Süre hedefi: toplam 8 dakikayı geçmesin. Terminal proje klasöründe açık olsun:
`cd coe-project-d1`. Yazı boyutunu büyüt (Cmd + birkaç kez), kayıt için Cmd+Shift+5.

---

## 1. Giriş (~30 sn)

**Söyle:** "Merhaba, ben Egemen. Grupta A rolündeyim: bellek (memory.py) ve
program yükleyici (vole.py). Ayrıca 1, 2, 3, D, E ve F komutlarını
komutlar_a.py'de ben yazdım. Bellek 256 hücre, her hücre 0-255 arası değer tutuyor.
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
Son satır kayan nokta modu, Esra'nın float8 modülünü kullanıyor: FB = işaret 1,
üs 111 (7-4=3), mantis 1011, yani -1011 bölü 2 = -5.5 çıkıyor."

```
python3 vole.py ornekler/ornek3.txt
```
**Söyle:** "İki harf yüklenip ASCII yazdırılıyor, ekranda alt alta H ve i çıkıyor. FINAL STATE'te R1=48, R2=69 görünüyor."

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
**Söyle:** "Esra'nın test çalıştırıcısı önce kayan nokta birim testlerini
('Kayan nokta birim testleri gecti'), sonra 6 testin hepsini çalıştırıp beklenen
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

Not: Dosya adları ve çıktılar 15 Aralık'ta tek tek çalıştırılıp kontrol edildi. Çekmeden önce
`git pull` yap; yeni test eklendiyse buraya ekle.

---

## Sözlü kontrol (hoca sorarsa)

**Bellek nasıl çalışıyor?**
memory.py'de VoleBellek diye bir sınıf var. İçinde 256 elemanlı bir liste var,
hepsi başta 0. bellek_oku ve bellek_yaz fonksiyonları önce adresin 0-255 arasında
olduğuna, yazarken de değerin 0-255 arasında olduğuna bakıyor, değilse hata veriyor.
Yani belleğe bir hücreye sığmayan bir sayı yazılamıyor.

**Yükleyici nasıl çalışıyor?**
vole.py'deki program_oku dosyayı satır satır okuyor. Önce `;` sonrasını atıyor,
boş satırları geçiyor. Sonra `:` ile adres ve değeri ayırıyor, ikisinin de hex
olup olmadığına bakıyor. Değer 4 basamaksa (2141 gibi) iki hücreye yazılıyor:
21 adrese, 41 bir sonraki adrese. Hatalı satır olursa satır numarasıyla listeye
ekleniyor ve okumaya devam ediyor, böylece bütün hatalar tek seferde görülüyor.

**Bir tasarım kararı:**
Hata varsa belleğe hiçbir şey yazmıyorum. Önce doğru satırları "yazilacaklar"
diye bir listede topluyorum, dosyanın sonuna kadar hata çıkmazsa belleğe
yazıyorum. Böylece yarım yüklenmiş bir program yanlışlıkla çalışmıyor.

**Git log'dan düzelttiğim bir hata (8a12360, 14 Aralık):**
Adres kısmına `0010` gibi 4 basamak yazınca int() bunu 16 yapıyordu ve hata
vermiyordu. Ama Vole'de adres 2 basamak olmalı. Adres yazısının uzunluğu 2'yi
geçerse "address out of range" hatası verecek şekilde düzelttim. Aynı commit'te
çok uzun satırların hata mesajını ilk 40 harfle kısalttım ve yanlışlıkla ikili
dosya (resim, exe) verilirse tek satırlık "not a text file" hatası verdim.

**Reşat'a yükleyiciyi anlatırsam:**
- vole.py dosyayı okuyor, her satır `ADRES: DEGER ; açıklama` biçiminde.
- `;` sonrası atılıyor, adres ve değer hex mi diye bakılıyor.
- 4 basamaklı değer iki hücreye bölünüyor (ilk iki hane adrese, son iki hane adres+1'e).
- Hata varsa "LOAD ERRORS:" altında satır numarasıyla yazıyor, program çalışmıyor.
- Hata yoksa senin cpu.calistir(bellek, baslangic_adresi, iz_modu) fonksiyonunu çağırıyor.
- --start XY verilirse PC o adresten başlıyor, verilmezse 00.

**Esra'ya F komutunu anlatırsam:**
- F R X komutu R yazmacındaki değeri ekrana yazdırıyor, X modu seçiyor.
- X=0 hex (41), X=1 ikiye tümleyen onluk (FB -> -5, 127'den büyükse 256 çıkarıyorum).
- X=2 ASCII karakter (41 -> A).
- X=3 kayan nokta: senin float8.py'deki float8_coz fonksiyonunu çağırıyorum.
- komut_f sadece yazıyı döndürüyor, ekrana basma işini cpu.py yapıyor.
