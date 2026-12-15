"""Placar do que o Skydive já fez nas demonstrações publicadas na semana do lançamento (dez/2026).

Não são testes nossos: são o que apareceu nas primeiras demonstrações públicas (da OpenAI e de quem já tinha
acesso). Servem para calibrar a expectativa, não como benchmark.
"""

PLACAR = [
    ("jogo", "Partida de StarCraft 2 contra o computador no nível fácil, com ordens por voz no meio",
     "funcionou", "venceu sem ninguém tocar no mouse nem no teclado; contra o fácil, não prova nível alto"),
    ("dados", "Puxar 14 dias de estatísticas de posts, exportar em CSV, ordenar e colar num documento",
     "funcionou", "rápido"),
    ("dados", "Montar planilha com os últimos 5 vídeos de um canal, com visualizações, e colorir",
     "funcionou", "conferir se são mesmo os últimos"),
    ("criativo", "Pintar a Noite Estrelada num app de desenho no navegador",
     "lento", "saiu, mas devagar e simples"),
    ("criativo", "Achar no meio de um vídeo a cena de uma pessoa no palco",
     "com ajuda", "errou a primeira; acertou depois de orientado"),
    ("aprender", "Apontar com seta a ferramenta certa no Photoshop e explicar o passo",
     "funcionou", "demonstração da OpenAI"),
    ("acessibilidade", "Editar vídeo no Premiere só com a voz (cortar, saturação, exportar)",
     "funcionou", "demonstração da OpenAI com um editor que não usa mais o teclado"),
    ("contas", "Conectar contas de redes num painel",
     "com ajuda", "parava nas telas de login e autorização: quem confirma é a pessoa"),
    ("agentes", "Escrever pedidos para outro agente (ChatGPT/Codex) e acompanhar",
     "funcionou", "ele digita no chat por você"),
    ("jogo", "Jogo de tiro e direção em 3D (Cyberpunk): achar um carro e dirigir até o destino",
     "falhou", "se perdeu no movimento 3D rápido"),
    ("voz", "Responder por voz",
     "não faz", "nas demonstrações ele responde agindo e escrevendo, não falando"),
]

ORDEM = {"funcionou": 0, "com ajuda": 1, "lento": 2, "falhou": 3, "não faz": 4}


def listar(resultado=None) -> dict:
    itens = [{"tema": t, "tarefa": a, "resultado": r, "nota": n} for t, a, r, n in PLACAR]
    if resultado:
        if resultado not in ORDEM:
            raise ValueError(f"resultado: {', '.join(ORDEM)}")
        itens = [i for i in itens if i["resultado"] == resultado]
    itens.sort(key=lambda i: ORDEM[i["resultado"]])
    contagem = {k: sum(1 for _, _, r, _ in PLACAR if r == k) for k in ORDEM}
    return {"itens": itens, "contagem": contagem,
            "licao": "Vai bem em clicar, organizar e ensinar na tela; tropeça em movimento 3D rápido; "
                     "login e autorização seguem com você."}


def texto(r: dict) -> str:
    out = [f"[{i['resultado']}] {i['tarefa']} — {i['nota']}" for i in r["itens"]]
    out.append("Placar: " + " · ".join(f"{k} {v}" for k, v in r["contagem"].items()))
    out.append(f"Lição: {r['licao']}")
    return "\n".join(out)
