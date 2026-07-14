# OTP Lab - Implementação e Estudo de One-Time Passwords com Python

Laboratório prático para estudo do funcionamento de OTP (One-Time Password), com foco em HOTP (RFC 4226) e TOTP (RFC 6238).

## Objetivos

Este laboratório demonstra:

- HMAC-SHA1
- HOTP
- TOTP
- Dynamic Truncation
- Geração de códigos OTP de 6 dígitos
- Verificação de códigos
- Janela de tolerância de tempo
- Provisionamento via QR Code
- Integração com Google Authenticator

## Funcionamento do TOTP

O TOTP utiliza um segredo compartilhado entre servidor e aplicativo autenticador.

Fluxo:

SECRET
|
TIME COUNTER
|
HMAC-SHA1
|
Dynamic Truncation
|
Código OTP de 6 dígitos

O servidor e o aplicativo executam o mesmo algoritmo usando o mesmo segredo e o horário atual.

## Estrutura do projeto

otp-lab/

├── src/
│   ├── 01_hmac.py
│   ├── 02_hotp.py
│   ├── 03_totp.py
│   ├── 04_verify.py
│   ├── 05_pyotp.py
│   └── 06_terminal_auth.py
│
├── requirements.txt
├── README.md
└── .gitignore

## Instalação

Clone o projeto:

git clone https://github.com/SEU_USUARIO/otp-lab.git

Entre na pasta:

cd otp-lab

Crie o ambiente virtual:

Windows:
python -m venv venv

Linux:
python3 -m venv venv

Ative o ambiente virtual:

Windows CMD:
venv\Scripts\activate

PowerShell:
venv\Scripts\Activate.ps1

Linux:
source venv/bin/activate

Instale as dependências:

pip install -r requirements.txt

## Execução

HMAC:

python src/01_hmac.py

HOTP:

python src/02_hotp.py

TOTP:

python src/03_totp.py

Verificação:

python src/04_verify.py

PyOTP:

python src/05_pyotp.py

Google Authenticator:

python src/06_terminal_auth.py

## QR Code

O QR Code não contém o código OTP.

Ele contém uma URI no padrão:

otpauth://totp/...

Essa URI possui:

- tipo de OTP;
- nome da conta;
- segredo compartilhado;
- emissor.

Após o cadastro, o aplicativo guarda o segredo e gera códigos localmente.

## Segurança

Em ambientes reais:

- O segredo deve ser armazenado de forma segura.
- O segredo nunca deve aparecer em logs.
- O banco de dados deve proteger os segredos armazenados.
- Códigos OTP possuem validade curta e não devem ser reutilizados.

## Tecnologias

- Python
- PyOTP
- HMAC
- SHA-1
- QR Code
- Google Authenticator

## Referências

RFC 4226 - HOTP: An HMAC-Based One-Time Password Algorithm

RFC 6238 - TOTP: Time-Based One-Time Password Algorithm