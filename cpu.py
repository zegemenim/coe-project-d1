# cpu.py
# Vole makinesinin CPU çekirdeği (B rolü).
# Yazmaçlar, PC, IR, getir-çöz-yürüt döngüsü, ters çevirici (disassembler) ve izleme (trace).
# vole.py programı belleğe yükledikten sonra calistir(bellek, baslangic_adresi, iz_modu) çağrılır.

import komutlar_a

# float8.py (Esra) henüz yoksa program çökmesin, 6 komutu gelince hata mesajı versin
try:
    import float8
except ImportError:
    float8 = None

ADIM_SINIRI = 1000


# ---------------------------------------------------------------
# Küçük yardımcılar
# ---------------------------------------------------------------

def hex1(sayi):
    # 0-15 arası sayıyı tek basamaklı hex yazar: 10 -> "A"
    return format(sayi, "X")


def hex2(sayi):
    # 0-255 arası sayıyı iki basamaklı hex yazar: 5 -> "05"
    return format(sayi, "02X")


def hex4(sayi):
    return format(sayi, "04X")


def isaretli_yap(bayt):
    # 8 bitlik sayıyı ikiye tümleyen işaretli sayıya çevirir: 0x80 -> -128
    if bayt > 127:
        return bayt - 256
    return bayt


# ---------------------------------------------------------------
# Ters çevirici (disassembler): 2 baytlık komutu okunur yazıya çevirir
# ---------------------------------------------------------------

def ters_cevir(ir):
    islem = ir >> 12
    r = "R" + hex1((ir >> 8) & 15)
    s = "R" + hex1((ir >> 4) & 15)
    t = "R" + hex1(ir & 15)
    xy = hex2(ir & 255)
    x = hex1(ir & 15)

    if islem == 1:
        return "LOAD " + r + " <- [" + xy + "]"
    if islem == 2:
        return "LOAD " + r + " <- " + xy
    if islem == 3:
        return "STORE [" + xy + "] <- " + r
    if islem == 4:
        # 4 0RS: haneler 4, 0, R, S -> üçüncü hane kaynak, dördüncü hane hedef
        return "MOVE " + t + " <- " + s
    if islem == 5:
        return "ADD " + r + " <- " + s + " + " + t
    if islem == 6:
        return "ADD(FLOAT) " + r + " <- " + s + " + " + t
    if islem == 7:
        return "OR " + r + " <- " + s + " | " + t
    if islem == 8:
        return "AND " + r + " <- " + s + " & " + t
    if islem == 9:
        return "XOR " + r + " <- " + s + " ^ " + t
    if islem == 10:
        return "ROTATE " + r + " right " + x
    if islem == 11:
        if (ir >> 8) & 15 == 0:
            return "JUMP " + xy
        return "JUMP " + xy + " if " + r + " == R0"
    if islem == 12:
        return "HALT"
    if islem == 13:
        # D R0S: haneler D, R, 0, S -> adres yazmacı dördüncü hane
        return "LOAD " + r + " <- [" + t + "]"
    if islem == 14:
        return "STORE [" + t + "] <- " + r
    if islem == 15:
        # videoda F201 için "OUT R2 as signed" yazıyor
        kipler = {0: "hex", 1: "signed", 2: "ascii", 3: "float"}
        return "OUT " + r + " as " + kipler.get(ir & 15, "mode " + x)
    return "INVALID"


# ---------------------------------------------------------------
# TRACE tablosundaki EFFECT sütunu: "R0=05" veya "[80]=0C"
# ---------------------------------------------------------------

def yazmac_etkisi(yazmac_no, yazmaclar):
    return "R" + hex1(yazmac_no) + "=" + hex2(yazmaclar[yazmac_no])


def bellek_etkisi(adres_no, deger):
    return "[" + hex2(adres_no) + "]=" + hex2(deger)


# ---------------------------------------------------------------
# Tek bir komutu çalıştırır
# ---------------------------------------------------------------

def komut_yurut(ir, komut_adresi, pc, yazmaclar, bellek, cikti_satirlari):
    # pc: (b) adımında zaten +2 yapılmış değer.
    # Döndürür: (yeni_pc, aciklama, durma_nedeni). durma_nedeni boşsa makine devam eder.
    islem = ir >> 12
    r = (ir >> 8) & 15
    s = (ir >> 4) & 15
    t = ir & 15
    xy = ir & 255
    adres_yazisi = hex2(komut_adresi)

    if islem == 0:
        return pc, "", "INVALID INSTRUCTION at PC=" + adres_yazisi

    # 1, 2, 3 işini Egemen'in fonksiyonları yapar; EFFECT yazısını burada biz üretiriz
    if islem == 1:
        komutlar_a.komut_1(yazmaclar, bellek, r, xy)
        return pc, yazmac_etkisi(r, yazmaclar), ""
    if islem == 2:
        komutlar_a.komut_2(yazmaclar, bellek, r, xy)
        return pc, yazmac_etkisi(r, yazmaclar), ""
    if islem == 3:
        komutlar_a.komut_3(yazmaclar, bellek, r, xy)
        return pc, bellek_etkisi(xy, yazmaclar[r]), ""

    if islem == 4:
        # 4 0RS: haneler 4, 0, R, S. Üçüncü hane (s) kaynak, dördüncü hane (t) hedef
        yazmaclar[t] = yazmaclar[s]
        return pc, yazmac_etkisi(t, yazmaclar), ""

    if islem == 5:
        # ikiye tümleyen toplama, sadece düşük 8 bit tutulur
        ilk = isaretli_yap(yazmaclar[s])
        ikinci = isaretli_yap(yazmaclar[t])
        gercek_toplam = ilk + ikinci
        yazmaclar[r] = (yazmaclar[s] + yazmaclar[t]) & 0xFF
        aciklama = yazmac_etkisi(r, yazmaclar)
        # sonuç -128..127 dışına çıktıysa taşma var, haber ver ama durma
        if gercek_toplam < -128 or gercek_toplam > 127:
            aciklama = aciklama + " OVERFLOW"
        return pc, aciklama, ""

    if islem == 6:
        if float8 is None:
            return pc, "", "HATA: float8.py bulunamadi (6 komutu calistirilamadi)"
        try:
            sonuc = float8.float8_topla(yazmaclar[s], yazmaclar[t])
        except Exception as hata:
            # float8.py'deki FloatOverflowError OverflowError'dan türemese de ismine bakarak yakala
            if isinstance(hata, OverflowError) or type(hata).__name__ == "FloatOverflowError":
                return pc, "", "FLOAT OVERFLOW at PC=" + adres_yazisi
            raise
        yazmaclar[r] = sonuc & 0xFF
        return pc, yazmac_etkisi(r, yazmaclar), ""

    if islem == 7:
        yazmaclar[r] = yazmaclar[s] | yazmaclar[t]
        return pc, yazmac_etkisi(r, yazmaclar), ""
    if islem == 8:
        yazmaclar[r] = yazmaclar[s] & yazmaclar[t]
        return pc, yazmac_etkisi(r, yazmaclar), ""
    if islem == 9:
        yazmaclar[r] = yazmaclar[s] ^ yazmaclar[t]
        return pc, yazmac_etkisi(r, yazmaclar), ""

    if islem == 10:
        # A R0X: R yazmacını X kez bir bit sağa döndür (taşan bit en sola gelir)
        kac_bit = t % 8
        deger = yazmaclar[r]
        yazmaclar[r] = ((deger >> kac_bit) | (deger << (8 - kac_bit))) & 0xFF
        return pc, yazmac_etkisi(r, yazmaclar), ""

    if islem == 11:
        # B RXY: R, R0'a eşitse XY adresine atla. (B0XY: R0 = R0 olduğu için hep atlar)
        if yazmaclar[r] == yazmaclar[0]:
            return xy, "PC=" + hex2(xy), ""
        return pc, "no jump", ""

    if islem == 12:
        # C herhangi bir işlenenle durur
        return pc, "", "HALT at PC=" + adres_yazisi

    # D R0S ve E R0S: haneler D/E, R, 0, S -> adres yazmacı dördüncü hane (t)
    if islem == 13:
        komutlar_a.komut_d(yazmaclar, bellek, r, t)
        return pc, yazmac_etkisi(r, yazmaclar), ""
    if islem == 14:
        komutlar_a.komut_e(yazmaclar, bellek, r, t)
        return pc, bellek_etkisi(yazmaclar[t], yazmaclar[r]), ""

    # F komutu: yazdırılacak satırı komutlar_a.komut_f(yazmaclar, R, X) üretir (Egemen)
    if not hasattr(komutlar_a, "komut_f"):
        return pc, "", "HATA: komutlar_a.komut_f bulunamadi (F komutu yok)"
    yazilacak = komutlar_a.komut_f(yazmaclar, r, t)
    cikti_satirlari.append(yazilacak)
    return pc, "output: " + yazilacak, ""


# ---------------------------------------------------------------
# Ana döngü
# ---------------------------------------------------------------

def bellek_kopyala(bellek):
    kopya = []
    for adres in range(256):
        kopya.append(bellek.bellek_oku(adres))
    return kopya


def iz_satiri_yap(adim_no, komut_adresi, ir, etki):
    # videodaki tablo: STEP (4 genişlik, sağa yaslı), PC, IR, INSTRUCTION (23 genişlik), EFFECT
    satir = "  " + str(adim_no).rjust(4) + " " + hex2(komut_adresi) + " " + hex4(ir) + "  " + ters_cevir(ir).ljust(23) + (" " if len(ters_cevir(ir)) >= 23 else "") + etki
    return satir.rstrip()


def calistir(bellek, baslangic_adresi, iz_modu):
    yazmaclar = [0] * 16
    pc = baslangic_adresi
    ilk_bellek = bellek_kopyala(bellek)  # son durumda "değişen hücreleri" bulmak için

    cikti_satirlari = []
    iz_satirlari = []
    adim_no = 0
    durma_nedeni = ""

    while durma_nedeni == "":
        if adim_no >= ADIM_SINIRI:
            durma_nedeni = "STEP LIMIT REACHED at PC=" + hex2(pc)
            break
        adim_no = adim_no + 1

        komut_adresi = pc
        try:
            # (a) PC ve PC+1 adreslerindeki 2 bayt IR'ye (komut yazmacı)
            ir = bellek.bellek_oku(pc) * 256 + bellek.bellek_oku((pc + 1) & 0xFF)
            # (b) PC'ye 2 ekle (1 baytlık olduğu için FE + 2 = 00)
            pc = (pc + 2) & 0xFF
            # (c) komutu çalıştır
            pc, aciklama, durma_nedeni = komut_yurut(ir, komut_adresi, pc, yazmaclar, bellek, cikti_satirlari)
        except Exception as hata:
            # program asla çökmemeli
            ir = 0
            aciklama = ""
            durma_nedeni = "HATA: " + str(hata) + " (PC=" + hex2(komut_adresi) + ")"

        iz_satirlari.append(iz_satiri_yap(adim_no, komut_adresi, ir, aciklama))

    # HALT ve hata durumlarında PC, durduğu komutun adresi olarak kalır (son durumda bildirilir)
    sonuc = {
        "durma_nedeni": durma_nedeni,
        "adim": adim_no,
        "yazmaclar": yazmaclar,
        "cikti": cikti_satirlari,
        "iz": iz_satirlari,
        "ilk_bellek": ilk_bellek,
    }
    sonucu_yazdir(sonuc, bellek, iz_modu)
    return sonuc


# ---------------------------------------------------------------
# Çıktı: 1) OUTPUT  2) TRACE (--trace ile)  3) FINAL STATE
# Biçim, videodaki Sample 1 ve Sample 2 ekranlarına göre.
# ---------------------------------------------------------------

def sonucu_yazdir(sonuc, bellek, iz_modu):
    print("OUTPUT:")
    for satir in sonuc["cikti"]:
        print("  " + satir)

    if iz_modu:
        print("TRACE:")
        print("  STEP PC IR    INSTRUCTION            EFFECT")
        for satir in sonuc["iz"]:
            print(satir)

    print("FINAL STATE:")
    print("  " + sonuc["durma_nedeni"] + " after " + str(sonuc["adim"]) + " steps")
    # 16 yazmaç, satır başına 8 tane
    for baslangic in (0, 8):
        parcalar = []
        for numara in range(baslangic, baslangic + 8):
            parcalar.append("R" + hex1(numara) + "=" + hex2(sonuc["yazmaclar"][numara]))
        print("  " + " ".join(parcalar))
    # değişen bellek hücreleri
    degisenler = []
    for adres in range(256):
        simdiki = bellek.bellek_oku(adres)
        if simdiki != sonuc["ilk_bellek"][adres]:
            degisenler.append(bellek_etkisi(adres, simdiki))
    if len(degisenler) == 0:
        print("  Changed memory: none")
    else:
        print("  Changed memory: " + " ".join(degisenler))
