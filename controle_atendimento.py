"""Sistema de controle de acesso automático da Clínica Vida+ (Passo 3)."""

from itertools import product


def consulta_normal(a: bool, b: bool, c: bool, d: bool) -> bool:
    """Retorna True se o paciente puder ser atendido em Consulta Normal.

    Expressão lógica: (A ∧ B ∧ C) ∨ (B ∧ C ∧ D)
    """
    return (a and b and c) or (b and c and d)


def emergencia(b: bool, c: bool, d: bool) -> bool:
    """Retorna True se o paciente puder ser atendido em Emergência.

    Expressão lógica: C ∧ (B ∨ D)
    """
    return c and (b or d)


def vf(valor: bool) -> str:
    """Converte booleano para 'V' ou 'F'."""
    return "V" if valor else "F"


def gerar_combinacoes() -> list[tuple[bool, bool, bool, bool]]:
    """Gera as 16 combinações possíveis para (A, B, C, D) de V para F."""
    return list(product([True, False], repeat=4))


def exibir_tabela_verdade() -> tuple[int, int]:
    """Exibe as tabelas verdade completas e retorna a contagem de atendimentos."""
    combinacoes = gerar_combinacoes()
    total_normal = 0
    total_emergencia = 0

    print("=== TABELA VERDADE - CONTROLE DE ACESSO CLÍNICA VIDA+ ===")
    print("A: Agendamento | B: Documentos OK | C: Médico disponível | D: Pagamentos em dia\n")
    print(f"{'A':^3} {'B':^3} {'C':^3} {'D':^3} | {'Consulta Normal':^17} | {'Emergência':^12}")
    print("-" * 52)

    for a, b, c, d in combinacoes:
        res_normal = consulta_normal(a, b, c, d)
        res_emerg = emergencia(b, c, d)

        if res_normal:
            total_normal += 1
        if res_emerg:
            total_emergencia += 1

        print(
            f"{vf(a):^3} {vf(b):^3} {vf(c):^3} {vf(d):^3} | "
            f"{vf(res_normal):^17} | {vf(res_emerg):^12}"
        )

    print("-" * 52)
    print(f"Situações com atendimento (Consulta Normal): {total_normal} de 16")
    print(f"Situações com atendimento (Emergência):      {total_emergencia} de 16")
    return total_normal, total_emergencia


def avaliar_situacao_pratica() -> None:
    """Avalia o cenário prático proposto no Passo 3."""
    a, b, c, d = False, True, True, False
    res_normal = consulta_normal(a, b, c, d)
    res_emerg = emergencia(b, c, d)

    print("\n=== SITUAÇÃO PRÁTICA ===")
    print("Condições: A=F (sem agendamento), B=V (docs OK), C=V (médico disp.), D=F (pag. atrasado)")
    print(f"Consulta Normal: {vf(res_normal)} ({'Atendido' if res_normal else 'Não atendido'})")
    print(f"Emergência:      {vf(res_emerg)} ({'Atendido' if res_emerg else 'Não atendido'})")


def main() -> None:
    """Executa a geração das tabelas verdade e a avaliação do caso prático."""
    exibir_tabela_verdade()
    avaliar_situacao_pratica()


if __name__ == "__main__":
    main()
