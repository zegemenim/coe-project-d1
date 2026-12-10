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

**D, E, F komutları**: Egemen yazar. Reşat'ın döngüsü çağırır. Bağlantı şekli Reşat ile konuşulacak.

**İzleme satırı**: "neyin değiştiği" bilgisinin nasıl taşınacağı Reşat ile konuşulacak.

## Program dosyası biçimi

Her satır `ADRES: DEĞER ; açıklama` şeklinde. 4 basamaklı değer iki hücreye, 2 basamaklı değer tek hücreye yazılır. Boş satırlar ve sadece açıklama olan satırlar atlanır.

## Her gün

- En az bir commit
- Katkı günlüğüne bir satır
- YZ kullanıldıysa DIR formuna not
