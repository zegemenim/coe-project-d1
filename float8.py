class FloatOverflowError(OverflowError):
    pass


def decodeFloat8(byte_value):
    b = byte_value & 0xFF
    if b == 0:
        return {"zero": True, "sign": 0, "exp": -4, "mantiss": 0}

    # bit 7: isaret, bit 6-4: us (excess-4), bit 3-0: mantis
    sign = (b >> 7) & 1
    exp = ((b >> 4) & 0b111) - 4
    mantiss = b & 0b1111

    return {"zero": False, "sign": sign, "exp": exp, "mantiss": mantiss}


def encodeFloat8(sign, exp, mantiss):
    if mantiss < 0:
        raise FloatOverflowError("mantis negatif olamaz")

    if mantiss == 0:
        return 0x00

    # gerekiyorsa normalizasyon (en soldaki bit 1 olacak sekilde sola kaydir)
    while mantiss < 8:
        mantiss <<= 1
        exp -= 1
        if exp < -4:
            return 0x00

    # 4 bitten buyukse saga kaydirarak kes (yuvarlama yok)
    while mantiss > 15:
        mantiss >>= 1
        exp += 1

    # us -4'ten kucukse alt tasma -> 0
    if exp < -4:
        return 0x00

    # us 3'ten buyukse ust tasma
    if exp > 3:
        raise FloatOverflowError("us 3'ten buyuk olamaz")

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

    # kucuk uslu olani buyuge esitle (saga kaydirinca alt bitler kesilir)
    while exp_a < exp_b:
        mant_a >>= 1
        exp_a += 1

    while exp_b < exp_a:
        mant_b >>= 1
        exp_b += 1

    exp = exp_a

    # isaretlere gore toplama veya cikarma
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

    # mantis 15'i gecerse saga kaydirip ussu artir (kesme var)
    while mant > 15:
        mant >>= 1
        exp += 1

    if exp > 3:
        raise FloatOverflowError("us 3'ten buyuk olamaz")

    # bastaki sifirlari atmak icin sola kaydirip ussu azalt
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

    # deger = (mantis / 16) * 2^exp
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