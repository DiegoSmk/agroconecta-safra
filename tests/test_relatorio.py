"""Testes do relatório diário."""

import unittest

from src.agroconecta.leitura_sensores import Leitura
from src.agroconecta.relatorio import formatar_relatorio, resumo_por_talhao


class TestRelatorio(unittest.TestCase):

    def test_agrupa_por_talhao(self):
        leituras = [
            Leitura("norte", 20.0, 30.0),
            Leitura("sul", 60.0, 28.0),
            Leitura("norte", 30.0, 31.0),
        ]
        resumo = resumo_por_talhao(leituras)
        self.assertEqual(sorted(resumo), ["norte", "sul"])
        self.assertEqual(resumo["norte"]["leituras"], 2)
        self.assertEqual(resumo["norte"]["umidade_media"], 25.0)

    def test_estado_usa_a_ultima_leitura(self):
        leituras = [Leitura("norte", 10.0, 30.0), Leitura("norte", 70.0, 30.0)]
        self.assertEqual(resumo_por_talhao(leituras)["norte"]["estado"], "normal")

    def test_relatorio_vazio(self):
        self.assertIn("Nenhuma leitura", formatar_relatorio([]))

    def test_relatorio_tem_uma_secao_por_talhao(self):
        leituras = [Leitura("norte", 10.0, 30.0), Leitura("sul", 55.0, 30.0)]
        texto = formatar_relatorio(leituras)
        self.assertEqual(texto.count("Talhão:"), 2)
        self.assertIn("Irrigar", texto)


if __name__ == "__main__":
    unittest.main()
