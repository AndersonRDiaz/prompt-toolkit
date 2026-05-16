import tiktoken
from collections import Counter


def contar_tokens(texto):
    encoding = tiktoken.get_encoding("cl100k_base")
    return len(encoding.encode(texto))


def medir_acuracia(resposta, esperado):
    resposta = str(resposta).lower()
    esperado = str(esperado).lower()

    return int(esperado in resposta)


def medir_consistencia(respostas):
    contador = Counter(respostas)
    mais_comum = contador.most_common(1)[0][1]

    return mais_comum / len(respostas)


def testar_temperatura(client, prompt, temps):
    resultados = []

    for temp in temps:
        resposta = client.chat(prompt, temp=temp)
        resultados.append(resposta["resposta"])

    return resultados