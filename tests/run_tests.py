import os
import sys

# Ana klasordeki float8.py dosyasini ice aktar
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from float8 import FloatOverflowError, float8_coz, float8_topla


def test_cozme_ve_toplama():
    # Buradaki beklenen degerleri kendin elle hesaplayip doldurmalisin
    cases = [
        # (bayt1, bayt2, beklenen_toplam_hex, beklenen_cozulen_str)
        (0x6A, 0x28, "0x6A", "2.5"),
        (0x1F, 0x9E, "0x00", "0.0"),
        (0x58, 0x48, "0x5C", "1.5"),
   
    ]
        


    for b1, b2, exp_hex, exp_val in cases:
        try:
            top = float8_topla(b1, b2)
            top_hex = f"0x{top:02X}"
            val_str = str(float(float8_coz(top)))
        except FloatOverflowError:
            top_hex = "FLOAT OVERFLOW"
            val_str = "FLOAT OVERFLOW"

        assert top_hex == exp_hex, f"Toplam uyusmadi ({hex(b1)}, {hex(b2)}): beklenen {exp_hex}, gelen {top_hex}"
        assert val_str == exp_val, f"Deger uyusmadi ({hex(b1)}, {hex(b2)}): beklenen {exp_val}, gelen {val_str}"


if __name__ == "__main__":
    test_cozme_ve_toplama()
    print("Kayan nokta birim testleri gecti.")