# Apenas gerar um código
'''import pyotp

secret = "QJ4L5W5KRT7M2ANQ6B4P4MIBVA"

totp = pyotp.TOTP(secret)

print("Código atual:", totp.now())'''

# Mostrar também o contador
'''import time
import pyotp

secret = "QJ4L5W5KRT7M2ANQ6B4P4MIBVA"

totp = pyotp.TOTP(secret)

print("Unix Time:", int(time.time()))
print("Counter:", int(time.time()) // 30)
print("Código:", totp.now())'''

# Validar um código
'''import pyotp

secret = "QJ4L5W5KRT7M2ANQ6B4P4MIBVA"

totp = pyotp.TOTP(secret)

codigo = input("Digite um código: ")

if totp.verify(codigo):
    print("Código válido.")
else:
    print("Código inválido.")'''