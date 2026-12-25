# Gestão de Despesas Pessoais

**Grupo 4 | Linguagens de Programação 2026/2027 | IPBeja**

| Nome | Número | Email |
|------|--------|-------|
| Francisco Soudo | 14060 | 14060@stu.ipbeja.pt |
| João Soares | 25961 | 25961@stu.ipbeja.pt |

Aplicação de linha de comandos, em Python 3, para registar receitas e
despesas, consultá-las com filtros e ordenações, ver totais e saldos e
controlar o orçamento diário e mensal. Os dados ficam guardados num
ficheiro JSON entre utilizações.

---

## Problema e solução

Muitas pessoas não sabem quanto gastam por mês nem em quê. A aplicação
permite registar cada **movimento** (receita ou despesa) com data, categoria,
descrição e valor, e a partir daí:

- consultar, alterar e remover movimentos (CRUD completo);
- filtrar por tipo, categoria, mês, período, intervalo de valores ou texto
  da descrição, e ordenar por data ou valor;
- ver totais e saldo (geral e de um mês), totais por categoria, o gasto de
  um dia e se o orçamento mensal foi ultrapassado.

---

## Instalação

Requisitos: **Python 3.10 ou superior** (desenvolvido e testado com 3.11).

```bash
git clone https://github.com/Fsoudo/Projecto-LP-26-27---Gest-o-de-Despesas-Pessoais-.git
cd Projecto-LP-26-27---Gest-o-de-Despesas-Pessoais-/codigo
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt
```

## Dependências

| Biblioteca | Uso | Origem |
|---|---|---|
| `json`, `os`, `uuid`, `datetime` | Persistência, IDs únicos e datas | Biblioteca-padrão do Python |
| `pytest` | Testes automatizados (só para desenvolvimento) | `requirements.txt` |

A aplicação em si não usa bibliotecas externas.

---

## Execução

Todos os comandos correm dentro da pasta `codigo/`:

```bash
python main.py
```

Ao arrancar, a aplicação carrega os movimentos guardados em
`dados/movimentos.json` (se o ficheiro ainda não existir, começa vazia) e
mostra o menu principal:

```text
  === Gestão de Despesas Pessoais ===
  1. Adicionar movimento
  2. Listar movimentos
  3. Pesquisar/Filtrar
  4. Ordenar
  5. Atualizar movimento
  6. Remover movimento
  7. Resumo e totais
  8. Totais por categoria
  9. Gasto de um dia
  10. Verificar orçamento
  11. Ver movimentos (tuplos)
  12. Sair
Escolha uma opção:
```

Escolhe-se uma opção pelo número. Os dados são gravados em
`dados/movimentos.json` ao escolher **Sair** e também quando o programa é
interrompido com Ctrl+C.

Regras de introdução de dados:

| Dado | Formato | Exemplo |
|---|---|---|
| Data | `AAAA-MM-DD` (vazio = hoje); `2026-12-7` é aceite e guardado como `2026-12-07` | `2026-10-02` |
| Mês | `AAAA-MM` | `2026-10` |
| Valor | número positivo, com `.` ou `,` | `42,35` |
| Tipo e categoria | número da opção na lista | `2` |

As categorias dependem do tipo:

- **Receita:** salario, bolsa, presente, vendas, outros
- **Despesa:** alimentacao, transporte, lazer, habitacao, saude, educacao, outros

Se um dado for inválido, a aplicação explica o erro e volta a perguntar.

---

## Exemplos de Utilização

### Adicionar uma despesa

```text
Escolha uma opção: 1
Data (AAAA-MM-DD, vazio = hoje): 2026-10-02
Tipo:
  1. receita
  2. despesa
Escolha uma opção: 2
Categoria:
  1. alimentacao
  2. transporte
  ...
Escolha uma opção: 1
Descrição: Supermercado
Valor (€): 42,35
  Movimento adicionado com sucesso (id=706a78a1-79dd-4a36-8c8c-7ee8819a3990).
```

### Listar os movimentos

```text
Escolha uma opção: 2
    # | Data       | Tipo    | Categoria   | Descrição            |      Valor
  ------------------------------------------------------------------------------
    1 | 2026-10-01 | receita | bolsa       | Bolsa                | +  350.00 €
    2 | 2026-10-02 | despesa | alimentacao | Supermercado         | -   42.35 €
    3 | 2026-10-02 | despesa | transporte  | Passe                | -   25.00 €
```

### Filtrar por descrição

A pesquisa não distingue maiúsculas de minúsculas e encontra texto em
qualquer parte da descrição:

```text
Escolha uma opção: 3
Filtrar por:
  ...
  6. Descrição
Escolha uma opção: 6
Texto a procurar: super
    # | Data       | Tipo    | Categoria   | Descrição            |      Valor
  ------------------------------------------------------------------------------
    1 | 2026-10-02 | despesa | alimentacao | Supermercado         | -   42.35 €
```

Também é possível filtrar por tipo, categoria, mês, período entre duas datas
e intervalo de valores, e ordenar por data ou valor (crescente ou
decrescente).

### Resumo do mês

```text
Escolha uma opção: 7
  Receitas:     350.00 €
  Despesas:      67.35 €
  Saldo:        282.65 €
Mês (AAAA-MM): 2026-10
  2026-10: Receitas=350.00 €, Despesas=67.35 €, Saldo=282.65 €
```

### Verificar o orçamento do mês

```text
Escolha uma opção: 10
Mês (AAAA-MM): 2026-10
Orçamento do mês (€): 100
  Gasto: 67.35 € (67.3% do orçamento)
  Ainda pode gastar 32.65 €
```

### Remover um movimento

A aplicação mostra a lista, pede o número da linha e confirma antes de
remover:

```text
Escolha uma opção: 6
    # | Data       | Tipo    | Categoria   | Descrição            |      Valor
  ...
Escolha o número (#) do movimento: 3
Remover 'Passe'?
  1. Sim
  2. Não
Escolha uma opção: 1
  Movimento removido.
```

---

## Organização dos módulos

```text
codigo/
├── main.py                  # Ponto de entrada: cria a CLI e inicia o menu
├── requirements.txt         # Dependências (pytest)
├── CHANGELOG.md             # Registo de alterações
├── models/
│   ├── movimento.py         # Classe Movimento: validação, propriedades, conversões dict/tuplo
│   ├── carteira.py          # Classe Carteira: coleção de movimentos e CRUD
│   └── exceptions.py        # GestorDespesasError e exceções específicas
├── services/
│   └── finance_service.py   # Filtros (filter), ordenação (sorted), totais, orçamento, exportação (map)
├── storage/
│   └── data_manager.py      # Gravar e carregar a carteira em JSON
├── ui/
│   └── cli.py               # Classe CLI: menus, pedidos de dados e tabelas
├── tests/                   # Testes automatizados (pytest)
└── dados/movimentos.json    # Criado automaticamente (não versionado)
```

Cada camada só depende das camadas abaixo: `ui` → `services` / `storage` →
`models`. A lógica de negócio não faz `input()` nem `print()`, por isso pode
ser testada sem a interface.

**Principais decisões:**
- `Movimento` valida tudo no construtor e só tem propriedades de leitura.
  Atualizar um movimento cria um objeto novo com o mesmo id, que passa pelas
  mesmas validações.
- Os ids são gerados com `uuid4`, para nunca se repetirem, mesmo depois de
  remover movimentos.
- As datas são guardadas como texto `AAAA-MM-DD` normalizado, o que permite
  filtrar e ordenar comparando texto.
- A persistência é em JSON, porque representa diretamente uma lista de
  dicionários.

---

## Testes

```bash
cd codigo
pytest -v
```

São 53 testes:

| Ficheiro | Testes | O que cobrem |
|---|---|---|
| `tests/test_movimentos.py` | 27 | Validações, normalização de datas, conversões e CRUD da `Carteira` |
| `tests/test_service.py` | 20 | Filtros, ordenação, totais, resumo mensal, orçamento e exportação |
| `tests/test_storage.py` | 6 | Gravar e carregar, pasta inexistente, JSON corrompido, movimentos inválidos |

---

## Limitações conhecidas

- Os dados só são gravados ao sair (ou com Ctrl+C). Se o processo for
  terminado à força, as alterações dessa sessão perdem-se.
- Se o ficheiro JSON estiver corrompido, a aplicação começa vazia e, ao
  sair, escreve por cima desse ficheiro.
- O caminho `dados/movimentos.json` é relativo à pasta onde o programa é
  executado, por isso tem de ser corrido dentro de `codigo/`.
- Ao atualizar um movimento, só se pode alterar a descrição, o valor ou a
  data (não o tipo nem a categoria).
- Os valores usam `float` arredondado a cêntimos, e não `Decimal`.
- Só existe um utilizador e uma moeda (€).
- A interface (`ui/cli.py`) não tem testes automatizados.
