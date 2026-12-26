from openai import OpenAI
from dotenv import load_dotenv
import os
import speech_recognition as sr
import pyttsx3

r = sr.Recognizer()
text_speech = pyttsx3.init()

load_dotenv()

def limpar():
    command = 'cls' if os.name == 'nt' else 'clear'
    os.system(command)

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
    escolha = int(input("1 - FALAR POR TEXTO\n2 - FALAR POR VOZ\n-> "))

    if escolha == 1:
        limpar()
        while True:
            texto = input("\n-> ")

            resposta = BATEPAPO.enviar_mensagem(texto)
            print(resposta)

    elif escolha == 2:
        limpar()
        while True:

            with sr.Microphone() as source:
                print("Diga algo")
                audio = r.listen(source)

            try:
                texto = r.recognize_google(audio, language="pt-BR")
                print(f"Você disse: {texto}")

            except sr.UnknownValueError:
                print("Não pude te ouvir")
                continue

            except sr.RequestError as e:
                print(f"Erro ao chamar Google Speech Recognition service {e}")
                texto = input("\n-> ")

            if texto == "parar":
                break

            resposta = BATEPAPO.enviar_mensagem(texto)
            print(resposta)
            text_speech.say(resposta)
            text_speech.runAndWait()