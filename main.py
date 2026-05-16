import json
import time
from src.tasks import tarefas
from src.techniques import (
    zero_shot,
    few_shot,
    chain_of_thought,
    role_prompting,
)
from src.llm_client import LLMClient
from src.evaluator import medir_acuracia
from src.report import (
    gerar_tabela,
    grafico_acuracia,
    grafico_custo,
    grafico_temperatura,
    recomendar,
)

client = LLMClient()

with open("data/inputs.json", "r", encoding="utf-8") as f:
    inputs = json.load(f)

resultados = []

for tarefa in tarefas:
    nome = tarefa["nome"]

    for item in inputs[nome]:
        entrada = item["input"]
        esperado = item["esperado"]

        tecnicas = {
            "zero_shot": zero_shot(tarefa, entrada),
            "few_shot": few_shot(tarefa, entrada, tarefa["exemplos_fewshot"]),
            "chain_of_thought": chain_of_thought(
                tarefa,
                entrada,
                tarefa["passos_cot"],
            ),
            "role_prompting": role_prompting(
                tarefa,
                entrada,
                tarefa["persona"],
            ),
        }

        for tecnica, prompt in tecnicas.items():
            inicio = time.time()

            if tecnica == "role_prompting":
                system, user = prompt
                resposta = client.chat(user, system)
            else:
                resposta = client.chat(prompt)

            fim = time.time()

            acuracia = medir_acuracia(
                resposta["resposta"],
                esperado,
            )

            resultados.append(
                {
                    "tarefa": nome,
                    "tecnica": tecnica,
                    "input": entrada,
                    "esperado": esperado,
                    "resposta": resposta["resposta"],
                    "tokens_prompt": resposta["tokens_prompt"],
                    "tokens_resposta": resposta["tokens_resposta"],
                    "tempo_ms": round((fim - inicio) * 1000, 2),
                    "acuracia": acuracia,
                }
            )

print("Gerando relatórios...")

csv = gerar_tabela(resultados)

grafico_acuracia(csv)
grafico_custo(csv)
grafico_temperatura(csv)

recomendar(csv)

print("Projeto finalizado")