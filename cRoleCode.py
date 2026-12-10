class FloatOverflowError(Exception):
    pass
def decode_float8(byte_value):
    number = byte_value & 0xFF

    if number == 0:
        return{"zero": True, "sign": 0, "exp":-4, "mantis": 0}


    sign = (number >> 7) & 1
    exp = (number >> 5) & 0b111
    mantis = number & 0b1111
    exp = exp -4

    return {
        "zero": False,
        "sign": sign,
        "exp": exp,
        "mantis": mantis,
    }
    
def encode_float8(sign, exp, mantis):
    pass
def add_float8(byte_e, byte_r):
    pass
if __name__ == "__main__":
    print(decode_float8(0xEE))