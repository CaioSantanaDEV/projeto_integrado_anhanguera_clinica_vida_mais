"""Sistema de gestão simples de pacientes para a Clínica Vida+ (Passo 2)."""


def ler_inteiro_positivo(mensagem: str) -> int:
    """Lê um número inteiro não negativo do usuário, tratando entradas inválidas."""
    while True:
        entrada = input(mensagem).strip()
        try:
            valor = int(entrada)
        except ValueError:
            print("Erro: digite um número inteiro válido.")
            continue

        if valor < 0:
            print("Erro: a idade não pode ser negativa.")
            continue
        return valor


def ler_texto_obrigatorio(mensagem: str) -> str:
    """Lê um texto não vazio do usuário."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Erro: este campo não pode ficar vazio.")


def cadastrar_paciente(pacientes: list[dict]) -> None:
    """Cadastra um novo paciente na lista."""
    nome = ler_texto_obrigatorio("Nome do paciente: ")
    idade = ler_inteiro_positivo("Idade: ")
    telefone = ler_texto_obrigatorio("Telefone: ")

    pacientes.append({
        "nome": nome,
        "idade": idade,
        "telefone": telefone,
    })
    print("Paciente cadastrado com sucesso!")


def calcular_estatisticas(pacientes: list[dict]) -> dict | None:
    """Calcula total, idade média, paciente mais novo e mais velho."""
    if not pacientes:
        return None

    total = len(pacientes)
    soma_idades = sum(p["idade"] for p in pacientes)
    media_idade = soma_idades / total
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])

    return {
        "total": total,
        "media_idade": media_idade,
        "mais_novo": mais_novo,
        "mais_velho": mais_velho,
    }


def exibir_estatisticas(pacientes: list[dict]) -> None:
    """Exibe as estatísticas dos pacientes cadastrados."""
    stats = calcular_estatisticas(pacientes)
    if stats is None:
        print("Nenhum paciente cadastrado para calcular estatísticas.")
        return

    print("\n--- ESTATÍSTICAS DA CLÍNICA ---")
    print(f"Total de pacientes cadastrados: {stats['total']}")
    print(f"Idade média dos pacientes: {stats['media_idade']:.1f} anos")
    print(
        f"Paciente mais novo: {stats['mais_novo']['nome']} "
        f"({stats['mais_novo']['idade']} anos)"
    )
    print(
        f"Paciente mais velho: {stats['mais_velho']['nome']} "
        f"({stats['mais_velho']['idade']} anos)"
    )


def buscar_por_nome(pacientes: list[dict], termo: str) -> list[dict]:
    """Retorna pacientes cujo nome contém o termo buscado (sem diferenciar maiúsculas)."""
    termo_normalizado = termo.strip().lower()
    if not termo_normalizado:
        return []
    return [p for p in pacientes if termo_normalizado in p["nome"].lower()]


def buscar_paciente(pacientes: list[dict]) -> None:
    """Solicita um nome e exibe os pacientes encontrados."""
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    termo = ler_texto_obrigatorio("Digite o nome (ou parte do nome) para buscar: ")
    encontrados = buscar_por_nome(pacientes, termo)

    if not encontrados:
        print("Nenhum paciente encontrado com esse nome.")
        return

    print(f"\n--- RESULTADOS DA BUSCA ({len(encontrados)}) ---")
    for i, paciente in enumerate(encontrados, start=1):
        print(
            f"{i}. Nome: {paciente['nome']} | "
            f"Idade: {paciente['idade']} | "
            f"Telefone: {paciente['telefone']}"
        )


def listar_pacientes(pacientes: list[dict]) -> None:
    """Lista todos os pacientes cadastrados de forma organizada."""
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    print("\n--- LISTA DE PACIENTES ---")
    print(f"{'Nº':<4} {'Nome':<25} {'Idade':<7} {'Telefone':<18}")
    print("-" * 56)
    for i, paciente in enumerate(pacientes, start=1):
        print(
            f"{i:<4} {paciente['nome']:<25} "
            f"{paciente['idade']:<7} {paciente['telefone']:<18}"
        )


def exibir_menu() -> None:
    """Exibe o menu principal do sistema."""
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")


def main() -> None:
    """Executa o loop principal do sistema."""
    pacientes: list[dict] = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_paciente(pacientes)
        elif opcao == "2":
            exibir_estatisticas(pacientes)
        elif opcao == "3":
            buscar_paciente(pacientes)
        elif opcao == "4":
            listar_pacientes(pacientes)
        elif opcao == "5":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida. Escolha um número de 1 a 5.")


if __name__ == "__main__":
    main()
