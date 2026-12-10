# memory.py
# Vole makinesinin belleği: 256 hücre, her hücrede 0-255 arası bir sayı var.

class VoleBellek:
    def __init__(self):
        # 256 hücrenin hepsi başta 0
        self.hucre_listesi = [0] * 256

    def bellek_oku(self, adres_no):
        # adres 0-255 arasında değilse hata ver
        if adres_no < 0 or adres_no > 255:
            raise ValueError("Gecersiz bellek adresi: " + str(adres_no))
        return self.hucre_listesi[adres_no]

    def bellek_yaz(self, adres_no, yeni_deger):
        # adres kontrolü
        if adres_no < 0 or adres_no > 255:
            raise ValueError("Gecersiz bellek adresi: " + str(adres_no))
        # değer kontrolü (bir hücreye en fazla 255 sığar)
        if yeni_deger < 0 or yeni_deger > 255:
            raise ValueError("Gecersiz hucre degeri: " + str(yeni_deger))
        self.hucre_listesi[adres_no] = yeni_deger
