# vole.py
# Vole makinesi simülatörünün ana dosyası.
# Program okuma, hata yakalama ve komut satırı (sys.argv) burada.

import sys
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
        # utf-8-sig: dosya BOM'lu kaydedildiyse (eski Not Defteri) baştaki BOM'u atar
        # errors="replace": bozuk karakter olursa çökmesin, satır hatalı sayılsın
        dosya_nesnesi = open(dosya_yolu, "r", encoding="utf-8-sig", errors="replace")
        tum_satirlar = dosya_nesnesi.readlines()
        dosya_nesnesi.close()
    except OSError:
        hata_listesi.append("cannot open file '" + dosya_yolu + "'")
        return hata_listesi
    except UnicodeDecodeError:
        hata_listesi.append("cannot read file (not a text file) '" + dosya_yolu + "'")
        return hata_listesi

    # ikili dosya (exe, resim vb.) verildiyse satır satır çöp basmasın
    for ham_satir in tum_satirlar:
        if "\x00" in ham_satir or "\ufffd" in ham_satir:
            hata_listesi.append("cannot read file (not a text file) '" + dosya_yolu + "'")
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

        # hata mesajı hocanın videosundaki gibi: "Line N: ... '<yorumsuz satır>'"
        satir_basi = "Line " + str(satir_no) + ": "
        # çok uzun satırı ekrana komple basma, ilk 40 harfi yeter
        if len(temiz_satir) > 40:
            tirnakli_satir = "'" + temiz_satir[:40] + "...'"
        else:
            tirnakli_satir = "'" + temiz_satir + "'"

        # iki nokta yoksa satır bozuk
        if ":" not in temiz_satir:
            hata_listesi.append(satir_basi + "missing ':' in " + tirnakli_satir)
            continue

        iki_parca = temiz_satir.split(":")
        if len(iki_parca) != 2:
            hata_listesi.append(satir_basi + "too many ':' in " + tirnakli_satir)
            continue

        adres_yazisi = iki_parca[0].strip()
        deger_yazisi = iki_parca[1].strip()

        # adres kontrolü
        if not hex_mi(adres_yazisi):
            hata_listesi.append(satir_basi + "invalid hex value " + tirnakli_satir)
            continue
        adres_no = int(adres_yazisi, 16)
        # adres en fazla 2 basamak (0010 gibi yazımlar kabul edilmez)
        if len(adres_yazisi) > 2 or adres_no > 255:
            hata_listesi.append(satir_basi + "address out of range " + tirnakli_satir)
            continue

        # değer kontrolü
        if not hex_mi(deger_yazisi):
            hata_listesi.append(satir_basi + "invalid hex value " + tirnakli_satir)
            continue
        if len(deger_yazisi) != 2 and len(deger_yazisi) != 4:
            hata_listesi.append(satir_basi + "value must be 2 or 4 hex digits " + tirnakli_satir)
            continue

        if len(deger_yazisi) == 4:
            # 4 basamak iki hücre kaplar, ikinci hücre 255'i geçmemeli
            if adres_no + 1 > 255:
                hata_listesi.append(satir_basi + "value does not fit in memory " + tirnakli_satir)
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


def kullanim_yaz():
    print("Kullanim: python3 vole.py program.txt [--trace] [--start XY]")
    print("  --trace    her adimi ekrana yazar")
    print("  --start XY baslangic adresi (2 basamakli hex, ornek: 10). Verilmezse 00")


def ana_program():
    # çıktı dosyaya yönlendirilince (> cikti.txt) F komutunun ASCII modu
    # 0x80 ve üstü değerlerde çökmesin diye çıktıyı utf-8 yapıyoruz
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

    arguman_listesi = sys.argv[1:]
    program_yolu = ""
    iz_modu = False
    baslangic_adresi = 0

    sira = 0
    while sira < len(arguman_listesi):
        bu_arguman = arguman_listesi[sira]
        if bu_arguman == "--trace":
            iz_modu = True
        elif bu_arguman == "--start":
            # sonraki argüman adres olmalı
            if sira + 1 >= len(arguman_listesi):
                print("Hata: --start den sonra bir adres (XY) yazilmali")
                kullanim_yaz()
                sys.exit(1)
            adres_yazisi = arguman_listesi[sira + 1]
            if len(adres_yazisi) != 2 or not hex_mi(adres_yazisi):
                print("Hata: --start adresi 2 basamakli hex olmali (00-FF): " + adres_yazisi)
                sys.exit(1)
            baslangic_adresi = int(adres_yazisi, 16)
            sira = sira + 1
        elif bu_arguman[0:2] == "--":
            print("Hata: bilinmeyen secenek: " + bu_arguman)
            kullanim_yaz()
            sys.exit(1)
        else:
            if program_yolu != "":
                print("Hata: birden fazla program dosyasi verildi")
                kullanim_yaz()
                sys.exit(1)
            program_yolu = bu_arguman
        sira = sira + 1

    if program_yolu == "":
        print("Hata: program dosyasi verilmedi")
        kullanim_yaz()
        sys.exit(1)

    ana_bellek = VoleBellek()
    hata_listesi = program_oku(program_yolu, ana_bellek)
    if len(hata_listesi) > 0:
        # biçim hocanın videosundaki 3. örnekle aynı
        print("LOAD ERRORS:")
        for bir_hata in hata_listesi:
            print("  " + bir_hata)
        print(str(len(hata_listesi)) + " error(s) found. Program not run.")
        sys.exit(1)

    # cpu.py'yi Reşat yazıyor, henüz yoksa program çökmesin
    try:
        import cpu
    except ImportError:
        print("Program bellege yuklendi (baslangic adresi " + hex(baslangic_adresi)[2:].upper() + ")")
        print("cpu.py bulunamadi, calistirma adimi atlandi.")
        return
    if not hasattr(cpu, "calistir"):
        print("cpu.py icinde calistir(bellek, baslangic_adresi, iz_modu) fonksiyonu yok.")
        sys.exit(1)
    cpu.calistir(ana_bellek, baslangic_adresi, iz_modu)


if __name__ == "__main__":
    ana_program()
