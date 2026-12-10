# Plano de Desenvolvimento do Projeto: Gestão de Despesas Pessoais
**Unidade Curricular:** Linguagens de Programação (2026/2027)  
**Instituição:** Licenciatura em Engenharia Informática — IPBeja  
**Docente:** Prof. Pedro Moreira  
**Tema:** Grupo 4 — Gestão de Despesas Pessoais  

| Nome | Número | Email |
|------|--------|-------|
| Francisco Soudo | 14060 | 14060@stu.ipbeja.pt |
| João Soares | 25961 | 25961@stu.ipbeja.pt |

> **Instalação, execução, exemplos e testes:** ver [`codigo/README.md`](codigo/README.md).

---

## 1. Visão Geral e Enquadramento

O objetivo deste projeto é desenvolver uma aplicação em **Python 3** modular, orientada a objetos, resiliente a erros, testada e persistente, para permitir aos utilizadores gerirem as suas despesas e receitas diárias e mensais.

A implementação privilegia a **qualidade da solução** em detrimento da quantidade de funcionalidades, garantindo código limpo, testado e bem documentado.

### Funcionalidades Mínimas Exigidas
* **CRUD Completo:** Criar, consultar, atualizar e remover receitas e despesas.
* **Categorização e Períodos:** Registo de categorias (ex.: Alimentação, Transporte, Lazer) e acompanhamento mensal/diário.
* **Filtros e Pesquisas:** Filtragem por data, categoria ou intervalo de valores; ordenação por data ou valor.
* **Persistência de Dados:** Guardar e carregar dados em ficheiros **JSON**.
* **Tratamento de Erros:** Validação estrita de *inputs* com blocos `try/except` e exceções personalizadas.
* **Orientação a Objetos (POO):** Utilização de classes e objetos com separação clara de responsabilidades.
* **Programação Funcional:** Uso de funções de ordem superior (`map`, `filter`, `sorted` com `key=`, `lambda`).
* **Testes Automatizados:** Testes unitários das funcionalidades nucleares com `pytest`.
* **Interface:** Interface de linha de comandos (CLI) interativa e intuitiva.

---

## 2. Estrutura Modular do Projeto

```text
codigo/
│
├── models/
│   ├── __init__.py
│   ├── movimento.py       # Classe Movimento (receita ou despesa) com validação
│   ├── carteira.py        # Classe Carteira: gestão da coleção de movimentos (CRUD)
│   └── exceptions.py      # Exceções personalizadas
│
├── storage/
│   ├── __init__.py
│   └── data_manager.py    # Leitura e escrita em JSON
│
├── services/
│   ├── __init__.py
│   └── finance_service.py # Lógica de negócio: filtros, ordenação, totais, saldo, orçamento
│
├── ui/
│   ├── __init__.py
│   └── cli.py             # Interface no terminal (menus, inputs, tabelas)
│
├── tests/
│   ├── test_movimentos.py # Testes de Movimento e Carteira
│   ├── test_storage.py    # Testes de leitura/escrita
│   └── test_service.py    # Testes de filtros e cálculos
│
├── dados/
│   └── movimentos.json    # Criado automaticamente (não versionado)
│
├── CHANGELOG.md           # Registo de alterações
├── README.md              # Manual de utilização
├── requirements.txt       # Dependências (pytest)
└── main.py                # Ponto de entrada da aplicação
```

---

## 3. Planeamento Cronológico por Entregas

### Fase 1: Entrega Intermédia 1 (Até 22 de Outubro)
> **Objetivo:** Definir a proposta, modelo de dados inicial, estrutura Git e funções/classes base.  
> **Nota:** Esta fase inclui uma defesa oral — todos os membros devem saber explicar o problema e as decisões iniciais.

- [x] **Documento de Proposta:**
  - Descrever claramente o problema a resolver e o cenário de utilização.
  - Listar as funcionalidades essenciais previstas para a aplicação.
  - Identificar riscos e dificuldades antecipadas (ex: validação de datas, IDs únicos).
  - Justificar a escolha das estruturas de dados a utilizar (listas, tuplos, dicionários).
- [x] **Configuração do Repositório Git:**
  - Garantir o acesso ao repositório Git fornecido pelo docente.
  - Criar o ficheiro `.gitignore` (para ignorar `__pycache__`, `.pytest_cache`, `.venv`).
  - Adicionar o ficheiro `requirements.txt` básico.
- [x] **Modelação Orientada a Objetos (`models/movimento.py`):**
  - Classe `Movimento` com `id` (único, `uuid4`), `data` (AAAA-MM-DD), `tipo` (receita/despesa), `categoria`, `descricao` e `valor`.
  - Métodos de validação que garantem, entre outros, que os valores são positivos.
- [x] **Coleção de Dados Inicial (`models/carteira.py`):**
  - Classe `Carteira` com uma lista interna para armazenar os movimentos.
  - Métodos `adicionar_movimento()`, `listar_movimentos()`, `remover_movimento()`.
- [x] **Skeleton da Aplicação:**
  - Ficheiro `main.py` que inicia o programa.
- [x] **Registo Git:**
  - Commits periódicos e descritivos.
- [x] **Preparação para a Defesa Oral.**

---

### Fase 2: Entrega Intermédia 2 (Até 17 de Dezembro)
> **Objetivo:** Protótipo quase completo, persistência, validações/exceções, programação funcional e testes unitários.  
> **Nota:** Esta fase inclui uma defesa oral — o docente pode colocar questões sobre o código e as decisões tomadas.

- [x] **Módulo de Persistência (`storage/data_manager.py`):**
  - `salvar_dados()` e `carregar_dados()` em **JSON**.
  - Tratamento de ficheiro inexistente, JSON corrompido e movimentos inválidos.
- [x] **Tratamento de Exceções e Validações (`ui/cli.py` & `models/`):**
  - Conversão segura de valores (aceita `12,50` e `12.50`) e validação de datas no formato ISO.
  - Exceções personalizadas: `GestorDespesasError`, `ValorInvalidoError`, `CategoriaInvalidaError`, `DataInvalidaError`, `TipoInvalidoError`, `MovimentoNaoEncontradoError`.
- [x] **Estruturas de Dados Avançadas:**
  - **Dicionários** para agrupamentos (totais por categoria, resumo mensal).
  - **Conjuntos** (`set`) para a lista de categorias únicas no filtro.
  - **Estruturas aninhadas** (`CATEGORIAS`: dicionário de tuplos por tipo).
- [x] **Programação Funcional (`services/finance_service.py`):**
  - `filter()` + `lambda` em todos os filtros.
  - `sorted(key=lambda ...)` para ordenar por data ou valor.
  - `map()` na exportação para dicionários e tuplos.
  - Cálculo de saldo, totais de receitas/despesas, resumo mensal, gasto diário e orçamento.
- [x] **Testes Automatizados (`tests/`):** 53 testes `pytest`, todos a passar.
- [x] **Documentação Inicial:** `codigo/README.md` com instalação, execução e exemplos; docstrings nas funções.
- [x] **Demonstração do Protótipo:** aplicação funcional com persistência, exceções e testes.
- [ ] **Preparação para a Defesa Oral:**
  - Cada membro deve saber explicar o seu módulo, as decisões de programação funcional e como os testes foram construídos.
  - Incorporar no plano o feedback recebido do docente.

---

### Fase 3: Entrega Final (Até 13 de Janeiro)
> **Objetivo:** Refatoração, limpeza de código, documentação final, relatório técnico e preparação para defesa.

- [ ] **Refatoração e Boas Práticas:**
  - Garantir o cumprimento das convenções PEP 8.
  - Adicionar docstrings em todas as funções, módulos e classes.
  - Eliminar duplicação de lógica entre módulos.
- [ ] **Relatório Técnico (`docs/relatorio.md`):**
  - Descrição do problema e objetivos.
  - Diagrama ou descrição da arquitetura de módulos.
  - Decisões de design (estruturas de dados e justificação, padrões POO).
  - Dificuldades encontradas e como foram resolvidas.
  - Limitações conhecidas e possíveis melhorias futuras.
- [ ] **Finalização do Ficheiro `README.md`** (rever e completar o que já existe em `codigo/README.md`).
- [ ] **Validação do Repositório Git:** confirmar que o histórico reflete o trabalho de todos os membros.
- [ ] **Testes de Compatibilidade:** testar num ambiente limpo (Windows, Linux ou macOS).
- [ ] **Preparação para a Defesa Final:**
  - Todos os membros sabem explicar as decisões técnicas e partes do código.
  - Apresentação sintética da solução.
  - Demonstração e justificação de todas as funcionalidades.

---

## Estado Atual do Repositório

*Última atualização: 10 de dezembro de 2026*

### Organização do repositório

| Pasta | Conteúdo |
|---|---|
| `codigo/` | **Código Python da aplicação** (protótipo funcional da Fase 2). Ver `codigo/README.md` para instalação, execução e testes. |
| `Implementação/` | Plano de implementação do Grupo 4, organizado em sprints. |

> As pastas `0.01/` (pseudocódigo da Fase 1) e `Projecto/gestao_despesas/`
> (esqueleto de referência) foram removidas a 10 de dezembro. Continuam
> disponíveis no histórico do Git.

### Progresso por fase

| Fase | Prazo | Estado |
|---|---|---|
| Fase 1 - Proposta e modelação | 22 de outubro | Concluída |
| Fase 2 - Protótipo, persistência e testes | 17 de dezembro | Concluída (falta a preparação da defesa) |
| Fase 3 - Entrega final | 13 de janeiro | Por iniciar |

### Ponto de situação do código (`codigo/`)

| Ficheiro | Estado |
|---|---|
| `main.py` | Concluído. Ponto de entrada que cria a `CLI` e inicia o menu. |
| `models/exceptions.py` | Concluído. `GestorDespesasError` e subclasses `ValorInvalidoError`, `CategoriaInvalidaError`, `MovimentoNaoEncontradoError`, `DataInvalidaError` e `TipoInvalidoError`. |
| `models/movimento.py` | Concluído. Classe `Movimento` com validação no construtor, ids `uuid4`, propriedades só de leitura, `valor_com_sinal`, conversões dict/tuplo, `__eq__`, `__str__` e `__repr__`. As datas são normalizadas para `AAAA-MM-DD`. |
| `models/carteira.py` | Concluído (reimplementado a 8 dez). CRUD completo (`adicionar`, `listar`, `obter_por_id`, `atualizar`, `remover`), `como_tuplos`, `limpar`, `__len__`, `__iter__` e `__getitem__`. |
| `services/finance_service.py` | Concluído. Filtros com `filter` + `lambda` (tipo, categoria, mês, período, valores, descrição), ordenação com `sorted`, totais, saldo, totais por categoria, resumo mensal, gasto diário, orçamento e exportação com `map`. |
| `storage/data_manager.py` | Concluído. Gravar e carregar em JSON, com tratamento de ficheiro inexistente, JSON corrompido e movimentos inválidos. |
| `ui/cli.py` | Concluído. Classe `CLI` com menu principal (11 opções), submenus de filtros e ordenação, confirmação antes de remover e gravação ao sair e com Ctrl+C. |
| `tests/` | 53 testes, todos a passar: 27 em `test_movimentos.py`, 20 em `test_service.py` e 6 em `test_storage.py`. |
| `requirements.txt` | Concluído (`pytest`). |
| `CHANGELOG.md` | Criado a 10 dez (correção da normalização de datas). |

### Histórico de desenvolvimento

| Data | Trabalho realizado |
|---|---|
| 8 out | Criação do repositório, plano do projeto e identificação dos autores |
| 19–21 out | Pseudocódigo e modelação da Fase 1 (versão 0.01) |
| 3 dez | Primeira versão do código: `Movimento`, exceções, persistência e testes |
| 8 dez | `finance_service`: filtros, ordenação, cálculos e exportação; reimplementação da `Carteira` |
| 9 dez | CLI: menu principal, adicionar e listar, filtros, ordenação, atualizar e remover (PR #1) |
| 10 dez | CLI: resumos, orçamento e tuplos; `.gitignore`; gravação com Ctrl+C; README com execução e exemplos (PR #2) |
| 10 dez | Correção: datas sem zeros à esquerda (`2026-12-7`) estragavam filtros e ordenação; +5 testes; `CHANGELOG.md`; READMEs atualizados; limpeza de pastas antigas |

### Em falta

**Para a Fase 2 (17 dez):**
- Remover `codigo/dados/movimentos.json` do repositório (foi enviado por engano e contém dados pessoais).
- Preparar a defesa oral.

**Para a Fase 3 (13 jan):**
- Relatório técnico (`docs/relatorio.md`).
- Gravar logo após cada alteração e fazer cópia de segurança do JSON antes de escrever por cima.
- Permitir alterar o tipo e a categoria de um movimento.
- Testes da CLI (com `monkeypatch`).
- Testar a aplicação num ambiente limpo.

### Como executar

```bash
cd codigo
pip install -r requirements.txt
python main.py
pytest -v
```

---

## 4. Guia de Boas Práticas de Commit (Git)

Os commits devem ser regulares e descritivos. Evite commits gigantescos ou genéricos como "Update" ou "Fix".

**Exemplos de Mensagens de Commit Recomendadas:**
* `feat(models): criar classe Movimento e validadores de valor`
* `feat(storage): implementar leitura e escrita em ficheiro JSON`
* `feat(service): adicionar filtros com funções de ordem superior (filter/sorted)`
* `fix(ui): adicionar bloco try-except na leitura de datas`
* `test(service): adicionar testes unitários para cálculo de saldos`
* `docs: atualizar instruções de execução no README.md`
* `docs: criar relatório técnico com decisões de design`

---

## 5. Critérios de Qualidade a Garantir

A qualidade da solução é tão importante quanto a quantidade de funcionalidades. Antes de qualquer entrega, verificar:

- [ ] O código é legível: nomes de variáveis e funções são significativos e descritivos?
- [ ] Não existe duplicação de lógica entre módulos (princípio DRY)?
- [ ] A separação de responsabilidades está clara (modelos, lógica, interface, persistência)?
- [ ] As funções de ordem superior são usadas de forma fundamentada e não forçada?
- [ ] A cobertura de testes é suficiente para as funcionalidades nucleares?
- [ ] O programa nunca termina abruptamente com uma exceção não tratada?

---

## 6. Checklist de Verificação Antes da Entrega Final

- [x] O código executa sem erros em Python 3?
- [ ] A aplicação funciona num ambiente limpo apenas instalando o `requirements.txt`?
- [x] O CRUD de despesas e receitas está 100% funcional?
- [x] A persistência em ficheiro JSON funciona ao fechar e reabrir o programa?
- [x] Todas as entradas inválidas do utilizador são capturadas sem fechar o programa (*crash*)?
- [x] O conjunto de testes automatizados executa e passa com sucesso (`pytest`)?
- [x] São utilizadas funções de ordem superior (`filter`, `sorted`, `map`) na lógica de serviço?
- [x] O ficheiro `README.md` inclui a secção de organização dos módulos?
- [ ] O relatório técnico (`docs/relatorio.md`) está completo?
- [ ] O histórico de commits é regular, distribuído e com mensagens descritivas?
- [ ] A aplicação foi testada num ambiente limpo (Windows/Linux/macOS)?
- [ ] Todos os membros sabem explicar o código e as decisões técnicas?
