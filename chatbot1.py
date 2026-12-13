from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

chave_api = os.getenv("APIKEY")

client = OpenAI(
    api_key=chave_api,
    base_url="https://api.groq.com/openai/v1"
)


class Chat():
    def __init__(self):
        self.mensagem = ""
        self.resposta = ""
        self.lista_mensagens = []


    def enviar_mensagem(self, mensagem):
        self.lista_mensagens.append({"role" : "user", "content" : mensagem})

        resposta = client.chat.completions.create(
            model = "qwen/qwen3.8-27b",
            messages = self.lista_mensagens,
            max_tokens=500
        )

        texto = resposta.choices[0].message.content
        self.lista_mensagens.append({"role": "assistant", "content": texto})

        return texto

BATEPAPO = Chat()

while True:
    texto = input("\n-> ")

    resposta = BATEPAPO.enviar_mensagem(texto)

    print(resposta)