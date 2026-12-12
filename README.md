# COE

BIL101 - Vole Makinesi Simülatörü (Python).

## Kurulum

```bash
git clone https://github.com/zegemenim/coe-project-d1.git
cd coe-project-d1
```

## Roller

| Kişi | Rol | Dosyalar |
|------|-----|----------|
| Egemen | A: bellek ve yükleyici | `memory.py`, `vole.py` |
| Reşat | B: CPU çekirdeği | `cpu.py` |
| Esra | C: kayan nokta ve test | `float8.py`, `tests/` |

## Klasör yapısı

```
memory.py    -> bellek (256 hücre)
cpu.py       -> yazmaçlar, getir-çöz-yürüt döngüsü
float8.py    -> 8 bitlik kayan nokta
vole.py      -> ana dosya, program okuma, komut satırı
tests/       -> test programları ve beklenen çıktılar
```

## Ortak arayüz (herkes buna göre yazacak)

**Bellek (`memory.py`)**

```python
from memory import VoleBellek

ana_bellek = VoleBellek()
ana_bellek.bellek_oku(adres_no)            # 0-255 arası değer döner
ana_bellek.bellek_yaz(adres_no, yeni_deger)  # adres ve değer 0-255 olmalı
```

Adres veya değer 0-255 dışındaysa `ValueError` fırlatır.

**Kayan nokta (`float8.py`)** (Esra ile kararlaştırılacak, öneri)

- `float8_coz(bayt)` -> sayı
- `float8_topla(bayt1, bayt2)` -> bayt

**1, 2, 3, D, E komutları (`komutlar_a.py`)**: Egemen yazdı. Reşat'ın döngüsü şöyle çağırır:

```python
import komutlar_a
# yazmac_listesi: 16 sayılık liste, ana_bellek: VoleBellek nesnesi
aciklama = komutlar_a.komut_1(yazmac_listesi, ana_bellek, R, XY)   # 1RXY
aciklama = komutlar_a.komut_2(yazmac_listesi, ana_bellek, R, XY)   # 2RXY
aciklama = komutlar_a.komut_3(yazmac_listesi, ana_bellek, R, XY)   # 3RXY
aciklama = komutlar_a.komut_d(yazmac_listesi, ana_bellek, R, S)    # DR0S (S 4. hane)
aciklama = komutlar_a.komut_e(yazmac_listesi, ana_bellek, R, S)    # ER0S (S 4. hane)
```

R, S, XY sayı olarak verilir (hex yazı değil). Dönen yazı --trace için kısa açıklamadır.
D R0S = R <- bellek[yazmaç[S]], E R0S = bellek[yazmaç[S]] <- R. Haneler: D, R, 0, S yani adres yazmacı S **4. hane** (3. hane 0).
A ve F komutlarında da X 4. hanedir: A R0X (R'yi X kez sağa döndür), F R0X (R'yi X moduna göre yazdır).
F komutu: `komutlar_a.komut_f(yazmac_listesi, R, X)` yazdırılacak yazıyı döndürür (X=0 hex, 1 işaretli onluk, 2 ASCII, 3 kayan nokta). X=3 için `float8.float8_coz(bayt)` gerekir; float8.py gelene kadar "henüz bağlanmadı" mesajı verir (Esra: bu adı kullanırsan otomatik bağlanır).

**Komut satırı (`vole.py`)**: `python3 vole.py program.txt [--trace] [--start XY]`.
Program okununca `cpu.py` içindeki `calistir(bellek, baslangic_adresi, iz_modu)` çağrılır (Reşat bu adı kullanabilir ya da bize söylesin). cpu.py yoksa sadece belleğe yükler.

**İzleme satırı**: "neyin değiştiği" bilgisinin nasıl taşınacağı Reşat ile konuşulacak.

## Program dosyası biçimi

Her satır `ADRES: DEĞER ; açıklama` şeklinde. 4 basamaklı değer iki hücreye, 2 basamaklı değer tek hücreye yazılır. Boş satırlar ve sadece açıklama olan satırlar atlanır.

## Her gün

- En az bir commit
- Katkı günlüğüne bir satır
- YZ kullanıldıysa DIR formuna not
