"""Decide se uma tarefa vai para o Skydive (usar a tela) ou para código (API, CLI, MCP).

Regra: se existe caminho por código, ele é mais barato, mais rápido e deixa rastro. O Skydive brilha
onde só existe tela: sistema antigo, site sem API, tarefa de uma vez só, ensinar alguém a usar um programa.
"""

PERGUNTAS = [
    ("tem_api", "O programa ou site tem API, linha de comando (CLI) ou servidor MCP?"),
    ("repete", "Você vai repetir esta tarefa toda semana (ou mais)?"),
    ("sensivel", "A tarefa mexe com dinheiro, senha, envio para outras pessoas ou apagar dados?"),
    ("so_tela", "Só dá para fazer clicando na tela (sistema antigo, site sem exportação)?"),
    ("aprender", "Você quer aprender a usar o programa vendo alguém fazer?"),
]


def decidir(tem_api: bool, repete: bool, sensivel: bool, so_tela: bool, aprender: bool) -> dict:
    motivos = []
    if tem_api and not aprender:
        caminho = "codigo"
        motivos.append("existe API/CLI/MCP: código é mais rápido, mais barato e deixa rastro")
        if repete:
            motivos.append("tarefa que repete vira script ou agente uma vez e roda sozinha")
    elif aprender:
        caminho = "skydive"
        motivos.append("ensinar: ele circula onde clicar e você interrompe falando")
    elif so_tela:
        caminho = "skydive"
        motivos.append("só existe tela: é aqui que o computer use rápido vale a franquia")
        if repete:
            motivos.append("se repete muito, as horas somem rápido: meça com 'horas' antes")
    else:
        caminho = "voce"
        motivos.append("tarefa curta sem API: faça você mesmo ou use o Skydive se as mãos estiverem ocupadas")
    cuidados = []
    if sensivel and caminho != "codigo":
        cuidados += [
            "fique olhando a tela o tempo todo; mexer o mouse retoma o controle",
            "não deixe dado de cartão/senha visível em outra janela",
            "desconfie de texto estranho na página: pode ser injeção pela tela",
            "leia a pausa de revisão antes de qualquer envio ou exclusão",
        ]
    return {"caminho": caminho, "motivos": motivos, "cuidados": cuidados}


NOMES = {"codigo": "CÓDIGO (API, CLI ou MCP)", "skydive": "SKYDIVE (usar a tela)", "voce": "VOCÊ MESMO"}


def texto(r: dict) -> str:
    out = [f"Caminho: {NOMES[r['caminho']]}"]
    out += [f"  - {m}" for m in r["motivos"]]
    if r["cuidados"]:
        out.append("Cuidados (tarefa sensível):")
        out += [f"  - {c}" for c in r["cuidados"]]
    return "\n".join(out)
