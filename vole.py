# vole.py
# Vole makinesi simülatörünün ana dosyası.
# Program okuma burada. Komut satırı sonraki günlerde eklenecek.

from memory import VoleBellek


def program_oku(dosya_yolu, hedef_bellek):
    # Program dosyasını satır satır okuyup belleğe yazar.
    # Satır biçimi:  ADRES: DEGER ; aciklama
    dosya_nesnesi = open(dosya_yolu, "r")
    tum_satirlar = dosya_nesnesi.readlines()
    dosya_nesnesi.close()

    for ham_satir in tum_satirlar:
        temiz_satir = ham_satir

        # ; işaretinden sonrası açıklama, onu at
        if ";" in temiz_satir:
            noktali_yer = temiz_satir.index(";")
            temiz_satir = temiz_satir[:noktali_yer]

        temiz_satir = temiz_satir.strip()

        # boş satırı ve sadece açıklama olan satırı atla
        if temiz_satir == "":
            continue

        # adres ve değeri ayır
        iki_parca = temiz_satir.split(":")
        adres_yazisi = iki_parca[0].strip()
        deger_yazisi = iki_parca[1].strip()

        adres_no = int(adres_yazisi, 16)

        if len(deger_yazisi) == 4:
            # 4 basamak: iki hücreye yazılır (ilk 2 basamak, sonra son 2 basamak)
            ilk_hucre = int(deger_yazisi[0:2], 16)
            ikinci_hucre = int(deger_yazisi[2:4], 16)
            hedef_bellek.bellek_yaz(adres_no, ilk_hucre)
            hedef_bellek.bellek_yaz(adres_no + 1, ikinci_hucre)
        else:
            # 2 basamak: tek hücre
            tek_hucre = int(deger_yazisi, 16)
            hedef_bellek.bellek_yaz(adres_no, tek_hucre)


def ana_program():
    ana_bellek = VoleBellek()
    print("Vole makinesi hazir. Bellek hucre sayisi:", len(ana_bellek.hucre_listesi))


if __name__ == "__main__":
    ana_program()
