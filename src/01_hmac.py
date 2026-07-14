import hmac
import hashlib

secret = b"minha_chave_super_secreta"

message = b"Ola Mundo"

assinatura = hmac.new(
    secret,
    message,
    hashlib.sha1
).hexdigest()

print("Mensagem :", message.decode())
print("HMAC      :", assinatura)