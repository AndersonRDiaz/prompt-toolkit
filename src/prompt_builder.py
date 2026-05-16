def montar_prompt(instrucao, contexto, input_dados, formato_output):
    if not instrucao or not input_dados:
        raise ValueError("Campos obrigatórios vazios")

    prompt = f"""
INSTRUÇÃO:
{instrucao}

CONTEXTO:
{contexto}

DADOS:
{input_dados}

FORMATO:
{formato_output}
"""

    return prompt


def adicionar_exemplos(prompt, exemplos):
    bloco = "\nEXEMPLOS:\n"

    for exemplo in exemplos:
        bloco += f"Input: {exemplo['input']}\n"
        bloco += f"Output: {exemplo['output']}\n\n"

    return bloco + prompt


def adicionar_cot(prompt, passos):
    bloco = "\nAnalise passo a passo:\n"

    for i, passo in enumerate(passos, start=1):
        bloco += f"{i}. {passo}\n"

    return bloco + prompt