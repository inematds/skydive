"""Pedidos prontos para falar ou digitar no Skydive, por tema. Curto, com o resultado esperado e o limite."""

COMANDOS = {
    "agenda": [
        "Abre a minha agenda e me diz o que tenho amanhã de manhã.",
        "Acha um horário livre de 30 minutos na quinta e cria 'revisão do projeto', sem convidar ninguém.",
    ],
    "email": [
        "Resume os e-mails não lidos de hoje em 5 linhas, do mais urgente para o menos.",
        "Abre o e-mail da Ana sobre o orçamento e escreve um rascunho de resposta. Não envia.",
    ],
    "planilha": [
        "Copia a tabela desta página para uma planilha nova, uma coluna por campo.",
        "Nesta planilha, destaca em amarelo as linhas com valor acima de mil.",
    ],
    "aprender": [
        "Estou aprendendo este programa: me mostra onde clico para exportar em PDF e circula o botão.",
        "Faz devagar: me explica cada passo antes de clicar.",
    ],
    "dev": [
        "Abre o app que está rodando em localhost:3000, faz o cadastro com dados de teste e me diz o que quebrou.",
        "No console da nuvem, acha o serviço que mais gastou este mês e me mostra o gráfico. Não muda nada.",
    ],
    "dados": [
        "Abre as estatísticas dos meus posts dos últimos 14 dias, exporta em CSV e cola no documento aberto, "
        "ordenado por impressões.",
        "Monta uma planilha com os meus últimos 5 vídeos: título, link e visualizações. Colore do mais visto ao menos.",
    ],
    "edicao-voz": [
        "No editor de vídeo, põe o cursor em 15 minutos e 50 segundos e corta ali.",
        "Sobe a saturação para 130. Não gostei, volta. Exporta com o nome 'versao-2'.",
        "Acha a cena em que a pessoa está no palco e para nela. Eu confiro antes de cortar.",
    ],
    "agentes": [
        "Abre o Codex e pede para ele rodar os testes deste projeto; me avisa quando terminar.",
        "Escreve no ChatGPT um pedido para resumir este PDF em 10 tópicos e cola a resposta na nota aberta.",
    ],
    "sistema-antigo": [
        "Neste sistema, copia os 10 primeiros pedidos da lista para a planilha aberta ao lado.",
    ],
}

REGRA = "Termine pedidos sensíveis com 'não envia' ou 'não apaga': você confirma depois, olhando."


def listar(tema=None) -> dict:
    if tema:
        if tema not in COMANDOS:
            raise ValueError(f"tema desconhecido: {tema}. Use: {', '.join(COMANDOS)}")
        return {"temas": {tema: COMANDOS[tema]}, "regra": REGRA}
    return {"temas": COMANDOS, "regra": REGRA}


def texto(r: dict) -> str:
    out = []
    for tema, itens in r["temas"].items():
        out.append(f"[{tema}]")
        out += [f"  · {i}" for i in itens]
    out.append(f"Regra: {r['regra']}")
    return "\n".join(out)
