# Divisão do Trabalho — Gestão de Despesas Pessoais
**Grupo 4 | LP 2026/2027 | IPBeja**

> Este documento define **quem é responsável por que código**, para equilibrar o trabalho (~50/50) e evitar conflitos no Git.

---

## Resumo

| Membro | Área | Linhas (aprox.) |
|---|---|---|
| **A** — Francisco | Modelos, Persistência, Validação de input | ~700 |
| **B** — João| Lógica de negócio, Menus da CLI, Arranque | ~650 |

---

## 👤 Membro A — Modelos, Persistência e Validação

### Ficheiros

| Ficheiro | Responsabilidade | Linhas |
|---|---|---|
| `models/movimento.py` | Classe `Movimento` | 182 |
| `models/carteira.py` | Classe `Carteira` | 107 |
| `models/exceptions.py` | Exceções personalizadas | 29 |
| `models/__init__.py` | Exports do pacote | 23 |
| `storage/data_manager.py` | Leitura/escrita JSON | 68 |
| `storage/__init__.py` | Exports do pacote | 7 |
| `ui/cli.py` (linhas 333–402) | Funções auxiliares de input/output | ~70 |
| `tests/test_movimentos.py` | Testes de `Movimento` e `Carteira` | 148 |
| `tests/test_storage.py` | Testes de persistência | 66 |

### Funções / métodos

- **`Movimento`**: `__init__` (validação), `to_dict`, `from_dict`, `to_tuple`, `from_tuple`, `__eq__`, `__str__`, `__repr__`
- **`Carteira`**: `adicionar_movimento`, `listar_movimentos`, `obter_por_id`, `remover_movimento`, `atualizar_movimento`, `como_tuplos`, `limpar`, `__len__`, `__iter__`, `__getitem__`
- **Exceções**: `ValorInvalidoError`, `CategoriaInvalidaError`, `MovimentoNaoEncontradoError`, `DataInvalidaError`, `TipoInvalidoError`
- **Storage**: `salvar_dados`, `carregar_dados`
- **CLI (auxiliares)**: `_pedir_texto`, `_pedir_float`, `_pedir_data`, `_pedir_opcao`, `_imprimir_tabela`, `_carregar_dados`, `_guardar_dados`

### Conceitos a defender
POO (classes, encapsulamento, métodos especiais), exceções personalizadas, `try/except`, ficheiros JSON, `uuid`, `datetime`, `pytest.raises()`.

---

## 👤 Membro B — Lógica de Negócio, Menus e Arranque

### Ficheiros

| Ficheiro | Responsabilidade | Linhas |
|---|---|---|
| `services/finance_service.py` | Filtros, ordenação, cálculos, exportação | 162 |
| `services/__init__.py` | Exports do pacote | 5 |
| `ui/cli.py` (linhas 1–332) | Classe `CLI`: ciclo principal e menus | ~330 |
| `ui/__init__.py` | Exports do pacote | 7 |
| `main.py` | Ponto de entrada | 27 |
| `tests/test_service.py` | Testes dos serviços | 123 |

### Funções / métodos

- **Filtros (`filter` + `lambda`)**: `filtrar_por_tipo`, `filtrar_por_categoria`, `filtrar_por_mes`, `filtrar_por_intervalo_valores`
- **Ordenação (`sorted` + `key`)**: `ordenar_por_data`, `ordenar_por_valor`
- **Cálculos**: `calcular_totais`, `calcular_saldo`, `total_por_categoria`, `resumo_mensal`
- **Exportação (`map`)**: `exportar_para_lista_dicts`, `exportar_para_lista_tuplos`
- **CLI (menus)**: `__init__`, `iniciar`, `_mostrar_menu_principal`, `_adicionar_movimento`, `_listar_movimentos`, `_menu_filtros`, `_menu_ordenacao`, `_atualizar_movimento`, `_remover_movimento`, `_mostrar_resumo`, `_mostrar_totais_por_categoria`, `_mostrar_como_tuplos`

### Conceitos a defender
Programação funcional (`filter`, `map`, `sorted`, `lambda`), dicionários para agregação, estrutura de menus, fluxo da aplicação.

---

## 🔗 Contratos entre os dois membros

O código de B **depende** do código de A. Para não haver bloqueios:

1. **A** define primeiro a interface pública de `Movimento` e `Carteira` (nomes dos atributos e métodos). Mudanças a essa interface **têm de ser avisadas** ao B.
2. **B** usa as funções auxiliares `_pedir_*` e `_imprimir_tabela` **sem as alterar**. Se precisar de uma nova, pede ao A.
3. Em `ui/cli.py`, cada um mexe **apenas na sua zona** do ficheiro.

---

## 🌿 Regras de Git

- Cada membro trabalha num ramo próprio: `membro-a/<tarefa>` e `membro-b/<tarefa>`.
- Commits pequenos e frequentes, no formato `tipo(área): descrição`:
  - `feat(models): ...`, `feat(storage): ...` → A
  - `feat(service): ...`, `feat(ui): ...` → B
  - `test: ...`, `fix: ...`, `docs: ...`, `refactor: ...` → ambos
- Antes do merge para `main`, correr: `pytest tests/ -v`
- O outro membro revê o código antes do merge.

---

## 🤝 Tarefas em conjunto

| Tarefa | Como dividir |
|---|---|
| PEP 8 e docstrings (`flake8 .`) | Cada um trata dos seus ficheiros; no fim, revisão cruzada |
| `README.md` | A: Instalação, Dependências, Testes · B: Execução, Exemplos de Utilização |
| `docs/relatorio.md` | A: Estruturas de Dados, POO · B: Programação Funcional, Arquitetura |
| Integração e testes finais | Juntos |
| Preparação da defesa | Cada um explica o seu código **e** percebe o do outro |

---

## ✅ Checklist de progresso

### Membro A
- [ ] `Movimento` completo e validado
- [ ] `Carteira` com CRUD completo
- [ ] Exceções personalizadas usadas em `Movimento`
- [ ] `data_manager` lida com ficheiro inexistente e JSON corrompido
- [ ] Funções auxiliares da CLI com validação
- [ ] `test_movimentos.py` e `test_storage.py` a passar

### Membro B
- [ ] Todos os filtros com `filter` + `lambda`
- [ ] Ordenações com `sorted`
- [ ] Cálculos (saldo, totais, resumo mensal) corretos
- [ ] Todos os menus da CLI funcionais
- [ ] `main.py` arranca a aplicação
- [ ] `test_service.py` a passar

### Conjunto
- [ ] `pytest tests/ -v` sem falhas
- [ ] `flake8 .` sem erros
- [ ] README e relatório finalizados
- [ ] Testado em Windows e Linux/macOS
