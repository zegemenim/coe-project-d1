# test_komutlar_a.py
# komutlar_a.py için küçük deneme. Beklenen değerler elle hesaplandı.
from memory import VoleBellek
import komutlar_a

hata_sayisi = 0


def kontrol(ad, bulunan, beklenen):
    global hata_sayisi
    if bulunan == beklenen:
        print("TAMAM", ad)
    else:
        print("HATA ", ad, "bulunan:", bulunan, "beklenen:", beklenen)
        hata_sayisi = hata_sayisi + 1


b = VoleBellek()
y = [0] * 16

# bellek[0x20] = 0x7B (123), 2. komutla sabit yükle
b.bellek_yaz(0x20, 0x7B)
komutlar_a.komut_2(y, b, 3, 0x45)
kontrol("2 sabit yukle", y[3], 0x45)

# 1: 0x20 adresindeki 0x7B, R5'e gelir
komutlar_a.komut_1(y, b, 5, 0x20)
kontrol("1 bellekten yukle", y[5], 0x7B)

# 3: R3 (0x45) -> bellek[0x30]
komutlar_a.komut_3(y, b, 3, 0x30)
kontrol("3 belleğe yaz", b.bellek_oku(0x30), 0x45)

# D: R1 = 0x20 adres tutuyor, R2 <- bellek[0x20] = 0x7B
y[1] = 0x20
komutlar_a.komut_d(y, b, 2, 1)
kontrol("D dolayli oku", y[2], 0x7B)

# E: R4 = 0x99, R1 = 0x20 -> bellek[0x20] = 0x99
y[4] = 0x99
komutlar_a.komut_e(y, b, 4, 1)
kontrol("E dolayli yaz", b.bellek_oku(0x20), 0x99)

# yazmaç numarası hatalı
try:
    komutlar_a.komut_2(y, b, 16, 1)
    kontrol("yazmac 16 hata vermeli", "hata yok", "hata var")
except ValueError:
    kontrol("yazmac 16 hata vermeli", "hata var", "hata var")

# D ile bellek dışı adres: yazmaç 300 olamaz ama 255 olabilir
y[6] = 255
b.bellek_yaz(255, 0x0A)
komutlar_a.komut_d(y, b, 7, 6)
kontrol("D son hucre", y[7], 0x0A)

# F komutu: 0x80 -> hex 80, onluk -128, 0x7F -> 127, 0x42 -> B
y[8] = 0x80
kontrol("F hex", komutlar_a.komut_f(y, 8, 0), "80")
kontrol("F onluk negatif", komutlar_a.komut_f(y, 8, 1), "-128")
y[8] = 0x7F
kontrol("F onluk pozitif", komutlar_a.komut_f(y, 8, 1), "127")
y[8] = 0x42
kontrol("F ascii", komutlar_a.komut_f(y, 8, 2), "B")

print("Toplam hata:", hata_sayisi)
