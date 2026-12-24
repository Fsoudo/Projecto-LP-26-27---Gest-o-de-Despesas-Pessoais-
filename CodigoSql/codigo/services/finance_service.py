"""Lógica de negócio: filtros, ordenação, cálculos e exportação.

As funções recebem uma lista de movimentos (ou a Carteira, que também se
pode percorrer com for) e devolvem um resultado novo, sem alterar o
original.
"""

from models import DESPESA, RECEITA


# =====================================================================
# Filtros — filter() + lambda
# =====================================================================
def filtrar_por_tipo(movimentos, tipo):
    """Devolve só os movimentos do tipo indicado ('receita' ou 'despesa')."""
    return list(filter(lambda m: m.tipo == tipo, movimentos))


def filtrar_por_categoria(movimentos, categoria):
    """Devolve só os movimentos da categoria indicada."""
    return list(filter(lambda m: m.categoria == categoria, movimentos))


def filtrar_por_mes(movimentos, ano, mes):
    """Devolve os movimentos de um mês (ex.: ano=2026, mes=10)."""
    prefixo = f"{ano:04d}-{mes:02d}-"
    return list(filter(lambda m: m.data.startswith(prefixo), movimentos))


def filtrar_por_intervalo_valores(movimentos, minimo, maximo):
    """Devolve os movimentos com minimo <= valor <= maximo."""
    return list(filter(lambda m: minimo <= m.valor <= maximo, movimentos))


def pesquisar_descricao(movimentos, texto):
    """Devolve os movimentos com o texto na descrição (ignora maiúsculas)."""
    texto = texto.lower()
    return list(filter(lambda m: texto in m.descricao.lower(), movimentos))


def filtrar_por_periodo(movimentos, data_inicio, data_fim):
    """Devolve os movimentos entre duas datas, em AAAA-MM-DD."""
    return list(filter(lambda m: data_inicio <= m.data <= data_fim,
                       movimentos))

# ======================================================================
# Ordenação — sorted() + lambda
# ======================================================================


def ordenar_por_data(movimentos, decrescente=False):
    """Devolve os movimentos ordenados por data (mais antigos primeiro)."""
    return sorted(movimentos, key=lambda m: m.data, reverse=decrescente)


def ordenar_por_valor(movimentos, decrescente=False):
    """Devolve os movimentos ordenados por valor (mais baixos primeiro)."""
    return sorted(movimentos, key=lambda m: m.valor, reverse=decrescente)


# ======================================================================
# Cálculos
# ======================================================================


def calcular_totais(movimentos):
    """Devolve um tuplo (receitas, despesas, saldo), arredondado a cêntimos."""
    receitas = sum(m.valor for m in movimentos if m.tipo == RECEITA)
    despesas = sum(m.valor for m in movimentos if m.tipo == DESPESA)
    saldo = receitas - despesas
    return (round(receitas, 2), round(despesas, 2), round(saldo, 2))


def calcular_saldo(movimentos):
    """Devolve o saldo (receitas - despesas), arredondado a cêntimos."""
    return round(sum(m.valor_com_sinal for m in movimentos), 2)


def total_por_categoria(movimentos, tipo=DESPESA):
    """Devolve um dicionário {categoria: total} para o tipo indicado."""
    totais = {}
    for m in filtrar_por_tipo(movimentos, tipo):
        totais[m.categoria] = round(totais.get(m.categoria, 0) + m.valor, 2)
    return totais


def resumo_mensal(movimentos, ano, mes):
    """Devolve as receitas, as despesas e o saldo de um mês."""
    receitas, despesas, saldo = calcular_totais(
        filtrar_por_mes(movimentos, ano, mes))
    return {"receitas": receitas, "despesas": despesas, "saldo": saldo}


def total_do_dia(movimentos, data):
    """Devolve o total gasto (só despesas) num dia, em AAAA-MM-DD."""
    do_dia = filtrar_por_periodo(movimentos, data, data)
    return round(sum(m.valor for m in filtrar_por_tipo(do_dia, DESPESA)), 2)


def verificar_orcamento(movimentos, ano, mes, limite):
    """Compara as despesas de um mês com um limite (tem de ser > 0)

    Devolve o tuplo(gasto, restante, percentagem, excedido)
    """
    gasto = resumo_mensal(movimentos, ano, mes)["despesas"]
    restante = round(limite - gasto, 2)
    percentagem = round(gasto / limite * 100, 1)
    return (gasto, restante, percentagem, gasto > limite)


def exportar_para_lista_dicts(movimentos):
    """Converte os movimentos numa lista de dicionários (to_dict)."""
    return list(map(lambda m: m.to_dict(), movimentos))


def exportar_para_lista_tuplos(movimentos):
    """Converte os movimentos numa lista de tuplos (to_tuple)."""
    return list(map(lambda m: m.to_tuple(), movimentos))
