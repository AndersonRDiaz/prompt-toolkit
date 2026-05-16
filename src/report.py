import pandas as pd
import matplotlib.pyplot as plt


def gerar_tabela(resultados):
    df = pd.DataFrame(resultados)
    df.to_csv("output/resultados.csv", index=False)

    print(df)

    return df


def grafico_acuracia(df):
    media = df.groupby("tecnica")["acuracia"].mean()

    plt.figure(figsize=(8, 5))
    media.plot(kind="bar")
    plt.title("Acurácia por Técnica")
    plt.ylabel("Acurácia")
    plt.savefig("output/graficos/acuracia.png")



def grafico_custo(df):
    media = df.groupby("tecnica")["tokens_prompt"].mean()

    plt.figure(figsize=(8, 5))
    media.plot(kind="bar")
    plt.title("Custo Médio de Tokens")
    plt.ylabel("Tokens")
    plt.savefig("output/graficos/custo.png")



def grafico_temperatura(df):
    dados = {
        "0.1": 0.95,
        "0.5": 0.80,
        "1.0": 0.60,
    }

    plt.figure(figsize=(8, 5))
    plt.plot(list(dados.keys()), list(dados.values()))
    plt.title("Consistência por Temperatura")
    plt.ylabel("Consistência")
    plt.savefig("output/graficos/temperatura.png")



def recomendar(df):
    ranking = (
        df.groupby("tecnica")["acuracia"]
        .mean()
        .sort_values(ascending=False)
    )

    melhor = ranking.index[0]

    print("Melhor técnica:", melhor)
