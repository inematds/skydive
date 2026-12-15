"""Checagem do pedido antes de falar com o Skydive: acha o que é arriscado no que você vai pedir."""

import re
import unicodedata

from .dados import SEGURANCA_OFICIAL

RISCOS = [
    ("dinheiro", r"\b(pag(ar|amento|ue)|pix|transfer|boleto|compr(ar|a)|cartao|banco|fatura)\w*",
     "envolve dinheiro: confira valor e destinatário você mesmo antes de confirmar"),
    ("envio", r"\b(envi(ar|a|e)|mand(ar|a|e)|respond(er|a|e)|post(ar|e|a)|public(ar|a|e)|send)\w*",
     "manda algo para outras pessoas: leia o texto final na pausa de revisão"),
    ("apagar", r"\b(apag(ar|a|ue)|exclu(ir|a|i)|delet\w*|limp(ar|a|e)|esvazi\w*|remov\w*)",
     "apaga coisas: peça para mover para a lixeira, nunca excluir de vez"),
    ("senha", r"\b(senha|login|token|chave|credencia\w*|2fa|codigo de verificacao)",
     "mexe com senha: digite você; não deixe senha aparecer na tela"),
    ("conta", r"\b(autoriz\w*|conect(ar|a|e)\w*|integra\w*|permiss\w*|oauth|confi(o|ar) (neste|nesse) app)",
     "autoriza app ou conecta conta: leia a tela de autorização você mesmo antes de aceitar"),
    ("web", r"\b(site|link|navegador|safari|chrome|pagina|e-?mail|inbox|caixa de entrada)",
     "lê páginas ou e-mails: texto escondido pode tentar dar ordens (injeção pela tela)"),
]


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def checar(pedido: str) -> dict:
    p = _norm(pedido)
    achados = [{"risco": nome, "conselho": conselho} for nome, rx, conselho in RISCOS if re.search(rx, p)]
    nivel = "alto" if any(a["risco"] in ("dinheiro", "senha", "apagar", "conta") for a in achados) else (
        "medio" if achados else "baixo")
    return {"pedido": pedido, "nivel": nivel, "achados": achados}


def texto(r: dict) -> str:
    out = [f"Pedido: {r['pedido']}", f"Risco: {r['nivel'].upper()}"]
    for a in r["achados"]:
        out.append(f"  [{a['risco']}] {a['conselho']}")
    out.append("Sempre (regras da OpenAI):")
    out += [f"  - {s}" for s in SEGURANCA_OFICIAL]
    return "\n".join(out)
