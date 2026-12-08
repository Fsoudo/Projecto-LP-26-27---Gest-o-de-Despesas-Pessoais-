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
