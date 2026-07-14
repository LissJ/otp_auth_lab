import time
import hmac
import hashlib
import struct


SECRET = b"minha_chave_super_secreta"


def generate_totp(secret, counter):

    counter_bytes = struct.pack(">Q", counter)

    hmac_result = hmac.new(
        secret,
        counter_bytes,
        hashlib.sha1
    ).digest()

    offset = hmac_result[-1] & 0x0F

    selected = hmac_result[offset:offset + 4]

    binary = struct.unpack(">I", selected)[0]

    binary &= 0x7FFFFFFF

    otp = binary % 1000000

    return f"{otp:06d}"


current_counter = int(time.time()) // 30

user_code = input("Digite o codigo: ")

valid = False

for offset in [-1, 0, 1]:

    code = generate_totp(
        SECRET,
        current_counter + offset
    )

    if code == user_code:
        valid = True
        break


if valid:
    print("Codigo valido.")
else:
    print("Codigo invalido.")