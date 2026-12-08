# Clínica Vida+ — Protótipo de Gestão e Controle de Atendimento

Sistema em Python para cadastro de pacientes, geração de indicadores operacionais e validação lógica de regras de acesso para o projeto integrado de Análise e Desenvolvimento de Sistemas (Faculdade Anhanguera).

---

## Problema e Solução

A Clínica Vida+ enfrentava gargalos operacionais decorrentes de controles manuais: dificuldade para consolidar cadastros e indicadores básicos de pacientes, falta de critérios objetivos na liberação de atendimentos e ausência de rastreabilidade de requisitos funcionais.

Este repositório implementa e valida, por meio de código executável e testes unitários, dois núcleos do projeto:

1. **Gestão de Pacientes e Estatísticas (`clinica_vida_mais.py`):** interface de linha de comando em laço contínuo para cadastro, busca parcial, listagem tabular e cálculo de indicadores (total de pacientes, média de idade, paciente mais novo e mais velho).
2. **Motor de Regras de Controle de Acesso (`controle_atendimento.py`):** formalização booleana das regras de liberação para *Consulta Normal* e *Emergência*, gerando e auditando automaticamente as 16 combinações da tabela verdade e o cenário prático do estudo de caso.

---

## Decisões de Engenharia e Regras de Negócio

- **Separação entre I/O e lógica pura:** as funções de cálculo (`calcular_estatisticas`, `buscar_por_nome`, `consulta_normal`, `emergencia`) são puras e desacopladas da entrada/saída de terminal, viabilizando testes unitários determinísticos sem *mocks* de `stdin`/`stdout`.
- **Validação defensiva de entrada:** tratamento explícito de campos vazios, idades negativas e `ValueError` em entradas não numéricas, além de proteção contra divisão por zero / coleções vazias ao consultar estatísticas.
- **Verificação exaustiva de regras lógicas:** uso de `itertools.product` para avaliar todas as $2^4 = 16$ combinações das variáveis `A` (agendamento), `B` (documentos em dia), `C` (médico disponível) e `D` (pagamentos em dia):
  - **Consulta Normal:** `(A ∧ B ∧ C) ∨ (B ∧ C ∧ D)` — libera atendimento em **3 de 16** cenários.
  - **Emergência:** `C ∧ (B ∨ D)` — libera atendimento em **6 de 16** cenários.
- **Testes automatizados (`unittest`):** suíte com 8 testes cobrindo casos nominais, listas vazias, busca *case-insensitive*, contagem das 16 linhas da tabela verdade e o cenário prático (`A=F, B=V, C=V, D=F`).

---

## Modelagem Funcional (Casos de Uso)

```mermaid
flowchart LR
    Secretaria([Secretária])
    Medico([Médico])

    subgraph Sistema["Sistema de Gestão de Consultas - Clínica Vida+"]
        UC1((Cadastrar Paciente))
        UC2((Agendar Consulta))
        UC3((Confirmar Consulta))
        UC4((Cancelar Consulta))
        UC5((Gerar Receita))
        UC6((Imprimir Receita))
    end

    Secretaria --- UC1
    Secretaria --- UC2
    Secretaria --- UC3
    Secretaria --- UC4

    Medico --- UC4
    Medico --- UC5

    UC2 -.->|"«include»"| UC1
    UC3 -.->|"«include»"| UC1
    UC5 -.->|"«include»"| UC6
```

- `Agendar Consulta` e `Confirmar Consulta` incluem obrigatoriamente `Cadastrar Paciente` (`«include»`), garantindo integridade cadastral prévia.
- `Gerar Receita` inclui automaticamente `Imprimir Receita` (`«include»`), refletindo a regra de emissão vinculada à impressão.

---

## Estrutura do Repositório

```text
.
├── clinica_vida_mais.py          # CLI de cadastro, busca, listagem e estatísticas de pacientes
├── test_clinica_vida_mais.py     # Testes unitários do módulo de pacientes
├── controle_atendimento.py       # Motor lógico e gerador das tabelas verdade (16 combinações)
├── test_controle_atendimento.py  # Testes unitários das regras de controle de acesso
├── docs/images/                  # Evidências de execução, testes e gestão ágil (Trello)
├── .gitignore
└── README.md
```

---

## Evidências de Execução e Gestão

### Execução do Sistema CLI (`clinica_vida_mais.py`)

| Cadastro de Paciente | Listagem Organizada | Estatísticas da Clínica |
| :---: | :---: | :---: |
| ![Cadastro de paciente](docs/images/cli-cadastro.png) | ![Listagem de pacientes](docs/images/cli-listagem.png) | ![Estatísticas da clínica](docs/images/cli-estatisticas.png) |

### Testes Automatizados (`unittest`)

<p align="center">
  <img src="docs/images/testes-unitarios.png" alt="Execução dos testes unitários" width="600" />
</p>

### Gestão Ágil das Sprints (Scrum no Trello)

**Sprint 1 — Modelagem, Lógica e Estrutura de Dados:**
![Quadro Trello - Sprint 1 concluída](docs/images/trello-sprint1.png)

**Sprint 2 — Implementação e Testes em Python:**
![Quadro Trello - Sprint 2 concluída](docs/images/trello-sprint2.png)

---

## Como Executar

### Pré-requisitos
- Python **3.10+** (sem dependências externas; utiliza apenas a biblioteca padrão).

### 1. Clonar o repositório
```bash
git clone https://github.com/CaioSantanaDEV/projeto_integrado_anhanguera_clinica_vida_mais.git
cd projeto_integrado_anhanguera_clinica_vida_mais
```

### 2. Executar o sistema de gestão de pacientes
```bash
python clinica_vida_mais.py
```

### 3. Executar a validação lógica e tabelas verdade
```bash
python controle_atendimento.py
```

### 4. Executar a suíte completa de testes unitários
```bash
python -m unittest discover -v
```

Saída esperada: `Ran 8 tests ... OK`.

---

## Tecnologias Utilizadas

- **Linguagem:** Python 3 (tipagem estática com *type hints* nativos)
- **Testes:** `unittest` (biblioteca padrão)
- **Modelagem:** Mermaid / UML (Diagrama de Casos de Uso)
- **Gestão do Projeto:** Scrum / Trello
