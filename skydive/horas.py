"""Calculadora: quanto da franquia semanal o seu uso de Skydive gasta."""

from .dados import HORAS_SEMANA_PADRAO, PLANOS_COM_ACESSO, PLANOS_SEM_ACESSO


class PlanoInvalido(ValueError):
    pass


def calcular(plano: str, horas_dia: float, dias_semana: int) -> dict:
    plano = plano.strip().lower()
    if horas_dia < 0 or not 0 <= dias_semana <= 7:
        raise ValueError("horas por dia >= 0 e dias por semana entre 0 e 7")
    if plano in PLANOS_SEM_ACESSO:
        raise PlanoInvalido(f"o plano {plano} não tem Skydive no lançamento (só Pro e Business Premium)")
    if plano not in PLANOS_COM_ACESSO:
        raise PlanoInvalido(f"plano desconhecido: {plano}. Use: {', '.join(PLANOS_COM_ACESSO)}")
    uso = round(horas_dia * dias_semana, 2)
    franquia = HORAS_SEMANA_PADRAO.get(plano)
    r = {"plano": plano, "uso_horas_semana": uso, "franquia_horas_semana": franquia}
    if franquia is None:
        r["percentual"] = None
        r["aviso"] = "a OpenAI não publicou as horas deste plano; confira no aplicativo"
        return r
    pct = round(100 * uso / franquia, 1) if franquia else None
    r["percentual"] = pct
    r["sobra_horas"] = round(franquia - uso, 2)
    if pct is not None and pct >= 100:
        r["aviso"] = "estoura a franquia inteira (e ela é a mesma do ChatGPT e do Codex)"
    elif pct is not None and pct >= 50:
        r["aviso"] = "come metade ou mais da franquia que você também usa no ChatGPT e no Codex"
    else:
        r["aviso"] = "cabe, mas lembre: tempo só ouvindo também conta"
    return r


def texto(r: dict) -> str:
    linhas = [f"Plano: {r['plano']}", f"Seu uso: {r['uso_horas_semana']} h por semana"]
    if r["franquia_horas_semana"] is None:
        linhas.append("Franquia: não publicada")
    else:
        linhas.append(f"Franquia (velocidade padrão, tudo no Skydive): {r['franquia_horas_semana']} h por semana")
        linhas.append(f"Gasta: {r['percentual']}% · sobra: {r['sobra_horas']} h")
    linhas.append(f"Atenção: {r['aviso']}")
    return "\n".join(linhas)
