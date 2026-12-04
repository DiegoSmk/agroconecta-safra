"""Testes da classificação e dos alertas de irrigação."""

import unittest

from src.agroconecta.alertas import (
    ATENCAO,
    CRITICO,
    NORMAL,
    alertas_que_exigem_acao,
    classificar,
    gerar_alerta,
)
from src.agroconecta.leitura_sensores import Leitura


def leitura(umidade: float) -> Leitura:
    return Leitura("talhao-norte", umidade, 30.0)


class TestClassificacao(unittest.TestCase):

    def test_umidade_abaixo_de_25_e_critica(self):
        self.assertEqual(classificar(leitura(12.0)), CRITICO)

    def test_limite_de_25_entra_em_atencao(self):
        self.assertEqual(classificar(leitura(25.0)), ATENCAO)

    def test_umidade_entre_25_e_40_e_atencao(self):
        self.assertEqual(classificar(leitura(33.5)), ATENCAO)

    def test_umidade_acima_de_40_e_normal(self):
        self.assertEqual(classificar(leitura(55.0)), NORMAL)


class TestAlerta(unittest.TestCase):

    def test_alerta_critico_exige_acao(self):
        alerta = gerar_alerta(leitura(10.0))
        self.assertTrue(alerta.exige_acao)
        self.assertIn("Irrigar", alerta.recomendacao)

    def test_alerta_normal_nao_exige_acao(self):
        alerta = gerar_alerta(leitura(60.0))
        self.assertFalse(alerta.exige_acao)

    def test_filtra_apenas_alertas_criticos(self):
        leituras = [leitura(10.0), leitura(30.0), leitura(70.0)]
        criticos = alertas_que_exigem_acao(leituras)
        self.assertEqual(len(criticos), 1)
        self.assertEqual(criticos[0].talhao, "talhao-norte")


if __name__ == "__main__":
    unittest.main()
