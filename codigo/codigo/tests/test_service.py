"""Testes da lógica de negócio (services/finance_service.py)."""

import pytest

from models import Movimento
import services.finance_service as servico


@pytest.fixture
def movimentos():
    """Os 4 movimentos de exemplo (os mesmos de casos_de_teste.txt)."""
    return [
        Movimento("2026-10-01", "receita", "bolsa", "Bolsa", 350, id="1"),
        Movimento("2026-10-02", "despesa", "alimentacao", "Supermercado",
                  42.35, id="2"),
        Movimento("2026-10-02", "despesa", "transporte", "Passe", 25,
                  id="3"),
        Movimento("2026-09-20", "despesa", "alimentacao", "Cantina", 10,
                  id="4"),
    ]


# ------------------------------------------------------------------ Filtros
def test_filtrar_por_tipo(movimentos):
    despesas = servico.filtrar_por_tipo(movimentos, "despesa")
    assert [m.id for m in despesas] == ["2", "3", "4"]


def test_filtrar_por_periodo(movimentos):
    resultado = servico.filtrar_por_periodo(movimentos, "2026-10-02",
                                            "2026-10-31")
    assert [m.id for m in resultado] == ["2", "3"]


def test_periodo_e_ordenacao_com_dias_de_um_digito():
    """Regressão: '2026-12-7' tem de ficar antes de '2026-12-10'."""
    dia_7 = Movimento("2026-12-7", "despesa", "lazer", "A", 1, id="a")
    dia_10 = Movimento("2026-12-10", "despesa", "lazer", "B", 1, id="b")
    movs = [dia_10, dia_7]
    periodo = servico.filtrar_por_periodo(movs, "2026-12-01", "2026-12-31")
    assert {m.id for m in periodo} == {"a", "b"}
    assert [m.id for m in servico.ordenar_por_data(movs)] == ["a", "b"]


def test_filtrar_por_categoria(movimentos):
    resultado = servico.filtrar_por_categoria(movimentos, "alimentacao")
    assert [m.id for m in resultado] == ["2", "4"]


def test_filtrar_por_mes(movimentos):
    resultado = servico.filtrar_por_mes(movimentos, 2026, 10)
    assert [m.id for m in resultado] == ["1", "2", "3"]


def test_filtrar_por_intervalo_valores(movimentos):
    resultado = servico.filtrar_por_intervalo_valores(movimentos, 20, 50)
    assert [m.id for m in resultado] == ["2", "3"]


def test_pesquisar_descricao_ignorar_maiusculas(movimentos):
    resultado = servico.pesquisar_descricao(movimentos, "SUPER")
    assert [m.id for m in resultado] == ["2"]


def test_ordenar_por_data(movimentos):
    resultado = servico.ordenar_por_data(movimentos)
    assert [m.id for m in resultado] == ["4", "1", "2", "3"]


def test_ordenar_por_valor_decrescente(movimentos):
    resultado = servico.ordenar_por_valor(movimentos, decrescente=True)
    assert [m.id for m in resultado] == ["1", "2", "3", "4"]


def test_ordenar_por_valor_descendente(movimentos):
    resultado = servico.ordenar_por_valor(movimentos, decrescente=True)
    assert [m.valor for m in resultado] == [350, 42.35, 25, 10]


def test_nao_alterar_lista_original(movimentos):
    """As funções não devem alterar a lista original."""
    servico.ordenar_por_valor(movimentos)
    assert [m.id for m in movimentos] == ["1", "2", "3", "4"]


# ------------------------------------------------------------------ Cálculos
def test_calcular_totais(movimentos):
    assert servico.calcular_totais(movimentos) == (350.0, 77.35, 272.65)


def test_calcular_totais_lista_vazia():
    assert servico.calcular_totais([]) == (0.0, 0.0, 0.0)


def test_calcular_saldo(movimentos):
    assert servico.calcular_saldo(movimentos) == 272.65


def test_total_por_categoria(movimentos):
    totais = servico.total_por_categoria(movimentos, tipo="despesa")
    assert totais == {"alimentacao": 52.35, "transporte": 25.0}


def test_resumo_mensal(movimentos):
    resumo = servico.resumo_mensal(movimentos, 2026, 10)
    assert resumo == {"receitas": 350.0, "despesas": 67.35, "saldo": 282.65}


def test_total_do_dia(movimentos):
    assert servico.total_do_dia(movimentos, "2026-10-02") == 67.35


def test_verificar_orcamento(movimentos):
    assert servico.verificar_orcamento(movimentos, 2026, 10, 100) == (
        67.35, 32.65, 67.3, False)
    assert servico.verificar_orcamento(movimentos, 2026, 10, 50) == (
        67.35, -17.35, 134.7, True)


# ---------------------------------------------------------------- Exportação

def test_exportar_para_lista_dicts(movimentos):
    dicts = servico.exportar_para_lista_dicts(movimentos)
    assert len(dicts) == 4
    assert dicts[0] == {"id": "1", "data": "2026-10-01", "tipo": "receita",
                        "categoria": "bolsa", "descricao": "Bolsa",
                        "valor": 350}


def test_exportar_para_lista_tuplos(movimentos):
    tuplos = servico.exportar_para_lista_tuplos(movimentos)
    assert len(tuplos) == 4
    assert tuplos[0] == ("1", "2026-10-01", "receita", "bolsa", "Bolsa",
                         350)
