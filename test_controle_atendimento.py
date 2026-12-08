"""Testes automatizados para o controle de acesso lógico (Passo 3)."""

import unittest
from controle_atendimento import consulta_normal, emergencia, gerar_combinacoes


class TestControleAcesso(unittest.TestCase):
    def test_total_combinacoes_tabela_verdade(self) -> None:
        combinacoes = gerar_combinacoes()
        self.assertEqual(len(combinacoes), 16)

    def test_contagem_consulta_normal(self) -> None:
        total = sum(1 for a, b, c, d in gerar_combinacoes() if consulta_normal(a, b, c, d))
        self.assertEqual(total, 3)

    def test_contagem_emergencia(self) -> None:
        total = sum(1 for _, b, c, d in gerar_combinacoes() if emergencia(b, c, d))
        self.assertEqual(total, 6)

    def test_situacao_pratica(self) -> None:
        a, b, c, d = False, True, True, False
        self.assertFalse(consulta_normal(a, b, c, d))
        self.assertTrue(emergencia(b, c, d))


if __name__ == "__main__":
    unittest.main()
