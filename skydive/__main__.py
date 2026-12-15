"""Kit Skydive — uso: python3 -m skydive <comando>

  horas    --plano pro100 --horas-dia 1 --dias 5 [--velocidade fastest]   quanto da franquia semanal você gasta
  decidir  [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]   Skydive ou código?
  checar   "o que você vai pedir"                     riscos do pedido antes de falar
  preparo                                             o que fazer antes de ligar e ao terminar
  placar   [funcionou|"com ajuda"|lento|falhou|"não faz"]   o que já deu certo e errado nas demonstrações
  comandos [tema]                                     pedidos prontos em português, por tema
  fatos                                               os números oficiais do lançamento
"""

import argparse
import json
import sys

from . import checklist, comandos, dados, decidir, horas, placar, preparo


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python3 -m skydive", description="Kit Skydive (INEMA)")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    sub = ap.add_subparsers(dest="cmd", required=True)

    h = sub.add_parser("horas")
    h.add_argument("--plano", required=True)
    h.add_argument("--horas-dia", type=float, required=True)
    h.add_argument("--dias", type=int, default=5)
    h.add_argument("--velocidade", default="padrao", help="padrao ou fastest (só Pro 500)")

    d = sub.add_parser("decidir")
    for k in ("tem-api", "repete", "sensivel", "so-tela", "aprender"):
        d.add_argument(f"--{k}", action="store_true")

    c = sub.add_parser("checar")
    c.add_argument("pedido")

    sub.add_parser("preparo")
    pl = sub.add_parser("placar")
    pl.add_argument("resultado", nargs="?")

    m = sub.add_parser("comandos")
    m.add_argument("tema", nargs="?")

    sub.add_parser("fatos")

    a = ap.parse_args(argv)
    try:
        if a.cmd == "horas":
            r = horas.calcular(a.plano, a.horas_dia, a.dias, a.velocidade); t = horas.texto(r)
        elif a.cmd == "decidir":
            r = decidir.decidir(a.tem_api, a.repete, a.sensivel, a.so_tela, a.aprender); t = decidir.texto(r)
        elif a.cmd == "checar":
            r = checklist.checar(a.pedido); t = checklist.texto(r)
        elif a.cmd == "preparo":
            r = preparo.lista(); t = preparo.texto(r)
        elif a.cmd == "placar":
            r = placar.listar(a.resultado); t = placar.texto(r)
        elif a.cmd == "comandos":
            r = comandos.listar(a.tema); t = comandos.texto(r)
        else:
            r = {k: getattr(dados, k) for k in ("DATA_LANCAMENTO", "HORAS_SEMANA_PADRAO", "PLANOS_COM_ACESSO",
                                                 "HORAS_SEMANA_FASTEST", "PLANOS_SEM_ACESSO", "REGIOES_PRO_FORA", "VELOCIDADE",
                                                 "PLATAFORMA", "SEGURANCA_OFICIAL")}
            t = json.dumps(r, ensure_ascii=False, indent=2)
    except ValueError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
