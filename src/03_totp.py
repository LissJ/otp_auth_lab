import time
import hmac
import hashlib
import struct

secret = b"minha_chave_super_secreta"

# -------------------------
# Contador baseado no tempo
# -------------------------

counter = int(time.time()) // 30

print("Unix Time :", int(time.time()))
print("Counter   :", counter)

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

print("TOTP:", f"{otp:06d}")