# komutlar_a.py
# Egemen'in (A rolü) yazdığı komutlar: 1, 2, 3, D, E
# cpu.py bu fonksiyonları çağırır. yazmac_listesi 16 sayılık bir liste (0-15 numaralı yazmaçlar),
# bellek ise VoleBellek nesnesi. Her fonksiyon ne olduğunu anlatan kısa bir yazı döndürür (--trace için).


def yazmac_no_kontrol(yazmac_no):
    # yazmaç numarası 0-15 arası olmalı
    if yazmac_no < 0 or yazmac_no > 15:
        raise ValueError("Gecersiz yazmac numarasi: " + str(yazmac_no))


def komut_1(yazmac_listesi, bellek, yazmac_no, adres_no):
    # 1RXY: XY adresindeki hücreyi R yazmacına yükle
    yazmac_no_kontrol(yazmac_no)
    okunan = bellek.bellek_oku(adres_no)
    yazmac_listesi[yazmac_no] = okunan
    return "R" + hex(yazmac_no)[2:].upper() + " <- bellek[" + hex(adres_no)[2:].upper() + "] = " + hex(okunan)[2:].upper()


def komut_2(yazmac_listesi, bellek, yazmac_no, sabit_deger):
    # 2RXY: XY değerini doğrudan R yazmacına yükle (bellek kullanılmaz)
    yazmac_no_kontrol(yazmac_no)
    if sabit_deger < 0 or sabit_deger > 255:
        raise ValueError("Gecersiz sabit deger: " + str(sabit_deger))
    yazmac_listesi[yazmac_no] = sabit_deger
    return "R" + hex(yazmac_no)[2:].upper() + " <- " + hex(sabit_deger)[2:].upper()


def komut_3(yazmac_listesi, bellek, yazmac_no, adres_no):
    # 3RXY: R yazmacındaki değeri XY adresindeki hücreye yaz
    yazmac_no_kontrol(yazmac_no)
    bellek.bellek_yaz(adres_no, yazmac_listesi[yazmac_no])
    return "bellek[" + hex(adres_no)[2:].upper() + "] <- R" + hex(yazmac_no)[2:].upper() + " = " + hex(yazmac_listesi[yazmac_no])[2:].upper()


def komut_d(yazmac_listesi, bellek, yazmac_no, adres_yazmaci_no):
    # D R S: adres S yazmacından okunur. R <- bellek[yazmaç[S]]
    yazmac_no_kontrol(yazmac_no)
    yazmac_no_kontrol(adres_yazmaci_no)
    adres_no = yazmac_listesi[adres_yazmaci_no]
    okunan = bellek.bellek_oku(adres_no)
    yazmac_listesi[yazmac_no] = okunan
    return "R" + hex(yazmac_no)[2:].upper() + " <- bellek[R" + hex(adres_yazmaci_no)[2:].upper() + "=" + hex(adres_no)[2:].upper() + "] = " + hex(okunan)[2:].upper()


def komut_e(yazmac_listesi, bellek, yazmac_no, adres_yazmaci_no):
    # E R S: bellek[yazmaç[S]] <- R
    yazmac_no_kontrol(yazmac_no)
    yazmac_no_kontrol(adres_yazmaci_no)
    adres_no = yazmac_listesi[adres_yazmaci_no]
    bellek.bellek_yaz(adres_no, yazmac_listesi[yazmac_no])
    return "bellek[R" + hex(adres_yazmaci_no)[2:].upper() + "=" + hex(adres_no)[2:].upper() + "] <- R" + hex(yazmac_no)[2:].upper() + " = " + hex(yazmac_listesi[yazmac_no])[2:].upper()


def komut_f(yazmac_listesi, yazmac_no, mod_no):
    # F R X: R yazmacındaki değeri X moduna göre yazı olarak döndürür (cpu.py ekrana basar)
    # X=0 hex, X=1 işaretli onluk, X=2 ASCII, X=3 kayan nokta
    yazmac_no_kontrol(yazmac_no)
    deger = yazmac_listesi[yazmac_no]

    if mod_no == 0:
        # iki basamaklı büyük harf hex
        return format(deger, "02X")

    if mod_no == 1:
        # ikiye tümleyen: 128 ve üstü negatif olur
        if deger > 127:
            return str(deger - 256)
        return str(deger)

    if mod_no == 2:
        # ASCII karakter
        return chr(deger)

    if mod_no == 3:
        # float8.py (Esra) varsa onun çözme fonksiyonu kullanılır
        try:
            import float8
        except ImportError:
            return "Kayan nokta modu henuz baglanmadi (float8.py yok)"
        if not hasattr(float8, "float8_coz"):
            return "Kayan nokta modu henuz baglanmadi (float8_coz yok)"
        return str(float8.float8_coz(deger))

    raise ValueError("Gecersiz F modu: " + str(mod_no))
