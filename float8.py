class FloatOverflowError(OverflowError):
    pass


def decodeFloat8(byte_value):
    b = byte_value & 0xFF
    if b == 0:
        return {"zero": True, "sign": 0, "exp": -4, "mantiss": 0}

    # bit 7: işaret, bit 6-4: üs (excess-4), bit 3-0: mantis
    sign = (b >> 7) & 1
    exp = ((b >> 4) & 0b111) - 4
    mantiss = b & 0b1111

    return {"zero": False, "sign": sign, "exp": exp, "mantiss": mantiss}


def encodeFloat8(sign, exp, mantiss):
    # üs -4'ten küçükse alt taşma olur, hata yok -> 0 döner
    if exp < -4:
        return 0x00

    # üs 3'ten büyükse üst taşma hatası
    if exp > 3:
        raise FloatOverflowError("us 3'ten buyuk olamaz")

    if mantiss < 0 or mantiss > 15:
        raise FloatOverflowError("mantis 0-15 arasinda olmali")

    if sign == 0 and exp == -4 and mantiss == 0:
        return 0x00

    biased_exp = exp + 4
    sonuc = ((sign & 1) << 7) | (biased_exp << 4) | (mantiss & 0b1111)
    return sonuc & 0xFF


def addFloat8(byte_e, byte_r):
    a = decodeFloat8(byte_e)
    b = decodeFloat8(byte_r)

    if a["zero"]:
        return byte_r & 0xFF
    if b["zero"]:
        return byte_e & 0xFF

    exp_a = a["exp"]
    exp_b = b["exp"]
    mant_a = a["mantiss"]
    mant_b = b["mantiss"]

    # küçük üslü olanı büyüğe eşitle (sağa kaydırınca alt bitler kesilir)
    while exp_a < exp_b:
        mant_a >>= 1
        exp_a += 1

    while exp_b < exp_a:
        mant_b >>= 1
        exp_b += 1

    exp = exp_a

    # işaretlere göre toplama veya çıkarma
    if a["sign"] == b["sign"]:
        sign = a["sign"]
        mant = mant_a + mant_b
    else:
        if mant_a >= mant_b:
            sign = a["sign"]
            mant = mant_a - mant_b
        else:
            sign = b["sign"]
            mant = mant_b - mant_a

    if mant == 0:
        return 0x00

    # mantis 15'i geçerse sağa kaydırıp üssü artır (kesme var)
    while mant > 15:
        mant >>= 1
        exp += 1

    if exp > 3:
        raise FloatOverflowError("us 3'ten buyuk olamaz")

    # baştaki sıfırları atmak için sola kaydırıp üssü azalt
    while 0 < mant < 8:
        mant <<= 1
        exp -= 1
        if exp < -4:
            return 0x00

    return encodeFloat8(sign, exp, mant)


def float8_coz(bayt):
    d = decodeFloat8(bayt)
    if d["zero"] or d["mantiss"] == 0:
        return 0

    mant = d["mantiss"]
    exp = d["exp"]

    # değer = (mantis / 16) * 2^exp
    if exp >= 0:
        deger = (mant << exp) / 16
    else:
        deger = mant / (16 << (-exp))

    if d["sign"] == 1:
        return -deger
    return deger


def float8_topla(bayt1, bayt2):
    return addFloat8(bayt1, bayt2) & 0xFF
if __name__ == "__main__":
    ornek = 0xEA
    cozulen = float8_coz(ornek)
    print("Cozulen deger:", cozulen)

    if cozulen > 0:
        print("Sayi pozitif")
    elif cozulen < 0:
        print("Sayi negatif")
    else:
        print("Sayi sifir")