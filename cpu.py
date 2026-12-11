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
        return "OUTPUT " + r + " mode " + x
    return "INVALID"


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

    if islem == 1:
        return pc, komutlar_a.komut_1(yazmaclar, bellek, r, xy), ""
    if islem == 2:
        return pc, komutlar_a.komut_2(yazmaclar, bellek, r, xy), ""
    if islem == 3:
        return pc, komutlar_a.komut_3(yazmaclar, bellek, r, xy), ""

    if islem == 4:
        # 4 0RS: haneler 4, 0, R, S. Üçüncü hane (s) kaynak, dördüncü hane (t) hedef
        yazmaclar[t] = yazmaclar[s]
        return pc, "R" + hex1(t) + " <- " + hex2(yazmaclar[t]), ""

    if islem == 5:
        # ikiye tümleyen toplama, sadece düşük 8 bit tutulur
        ilk = isaretli_yap(yazmaclar[s])
        ikinci = isaretli_yap(yazmaclar[t])
        gercek_toplam = ilk + ikinci
        yazmaclar[r] = (yazmaclar[s] + yazmaclar[t]) & 0xFF
        aciklama = "R" + hex1(r) + " <- " + hex2(yazmaclar[r])
        # sonuç -128..127 dışına çıktıysa taşma var, haber ver ama durma
        if gercek_toplam < -128 or gercek_toplam > 127:
            aciklama = aciklama + " (OVERFLOW)"
        return pc, aciklama, ""

    if islem == 6:
        if float8 is None:
            return pc, "", "HATA: float8.py bulunamadi (6 komutu calistirilamadi)"
        try:
            sonuc = float8.float8_topla(yazmaclar[s], yazmaclar[t])
        except OverflowError:
            return pc, "", "FLOAT OVERFLOW at PC=" + adres_yazisi
        yazmaclar[r] = sonuc & 0xFF
        return pc, "R" + hex1(r) + " <- " + hex2(yazmaclar[r]), ""

    if islem == 7:
        yazmaclar[r] = yazmaclar[s] | yazmaclar[t]
        return pc, "R" + hex1(r) + " <- " + hex2(yazmaclar[r]), ""
    if islem == 8:
        yazmaclar[r] = yazmaclar[s] & yazmaclar[t]
        return pc, "R" + hex1(r) + " <- " + hex2(yazmaclar[r]), ""
    if islem == 9:
        yazmaclar[r] = yazmaclar[s] ^ yazmaclar[t]
        return pc, "R" + hex1(r) + " <- " + hex2(yazmaclar[r]), ""

    if islem == 10:
        # A R0X: R yazmacını X kez bir bit sağa döndür (taşan bit en sola gelir)
        kac_bit = t % 8
        deger = yazmaclar[r]
        yazmaclar[r] = ((deger >> kac_bit) | (deger << (8 - kac_bit))) & 0xFF
        return pc, "R" + hex1(r) + " <- " + hex2(yazmaclar[r]), ""

    if islem == 11:
        # B RXY: R, R0'a eşitse XY adresine atla. (B0XY: R0 = R0 olduğu için hep atlar)
        if yazmaclar[r] == yazmaclar[0]:
            return xy, "PC <- " + hex2(xy), ""
        return pc, "atlama yok", ""

    if islem == 12:
        # C herhangi bir işlenenle durur
        return pc, "", "HALT at PC=" + adres_yazisi

    # D R0S ve E R0S: haneler D/E, R, 0, S -> adres yazmacı dördüncü hane (t)
    if islem == 13:
        return pc, komutlar_a.komut_d(yazmaclar, bellek, r, t), ""
    if islem == 14:
        return pc, komutlar_a.komut_e(yazmaclar, bellek, r, t), ""

    # F komutu: yazdırılacak satırı komutlar_a.komut_f(yazmaclar, R, X) üretir (Egemen)
    if not hasattr(komutlar_a, "komut_f"):
        return pc, "", "HATA: komutlar_a.komut_f bulunamadi (F komutu yok)"
    yazilacak = komutlar_a.komut_f(yazmaclar, r, t)
    cikti_satirlari.append(yazilacak)
    return pc, "OUTPUT: " + yazilacak, ""


# ---------------------------------------------------------------
# Ana döngü
# ---------------------------------------------------------------

def bellek_kopyala(bellek):
    kopya = []
    for adres in range(256):
        kopya.append(bellek.bellek_oku(adres))
    return kopya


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

        iz_satirlari.append(
            "Adim " + str(adim_no) + " | PC=" + hex2(komut_adresi) + " | IR=" + hex4(ir)
            + " | " + ters_cevir(ir) + " | " + aciklama
        )

    # HALT ve hata durumlarında PC, durduğu komutun adresi olarak kalır (son durumda bildirilir)
    sonuc = {
        "durma_nedeni": durma_nedeni,
        "yazmaclar": yazmaclar,
        "cikti": cikti_satirlari,
        "iz": iz_satirlari,
        "ilk_bellek": ilk_bellek,
    }
    sonucu_yazdir(sonuc, bellek, iz_modu)
    return sonuc


# ---------------------------------------------------------------
# Çıktı: 1) OUTPUT  2) TRACE (--trace ile)  3) FINAL STATE
# NOT: biçim, videodaki (Vole_Expected_Output.mp4) çıktıyla karşılaştırılıp ayarlanacak.
# ---------------------------------------------------------------

def sonucu_yazdir(sonuc, bellek, iz_modu):
    print("OUTPUT:")
    for satir in sonuc["cikti"]:
        print(satir)

    if iz_modu:
        print("TRACE:")
        for satir in sonuc["iz"]:
            print(satir)

    print("FINAL STATE:")
    print(sonuc["durma_nedeni"])
    yazmac_yazisi = ""
    for numara in range(16):
        yazmac_yazisi = yazmac_yazisi + "R" + hex1(numara) + "=" + hex2(sonuc["yazmaclar"][numara]) + " "
    print(yazmac_yazisi.strip())
    print("Memory changes:")
    for adres in range(256):
        simdiki = bellek.bellek_oku(adres)
        if simdiki != sonuc["ilk_bellek"][adres]:
            print("  " + hex2(adres) + ": " + hex2(sonuc["ilk_bellek"][adres]) + " -> " + hex2(simdiki))
