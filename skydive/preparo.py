"""Lista de preparo: o que fazer antes de ligar o Skydive e ao terminar."""

ANTES = [
    ("app", "Atualize o app do ChatGPT para Mac (chatgpt.com/download). O botão do Skydive fica no canto inferior "
            "esquerdo, perto do perfil; se não aparecer, feche e abra o app (a liberação é gradual)."),
    ("permissoes", "Dê ao app as permissões que o macOS pede: controle do dispositivo e gravação de tela. "
                   "Sem elas ele não vê nem clica."),
    ("privacidade", "Feche o que é pessoal: ele vê a tela inteira. Banco, conversa privada e senha fora da vista."),
    ("velocidade", "Escolha a velocidade: a padrão rende cerca de 10 vezes mais horas que a Fastest no Pro 500 "
                   "(25 h × 2,7 h por semana)."),
    ("mouse", "Para aprender onde ele clica, deixe a velocidade do mouse do Skydive mais lenta nas configurações."),
    ("pedido", "Rode 'checar' no que vai pedir e termine os pedidos sensíveis com 'não envia' ou 'não apaga'."),
]

DURANTE = [
    "Mexer o mouse toma o controle; quando você para, ele continua.",
    "Esc duas vezes ou o botão na tela param a sessão.",
    "Na pausa de revisão (enviar mensagem, apagar de vez), leia antes de deixar seguir.",
    "Senha você digita; tela de autorização de app você lê.",
]

DEPOIS = [
    "Pare a escuta (o ícone da onda): ligado, ele continua ouvindo e gastando a franquia mesmo em silêncio.",
    "Confira o que ele fez antes de usar o resultado (cena escolhida, planilha, rascunho).",
]


def lista() -> dict:
    return {"antes": [{"id": i, "passo": p} for i, p in ANTES], "durante": DURANTE, "depois": DEPOIS}


def texto(r: dict) -> str:
    out = ["ANTES de ligar:"]
    out += [f"  [ ] {i['passo']}" for i in r["antes"]]
    out.append("DURANTE:")
    out += [f"  - {d}" for d in r["durante"]]
    out.append("AO TERMINAR:")
    out += [f"  [ ] {d}" for d in r["depois"]]
    return "\n".join(out)
