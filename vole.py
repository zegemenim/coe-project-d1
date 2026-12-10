# vole.py
# Vole makinesi simülatörünün ana dosyası.
# Program okuma ve hata yakalama burada. Komut satırı sonraki günlerde eklenecek.

from memory import VoleBellek

HEX_HARFLERI = "0123456789abcdefABCDEF"


def hex_mi(yazi):
    # yazı boşsa veya hex olmayan harf varsa False
    if yazi == "":
        return False
    for tek_harf in yazi:
        if tek_harf not in HEX_HARFLERI:
            return False
    return True


def program_oku(dosya_yolu, hedef_bellek):
    # Program dosyasını okur. Hatalı satırların listesini döndürür.
    # Satır biçimi:  ADRES: DEGER ; aciklama
    # Hata varsa belleğe HİÇBİR ŞEY yazılmaz, program çalışmaz.
    hata_listesi = []
    yazilacaklar = []  # (adres, değer) çiftleri, hata yoksa belleğe yazılır

    # dosya açılamazsa programı çökertme, hata mesajı döndür
    try:
        dosya_nesnesi = open(dosya_yolu, "r")
        tum_satirlar = dosya_nesnesi.readlines()
        dosya_nesnesi.close()
    except OSError:
        hata_listesi.append("Dosya acilamadi: " + dosya_yolu)
        return hata_listesi
    except UnicodeDecodeError:
        hata_listesi.append("Dosya okunamadi (metin dosyasi degil): " + dosya_yolu)
        return hata_listesi

    satir_no = 0
    for ham_satir in tum_satirlar:
        satir_no = satir_no + 1
        temiz_satir = ham_satir

        # ; işaretinden sonrası açıklama, onu at
        if ";" in temiz_satir:
            noktali_yer = temiz_satir.index(";")
            temiz_satir = temiz_satir[:noktali_yer]

        temiz_satir = temiz_satir.strip()

        # boş satırı ve sadece açıklama olan satırı atla
        if temiz_satir == "":
            continue

        # iki nokta yoksa satır bozuk
        if ":" not in temiz_satir:
            hata_listesi.append("Satir " + str(satir_no) + ": iki nokta (:) eksik")
            continue

        iki_parca = temiz_satir.split(":")
        if len(iki_parca) != 2:
            hata_listesi.append("Satir " + str(satir_no) + ": birden fazla iki nokta var")
            continue

        adres_yazisi = iki_parca[0].strip()
        deger_yazisi = iki_parca[1].strip()

        # adres kontrolü
        if not hex_mi(adres_yazisi):
            hata_listesi.append("Satir " + str(satir_no) + ": adres hex degil -> " + adres_yazisi)
            continue
        adres_no = int(adres_yazisi, 16)
        if adres_no > 255:
            hata_listesi.append("Satir " + str(satir_no) + ": adres 255'ten buyuk -> " + adres_yazisi)
            continue

        # değer kontrolü
        if not hex_mi(deger_yazisi):
            hata_listesi.append("Satir " + str(satir_no) + ": deger hex degil -> " + deger_yazisi)
            continue
        if len(deger_yazisi) != 2 and len(deger_yazisi) != 4:
            hata_listesi.append("Satir " + str(satir_no) + ": deger 2 veya 4 basamak olmali -> " + deger_yazisi)
            continue

        if len(deger_yazisi) == 4:
            # 4 basamak iki hücre kaplar, ikinci hücre 255'i geçmemeli
            if adres_no + 1 > 255:
                hata_listesi.append("Satir " + str(satir_no) + ": 4 basamakli deger bellegin disina tasiyor")
                continue
            yazilacaklar.append((adres_no, int(deger_yazisi[0:2], 16)))
            yazilacaklar.append((adres_no + 1, int(deger_yazisi[2:4], 16)))
        else:
            yazilacaklar.append((adres_no, int(deger_yazisi, 16)))

    # hata varsa belleğe dokunma
    if len(hata_listesi) > 0:
        return hata_listesi

    for bir_cift in yazilacaklar:
        hedef_bellek.bellek_yaz(bir_cift[0], bir_cift[1])
    return hata_listesi


def ana_program():
    ana_bellek = VoleBellek()
    print("Vole makinesi hazir. Bellek hucre sayisi:", len(ana_bellek.hucre_listesi))


if __name__ == "__main__":
    ana_program()
