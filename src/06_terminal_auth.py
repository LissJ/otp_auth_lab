import pyotp
import qrcode

# Simula o cadastro de um usuário
secret = pyotp.random_base32()

print("=" * 50)
print("CADASTRO")
print("=" * 50)

print("\nSegredo Base32:")
print(secret)

# Cria o objeto TOTP
totp = pyotp.TOTP(secret)

# Gera a URI usada pelos aplicativos autenticadores
uri = totp.provisioning_uri(
    name="usuario@laboratorio.com",
    issuer_name="OTP Lab"
)

# Gera o QR Code
img = qrcode.make(uri)
img.save("otp_qrcode.png")

print("\nQR Code salvo como:")
print("otp_qrcode.png")

print("\nEscaneie o QR Code com o Google Authenticator")
print("Depois volte para este terminal.")

input("\nPressione ENTER quando terminar...")

print("\nLOGIN")

codigo = input("Digite o código do aplicativo: ")

if totp.verify(codigo):
    print("\nLogin realizado com sucesso.")
else:
    print("\nCódigo inválido.")