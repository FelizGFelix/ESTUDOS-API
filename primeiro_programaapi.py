import requests
from pprint import pprint
import os

def limpar():
    command = 'cls' if os.name == 'nt' else 'clear'
    os.system(command)

def retorno():
    print("-----------------------")
    input("Digite qualquer valor para voltar: ")
    limpar()

def fazer_request(url, params=None):
    resposta = requests.get(url, params=params)

    try:
        resposta.raise_for_status()

    except requests.HTTPError as e:
        print(f"erro no request: {e}")
        resultado = None

    else:
        resultado = resposta.json()

    return resultado


def pegar_id_estados():
    url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados"

    params = {
        "view" : "nivelado",
        }

    dados_estados = fazer_request(url=url, params=params)

    dict_estado = {}

    for dados in dados_estados:
        id_estado = dados["UF-id"]
        nome_estado = dados["UF-nome"]

        dict_estado[id_estado] = nome_estado  

    return dict_estado

def pegar_frequencia_nome_por_estado():
    nome = input("Digite o seu nome: ")

    url = f"https://servicodados.ibge.gov.br/api/v2/censos/nomes/{nome}"

    params = {
        "groupBy" : "UF",
        }

    dados_frequencia = fazer_request(url=url, params=params)

    dict_frequencia = {}

    for dados in dados_frequencia:
        id_estado = int(dados["localidade"])
        frequencia = dados["res"][0]["proporcao"]
        dict_frequencia[id_estado] = frequencia

    return dict_frequencia

def main():
    dict_estados = pegar_id_estados()
    dict_frequencia = pegar_frequencia_nome_por_estado()

    print("LISTA DE QUANTOS 100 MIL HABITANTES TEM ESSE NOME: ")

    for id_estado, nome_estado in dict_estados.items():
        frequencia_estado = dict_frequencia[id_estado]
        print(f"-> {nome_estado}: {frequencia_estado}")

    retorno()

if __name__ == "__main__":
    main()