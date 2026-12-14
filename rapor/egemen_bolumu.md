# Egemen'in Bölümü: Bellek ve Yükleyici (A rolü)

## Nasıl çalışıyor
- `memory.py` içindeki `VoleBellek` sınıfında 256 hücrelik bir liste var, hepsi başta 0. `bellek_oku` ve `bellek_yaz` adresin 0-255, değerin 0-255 arasında olup olmadığını kontrol ediyor, değilse hata veriyor.
- `vole.py` içindeki `program_oku` fonksiyonu dosyayı satır satır okuyor. `;` sonrası açıklama olarak atılıyor, boş satırlar atlanıyor. Her satır `ADRES: DEGER` biçiminde olmalı. Değer 2 basamaksa bir hücreye, 4 basamaksa iki hücreye (adres ve adres+1) yazılıyor.
- Hatalı satırlar "Line N: ..." biçiminde toplanıyor, en sonda `LOAD ERRORS:` başlığıyla basılıyor ve program çalıştırılmıyor.

## Bir tasarım kararı
Dosyada tek bir hatalı satır bile varsa belleğe hiçbir şey yazmıyoruz. Önce bütün satırları kontrol edip yazılacakları bir listede biriktiriyoruz, hata yoksa sonra hepsini birden belleğe yazıyoruz. Böylece yarım yüklenmiş bir programın çalışıp garip sonuç vermesi engelleniyor, kullanıcı da bütün hataları tek seferde görüyor.

## Düzeltilen gerçek hatalar
- **BOM'lu dosya:** Not Defteri ile kaydedilen dosyalarda başta görünmez BOM karakteri vardı, ilk satır "invalid hex value" hatası veriyordu. Dosyayı `utf-8-sig` ile açarak çözdük (commit f38ffa5). Aynı commit'te F komutunun ASCII çıktısı dosyaya yönlendirilince çöktüğü için stdout'u utf-8 yaptık.
- **Hata biçimi:** İlk sürümde hata mesajları bizim uydurduğumuz biçimdeydi. Hocanın videosundaki çıktıya bakıp `LOAD ERRORS:`, iki boşluk girintili `Line N: ... '<satır>'` ve sonda `N error(s) found. Program not run.` biçimine getirdik (commit 2434372).
- **Kenar durumlar (14 Aralık):** İkili bir dosya verilince ekrana çöp karakterler basılıyordu, artık tek satır "cannot read file (not a text file)" hatası veriliyor. Çok uzun satırlar hata mesajında ilk 40 harfle kısaltılıyor. `0010: ...` gibi 2 basamaktan uzun adresler artık "address out of range" sayılıyor. Olmayan dosya / klasör verilince zaten "cannot open file" veriyordu, `FF: C000` gibi son hücreden taşan değer de "value does not fit in memory" veriyor.

## Kendini değiştiren kod denemesi
Şu programı denedik (repoya koymadık):

```
00: 20C0   ; R0 = C0
02: 300A   ; [0A] = C0
04: 2105
06: 2207
08: 2301
0A: 2402   ; çalışma sırasında C002 olacak
0C: 2509   ; çalışmamalı
```

Elle beklediğimiz: STORE 0A hücresine C0 yazar, 0A'daki komut `C002` olur ve PC=0A'da HALT olur; 6 adım, R0=C0 R1=05 R2=07 R3=01, R4 ve R5 0 kalır. Simülatörün çıktısı birebir aynı çıktı (`HALT at PC=0A after 6 steps`, değişen bellek `[0A]=C0`). Yani CPU her adımda komutu bellekten yeniden okuyor, kendini değiştiren kod doğru çalışıyor.
