class FloatOverflowError(Exception):
    pass
def decodeFloat8(byte_value):
    numberr = byte_value & 0xFF
    #Burada değerin byte ını alıyoruz
    if numberr == 0:
        return{"zero": True, "sign": 0, "exp":-4, "mantiss": 0}


    sign = (numberr >> 7) & 1
    exp = (numberr >> 5) & 0b111
    mantiss = numberr & 0b1111
    exp = exp -4
    #return ediyoruz
    return {
        "zero": False,
        "sign": sign,
        "exp": exp,
        "mantiss": mantiss,
    }
    
def encodeFloat8(sign, exp, mantiss):
    #sıfır ise doğrudan sıfır döndürür
    if sign == 0 and exp == -4 and mantiss == 0:
        return 0
   
    biasedExp = exp + 4
    # ussun 3 bite (0-7) sığıp sığmadığı kontrol edilir
    if biasedExp < 0 or biasedExp > 7:
        raise  FloatOverflowError("us degeri 8-bit float sinirinin disinda")

    # mantis 4 bite (0-15) sığıp sığmadığı kontrol edilir
    if mantiss < 0 or mantiss > 15:
        raise FloatOverflowError("mantiss degeri 8-bit float sinirinin disinda")

    # isaret 0 veya 1 olmalı
    _signBit = sign & 1

    # parçaları birleştir
    result = (_signBit << 7) | (biasedExp << 5) | mantiss
    return result & 0xFF


def addFloat8(byte_e, byte_r):
    #devam edilecek
    print("2")
    pass
if __name__ == "__main__":
    de_coded = decodeFloat8(0xEE)
    print(de_coded)
    en_coded = encodeFloat8(de_coded["sign"], de_coded["exp"], de_coded["mantiss"])
    print(hex(en_coded))
