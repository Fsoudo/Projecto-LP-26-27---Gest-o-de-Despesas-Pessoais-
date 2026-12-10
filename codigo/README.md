# Gestão de Despesas Pessoais

**Grupo 4 | Linguagens de Programação 2026/2027 | IPBeja**
Francisco Soudo · João Soares

Aplicação de linha de comandos, em Python 3, para registar receitas e
despesas, consultá-las com filtros e ordenações, ver totais e saldos e
controlar o orçamento diário e mensal. Os dados ficam guardados num
ficheiro JSON entre utilizações.

---

## Instalação

> *A preencher pelo membro A.*

## Dependências

> *A preencher pelo membro A.*

## Testes

> *A preencher pelo membro A.*

---

## Execução

Todos os comandos correm dentro da pasta `codigo/`:

```bash
cd codigo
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
`dados/movimentos.json` ao escolher **Sair**; se o programa for fechado de
outra forma (por exemplo, com Ctrl+C), as alterações dessa sessão perdem-se.

Regras de introdução de dados:

| Dado | Formato | Exemplo |
|---|---|---|
| Data | `AAAA-MM-DD` (vazio = hoje) | `2026-10-02` |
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
