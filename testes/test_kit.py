import io
import json
import unittest
from contextlib import redirect_stdout

from skydive import __main__ as cli
from skydive import checklist, comandos, decidir, horas


class Horas(unittest.TestCase):
    def test_pro100_uma_hora_por_dia_util_estoura(self):
        r = horas.calcular("pro100", 1, 5)
        self.assertEqual(r["uso_horas_semana"], 5)
        self.assertEqual(r["percentual"], 100.0)
        self.assertIn("estoura", r["aviso"])

    def test_pro500_cabe(self):
        r = horas.calcular("Pro500", 1, 5)
        self.assertEqual(r["percentual"], 20.0)
        self.assertEqual(r["sobra_horas"], 20.0)

    def test_business_sem_numero_publicado(self):
        r = horas.calcular("business-premium", 1, 5)
        self.assertIsNone(r["percentual"])

    def test_plus_nao_tem(self):
        with self.assertRaises(horas.PlanoInvalido):
            horas.calcular("plus", 1, 5)

    def test_valores_invalidos(self):
        with self.assertRaises(ValueError):
            horas.calcular("pro100", -1, 5)
        with self.assertRaises(ValueError):
            horas.calcular("pro100", 1, 8)


class Decidir(unittest.TestCase):
    def test_com_api_vai_para_codigo(self):
        self.assertEqual(decidir.decidir(True, True, False, False, False)["caminho"], "codigo")

    def test_so_tela_vai_para_skydive_com_cuidados(self):
        r = decidir.decidir(False, False, True, True, False)
        self.assertEqual(r["caminho"], "skydive")
        self.assertTrue(r["cuidados"])

    def test_aprender_vence_api(self):
        self.assertEqual(decidir.decidir(True, False, False, False, True)["caminho"], "skydive")

    def test_sem_nada_e_voce(self):
        self.assertEqual(decidir.decidir(False, False, False, False, False)["caminho"], "voce")


class Checar(unittest.TestCase):
    def test_pagamento_e_alto(self):
        r = checklist.checar("Paga o boleto da luz no site do banco")
        self.assertEqual(r["nivel"], "alto")
        riscos = {a["risco"] for a in r["achados"]}
        self.assertIn("dinheiro", riscos)
        self.assertIn("web", riscos)

    def test_envio_e_medio(self):
        self.assertEqual(checklist.checar("Responde o e-mail da Ana")["nivel"], "medio")

    def test_acento_nao_atrapalha(self):
        self.assertEqual(checklist.checar("Exclui a pasta de fotos")["nivel"], "alto")

    def test_tarefa_simples_e_baixo(self):
        self.assertEqual(checklist.checar("Abre a agenda de amanhã")["nivel"], "baixo")


class Comandos(unittest.TestCase):
    def test_tema(self):
        self.assertIn("dev", comandos.listar("dev")["temas"])
        with self.assertRaises(ValueError):
            comandos.listar("xyz")


class Cli(unittest.TestCase):
    def rodar(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli.main(list(args))
        return code, buf.getvalue()

    def test_horas_json(self):
        code, out = self.rodar("--json", "horas", "--plano", "pro200", "--horas-dia", "2", "--dias", "5")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["percentual"], 100.0)

    def test_erro_volta_2(self):
        code, _ = self.rodar("horas", "--plano", "plus", "--horas-dia", "1")
        self.assertEqual(code, 2)

    def test_fatos(self):
        code, out = self.rodar("fatos")
        self.assertEqual(code, 0)
        self.assertIn("pro500", out)


if __name__ == "__main__":
    unittest.main()
