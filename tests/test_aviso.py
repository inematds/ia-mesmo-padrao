import json
from pathlib import Path
import unittest
from unittest.mock import patch

from kit import aviso

DADOS = json.loads((aviso.ROOT / "caso.json").read_text(encoding="utf-8"))
EXEMPLO = (aviso.ROOT / "exemplo.txt").read_text(encoding="utf-8")


class AvisoTest(unittest.TestCase):
    def test_mesmo_prompt_nos_tres_caminhos(self):
        pedidos = []
        with patch.object(aviso, "executar", side_effect=lambda motor, pedido: pedidos.append((motor, pedido)) or EXEMPLO), patch("builtins.print"):
            for origem in ("claude", "codex", "bot"):
                self.assertEqual(aviso.main([origem, str(aviso.ROOT / "caso.json")]), 0)
        self.assertEqual([motor for motor, _ in pedidos], ["claude", "codex", "claude"])
        self.assertEqual(len({pedido for _, pedido in pedidos}), 1)

    def test_formato(self):
        self.assertTrue(aviso.conferir("Avise seus alunos.", DADOS))

    def test_fatos(self):
        errado = EXEMPLO.replace("19h", "18h").replace("página de status", "e-mail")
        self.assertEqual(aviso.conferir(errado, DADOS),
                         ["janela diferente do pedido", "canal de acompanhamento ausente"])

    def test_dados_invalidos(self):
        with self.assertRaises(ValueError):
            aviso.preparar({**DADOS, "janela": "terça\nquarta"})

    def test_passa_com_redacao_diferente(self):
        outro = EXEMPLO.replace("Acompanhe a", "Consulte a")
        self.assertEqual(aviso.processar(DADOS, lambda _: outro), outro.strip())

    def test_bloqueia_saida_reprovada(self):
        with self.assertRaisesRegex(ValueError, "revisão falhou"):
            aviso.processar(DADOS, lambda _: "Terminei.")
