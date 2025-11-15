from twilio.rest import Client
from dotenv import load_dotenv
import os
import random

# Carrega variáveis do arquivo .env
load_dotenv()

# Variáveis de ambiente
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_number = os.getenv("TWILIO_PHONE_NUMBER")

# Cria cliente Twilio
cliente = Client(account_sid, auth_token)

# Gera código aleatório de 6 dígitos
codigo = str(random.randint(100000, 999999))

# Envia SMS
mensagem = cliente.messages.create(
    body=f"Seu código de verificação é: {codigo}. Válido por 5 minutos.",
    from_=twilio_number,
    to="+5511999999999"
)

print(f"Código enviado: {codigo}")
print(f"SID da mensagem: {mensagem.sid}")
