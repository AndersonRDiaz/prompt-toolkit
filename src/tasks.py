tarefas = [
    {
        "nome": "classificacao_sentimento",
        "tipo": "classificacao",
        "instrucao": "Classifique o sentimento do cliente.",
        "formato_output": "Responda apenas POSITIVO, NEGATIVO, NEUTRO ou MISTO.",
        "exemplos_fewshot": [
            {
                "input": "Adorei o produto.",
                "output": "POSITIVO",
            },
            {
                "input": "Produto horrível.",
                "output": "NEGATIVO",
            },
        ],
        "passos_cot": [
            "Identifique elogios",
            "Identifique críticas",
            "Defina classificação final",
        ],
        "persona": "analista_cx",
    },
    {
        "nome": "extracao_dados",
        "tipo": "extracao",
        "instrucao": "Extraia produto, preço e defeito.",
        "formato_output": "Retorne em JSON.",
        "exemplos_fewshot": [
            {
                "input": "Notebook Dell R$3000 tela quebrada",
                "output": '{"produto":"Notebook Dell"}',
            }
        ],
        "passos_cot": [
            "Identifique produto",
            "Identifique preço",
            "Identifique defeito",
        ],
        "persona": "especialista_suporte",
    },
    {
        "nome": "sumarizacao_reviews",
        "tipo": "sumarizacao",
        "instrucao": "Resuma a avaliação do cliente.",
        "formato_output": "Retorne resumo em bullet points.",
        "exemplos_fewshot": [],
        "passos_cot": [
            "Leia o texto",
            "Extraia pontos principais",
            "Gere resumo curto",
        ],
        "persona": "analista_cx",
    },
]