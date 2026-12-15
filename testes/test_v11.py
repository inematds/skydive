import io
import json
import unittest
from contextlib import redirect_stdout

from skydive import __main__ as cli
from skydive import checklist, comandos, horas, placar, preparo


class Fastest(unittest.TestCase):
    def test_pro500_fastest_uma_hora_util_estoura(self):
        r = horas.calcular("pro500", 1, 5, "fastest")
        self.assertEqual(r["franquia_horas_semana"], 2.7)
        self.assertGreaterEqual(r["percentual"], 100)

    def test_fastest_so_no_pro500(self):
        with self.assertRaises(horas.PlanoInvalido):
            horas.calcular("pro100", 1, 5, "fastest")

    def test_velocidade_invalida(self):
        with self.assertRaises(ValueError):
            horas.calcular("pro500", 1, 5, "turbo")

    def test_padrao_continua_igual(self):
        self.assertEqual(horas.calcular("pro500", 1, 5)["franquia_horas_semana"], 25.0)


class Conta(unittest.TestCase):
    def test_autorizar_app_e_alto(self):
        r = checklist.checar("Conecta a minha conta do Instagram e autoriza o app")
        self.assertEqual(r["nivel"], "alto")
        self.assertIn("conta", {a["risco"] for a in r["achados"]})


class Preparo(unittest.TestCase):
    def test_tem_permissoes_e_parar_escuta(self):
        r = preparo.lista()
        self.assertIn("permissoes", {i["id"] for i in r["antes"]})
        self.assertTrue(any("escuta" in d for d in r["depois"]))


class Placar(unittest.TestCase):
    def test_filtra_falhou(self):
        r = placar.listar("falhou")
        self.assertTrue(r["itens"])
        self.assertTrue(all(i["resultado"] == "falhou" for i in r["itens"]))

    def test_contagem_soma_tudo(self):
        r = placar.listar()
        self.assertEqual(sum(r["contagem"].values()), len(r["itens"]))

    def test_resultado_invalido(self):
        with self.assertRaises(ValueError):
            placar.listar("talvez")


class ComandosNovos(unittest.TestCase):
    def test_temas_novos(self):
        temas = comandos.listar()["temas"]
        for t in ("dados", "edicao-voz", "agentes"):
            self.assertIn(t, temas)


class CliNova(unittest.TestCase):
    def rodar(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli.main(list(args))
        return code, buf.getvalue()

    def test_horas_fastest(self):
        code, out = self.rodar("--json", "horas", "--plano", "pro500", "--horas-dia", "0.5", "--dias", "5",
                               "--velocidade", "fastest")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["velocidade"], "fastest")

    def test_preparo_e_placar(self):
        self.assertEqual(self.rodar("preparo")[0], 0)
        code, out = self.rodar("placar", "funcionou")
        self.assertEqual(code, 0)
        self.assertIn("StarCraft", out)
