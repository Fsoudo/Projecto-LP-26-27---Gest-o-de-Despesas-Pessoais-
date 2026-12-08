"""Lógica de negócio: filtros, ordenação, cálculos e exportação.

As funções recebem uma lista de movimentos (ou a Carteira, que também se
pode percorrer com for) e devolvem um resultado novo, sem alterar o
original.
"""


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
