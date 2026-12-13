import os
import subprocess
import sys

# Ana klasordeki float8.py ve vole.py dosyalarina erisim
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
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

        assert top_hex == exp_hex, (
            f"Toplam uyusmadi ({hex(b1)}, {hex(b2)}): beklenen {exp_hex}, gelen {top_hex}"
        )
        assert val_str == exp_val, (
            f"Deger uyusmadi ({hex(b1)}, {hex(b2)}): beklenen {exp_val}, gelen {val_str}"
        )


def _cikti_satirlarini_al(stdout_text):
    lines = stdout_text.splitlines()
    if "OUTPUT:" in lines:
        start_idx = lines.index("OUTPUT:") + 1
        end_idx = len(lines)
        for i in range(start_idx, len(lines)):
            if lines[i].strip().startswith("FINAL STATE:"):
                end_idx = i
                break
        selected = lines[start_idx:end_idx]
    else:
        selected = lines

    cleaned = [line.lstrip() for line in selected if line.strip() != ""]

    # OUTPUT bos kalmissa ama FINAL STATE / ciktida FLOAT OVERFLOW varsa ekle
    if not cleaned:
        for line in lines:
            stripped = line.lstrip()
            if "FLOAT OVERFLOW" in stripped:
                cleaned.append(stripped)
                break

    return cleaned


def _satirlar_eslesiyor_mu(actual, expected):
    if actual == expected:
        return True
    if len(actual) == len(expected):
        for a_line, e_line in zip(actual, expected):
            if a_line == e_line:
                continue
            if e_line == "FLOAT OVERFLOW" and "FLOAT OVERFLOW" in a_line:
                continue
            return False
        return True
    return False


def test_vole_programlari():
    vole_path = os.path.join(BASE_DIR, "vole.py")
    prog_files = sorted(
        fname
        for fname in os.listdir(TESTS_DIR)
        if fname.endswith(".txt") and not fname.endswith("_expected.txt")
    )

    hata_sayisi = 0

    for fname in prog_files:
        prog_path = os.path.join(TESTS_DIR, fname)
        exp_path = os.path.join(TESTS_DIR, fname[:-4] + "_expected.txt")

        if not os.path.exists(exp_path):
            print(f"HATA {fname}: beklenen dosya bulunamadi ({os.path.basename(exp_path)})")
            hata_sayisi += 1
            continue

        with open(exp_path, encoding="utf-8") as f:
            expected = [line.lstrip() for line in f.read().splitlines() if line.strip() != ""]

        proc = subprocess.run(
            [sys.executable, vole_path, prog_path],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        combined_out = proc.stdout if proc.stdout else proc.stderr
        actual = _cikti_satirlarini_al(combined_out)

        if _satirlar_eslesiyor_mu(actual, expected):
            print(f"TAMAM {fname}")
        else:
            print(f"HATA {fname}")
            print(f"  Beklenen: {expected}")
            print(f"  Gelen   : {actual}")
            hata_sayisi += 1

    print(f"Toplam hata: {hata_sayisi}")
    assert hata_sayisi == 0, f"Toplam {hata_sayisi} Vole program testinde hata var."


if __name__ == "__main__":
    test_cozme_ve_toplama()
    print("Kayan nokta birim testleri gecti.")
    test_vole_programlari()