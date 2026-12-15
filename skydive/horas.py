"""Calculadora: quanto da franquia semanal o seu uso de Skydive gasta."""

from .dados import HORAS_SEMANA_FASTEST, HORAS_SEMANA_PADRAO, PLANOS_COM_ACESSO, PLANOS_SEM_ACESSO

VELOCIDADES = ("padrao", "fastest")


class PlanoInvalido(ValueError):
    pass


def calcular(plano: str, horas_dia: float, dias_semana: int, velocidade: str = "padrao") -> dict:
    plano = plano.strip().lower()
    velocidade = velocidade.strip().lower()
    if velocidade not in VELOCIDADES:
        raise ValueError(f"velocidade: {', '.join(VELOCIDADES)}")
    if velocidade == "fastest" and plano in PLANOS_COM_ACESSO and plano not in HORAS_SEMANA_FASTEST:
        raise PlanoInvalido("a velocidade Fastest só existe no Pro 500")
    if horas_dia < 0 or not 0 <= dias_semana <= 7:
        raise ValueError("horas por dia >= 0 e dias por semana entre 0 e 7")
    if plano in PLANOS_SEM_ACESSO:
        raise PlanoInvalido(f"o plano {plano} não tem Skydive no lançamento (só Pro e Business Premium)")
    if plano not in PLANOS_COM_ACESSO:
        raise PlanoInvalido(f"plano desconhecido: {plano}. Use: {', '.join(PLANOS_COM_ACESSO)}")
    uso = round(horas_dia * dias_semana, 2)
    tabela = HORAS_SEMANA_FASTEST if velocidade == "fastest" else HORAS_SEMANA_PADRAO
    franquia = tabela.get(plano)
    r = {"plano": plano, "velocidade": velocidade, "uso_horas_semana": uso, "franquia_horas_semana": franquia}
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
        vel = "Fastest" if r.get("velocidade") == "fastest" else "padrão"
        linhas.append(f"Franquia (velocidade {vel}, tudo no Skydive): {r['franquia_horas_semana']} h por semana")
        s = r["sobra_horas"]
        resto = f"sobra: {s} h" if s >= 0 else f"faltam: {round(-s, 2)} h"
        linhas.append(f"Gasta: {r['percentual']}% · {resto}")
    linhas.append(f"Atenção: {r['aviso']}")
    return "\n".join(linhas)
