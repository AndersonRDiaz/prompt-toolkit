import json
from src.prompt_builder import (
    montar_prompt,
    adicionar_exemplos,
    adicionar_cot,
)

with open("prompts/system_prompts.json", "r", encoding="utf-8") as f:
    personas = json.load(f)


def zero_shot(tarefa, input_usuario):
    return montar_prompt(
        tarefa["instrucao"],
        "",
        input_usuario,
        tarefa["formato_output"],
    )


def few_shot(tarefa, input_usuario, exemplos):
    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        input_usuario,
        tarefa["formato_output"],
    )

    return adicionar_exemplos(prompt, exemplos)


def chain_of_thought(tarefa, input_usuario, passos):
    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        input_usuario,
        tarefa["formato_output"],
    )

    return adicionar_cot(prompt, passos)


def role_prompting(tarefa, input_usuario, persona):
    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        input_usuario,
        tarefa["formato_output"],
    )

    return personas[persona], prompt