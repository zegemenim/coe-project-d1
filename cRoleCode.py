from float8 import (
    FloatOverflowError,
    decodeFloat8,
    encodeFloat8,
    float8_coz,
    float8_topla,
)

if __name__ == "__main__":
    assert float8_coz(0x6A) == 2.5
    assert float8_coz(0x28) == 0.125
    assert float8_topla(0x6A, 0x28) == 0x6A
    assert float8_topla(0x6A, 0x6A) == 0x7A
    assert float8_topla(0x1F, 0x9E) == 0x00
    assert float8_topla(0x6A, 0xEA) == 0x00

    try:
        float8_topla(0x7F, 0x7F)
        assert False
    except FloatOverflowError:
        pass

    for x in (0x6A, 0x7F, 0x28, 0xEE):
        parca = decodeFloat8(x)
        geri = encodeFloat8(parca["sign"], parca["exp"], parca["mantiss"])
        assert geri == x

    print("Tamam, hepsi gecti.")