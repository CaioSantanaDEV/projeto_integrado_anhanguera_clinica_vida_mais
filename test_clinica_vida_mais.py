"""Testes automatizados para o sistema Clínica Vida+ (Passo 2)."""

import unittest
from clinica_vida_mais import buscar_por_nome, calcular_estatisticas


class TestClinicaVidaMais(unittest.TestCase):
    def setUp(self) -> None:
        self.pacientes = [
            {"nome": "João Silva", "idade": 45, "telefone": "(11) 99999-9999"},
            {"nome": "Maria Souza", "idade": 25, "telefone": "(11) 98888-8888"},
            {"nome": "Carlos Lima", "idade": 65, "telefone": "(11) 97777-7777"},
        ]

    def test_estatisticas_lista_vazia(self) -> None:
        self.assertIsNone(calcular_estatisticas([]))

    def test_estatisticas_valores_corretos(self) -> None:
        stats = calcular_estatisticas(self.pacientes)
        self.assertIsNotNone(stats)
        self.assertEqual(stats["total"], 3)
        self.assertAlmostEqual(stats["media_idade"], 45.0)
        self.assertEqual(stats["mais_novo"]["nome"], "Maria Souza")
        self.assertEqual(stats["mais_velho"]["nome"], "Carlos Lima")

    def test_buscar_por_nome_parcial_e_case_insensitive(self) -> None:
        resultado = buscar_por_nome(self.pacientes, "silva")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0]["nome"], "João Silva")

    def test_buscar_por_nome_inexistente(self) -> None:
        self.assertEqual(buscar_por_nome(self.pacientes, "Ana"), [])


if __name__ == "__main__":
    unittest.main()
