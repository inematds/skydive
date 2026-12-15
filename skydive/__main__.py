"""Kit Skydive — uso: python3 -m skydive <comando>

  horas    --plano pro100 --horas-dia 1 --dias 5     quanto da franquia semanal você gasta
  decidir  [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]   Skydive ou código?
  checar   "o que você vai pedir"                     riscos do pedido antes de falar
  comandos [tema]                                     pedidos prontos em português, por tema
  fatos                                               os números oficiais do lançamento
"""

import argparse
import json
import sys

from . import checklist, comandos, dados, decidir, horas


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python3 -m skydive", description="Kit Skydive (INEMA)")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    sub = ap.add_subparsers(dest="cmd", required=True)

    h = sub.add_parser("horas")
    h.add_argument("--plano", required=True)
    h.add_argument("--horas-dia", type=float, required=True)
    h.add_argument("--dias", type=int, default=5)

    d = sub.add_parser("decidir")
    for k in ("tem-api", "repete", "sensivel", "so-tela", "aprender"):
        d.add_argument(f"--{k}", action="store_true")

    c = sub.add_parser("checar")
    c.add_argument("pedido")

    m = sub.add_parser("comandos")
    m.add_argument("tema", nargs="?")

    sub.add_parser("fatos")

    a = ap.parse_args(argv)
    try:
        if a.cmd == "horas":
            r = horas.calcular(a.plano, a.horas_dia, a.dias); t = horas.texto(r)
        elif a.cmd == "decidir":
            r = decidir.decidir(a.tem_api, a.repete, a.sensivel, a.so_tela, a.aprender); t = decidir.texto(r)
        elif a.cmd == "checar":
            r = checklist.checar(a.pedido); t = checklist.texto(r)
        elif a.cmd == "comandos":
            r = comandos.listar(a.tema); t = comandos.texto(r)
        else:
            r = {k: getattr(dados, k) for k in ("DATA_LANCAMENTO", "HORAS_SEMANA_PADRAO", "PLANOS_COM_ACESSO",
                                                 "PLANOS_SEM_ACESSO", "REGIOES_PRO_FORA", "VELOCIDADE",
                                                 "PLATAFORMA", "SEGURANCA_OFICIAL")}
            t = json.dumps(r, ensure_ascii=False, indent=2)
    except ValueError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
