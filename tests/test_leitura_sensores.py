"""Testes da normalização das leituras de campo."""

import unittest

from src.agroconecta.leitura_sensores import (
    Leitura,
    LeituraInvalida,
    media_umidade,
    normalizar_umidade,
)


class TestNormalizacao(unittest.TestCase):

    def test_arredonda_para_duas_casas(self):
        self.assertEqual(normalizar_umidade(31.456), 31.46)

    def test_aceita_limites_da_faixa(self):
        self.assertEqual(normalizar_umidade(0.0), 0.0)
        self.assertEqual(normalizar_umidade(100.0), 100.0)

    def test_rejeita_valor_negativo(self):
        with self.assertRaises(LeituraInvalida):
            normalizar_umidade(-1.0)

    def test_rejeita_valor_acima_de_cem(self):
        with self.assertRaises(LeituraInvalida):
            normalizar_umidade(100.5)


class TestLeitura(unittest.TestCase):

    def test_cria_leitura_valida(self):
        leitura = Leitura("talhao-norte", 28.5, 31.2)
        self.assertEqual(leitura.talhao, "talhao-norte")

    def test_rejeita_talhao_sem_nome(self):
        with self.assertRaises(LeituraInvalida):
            Leitura("   ", 28.5, 31.2)

    def test_rejeita_umidade_fora_da_faixa(self):
        with self.assertRaises(LeituraInvalida):
            Leitura("talhao-norte", 120.0, 31.2)

    def test_media_de_umidade(self):
        leituras = [
            Leitura("talhao-norte", 20.0, 30.0),
            Leitura("talhao-norte", 30.0, 32.0),
        ]
        self.assertEqual(media_umidade(leituras), 25.0)

    def test_media_sem_leituras(self):
        with self.assertRaises(ValueError):
            media_umidade([])


if __name__ == "__main__":
    unittest.main()
