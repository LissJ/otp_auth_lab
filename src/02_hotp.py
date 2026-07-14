import hmac
import hashlib
import struct

secret = b"minha_chave_super_secreta"
counter = 1

counter_bytes = struct.pack(">Q", counter)

hmac_result = hmac.new(
    secret,
    counter_bytes,
    hashlib.sha1
).digest()

print("HMAC:", hmac_result.hex())

# -------------------------
# Dynamic Truncation
# -------------------------

offset = hmac_result[-1] & 0x0F

print("Offset:", offset)

selected = hmac_result[offset:offset + 4]

print("Bytes escolhidos:", selected.hex())