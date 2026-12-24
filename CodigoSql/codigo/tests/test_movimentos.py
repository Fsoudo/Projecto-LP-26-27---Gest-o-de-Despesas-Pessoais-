"""Testes das classes Movimento e Carteira."""

import pytest

from models import (
    Carteira,
    CategoriaInvalidaError,
    DataInvalidaError,
    Movimento,
    MovimentoNaoEncontradoError,
    TipoInvalidoError,
    ValorInvalidoError,
)


@pytest.fixture
def carteira():
    """Carteira com os 4 movimentos de exemplo."""
    return Carteira([
        Movimento("2026-10-01", "receita", "bolsa", "Bolsa", 350, id="1"),
        Movimento("2026-10-02", "despesa", "alimentacao", "Supermercado",
                  42.35, id="2"),
        Movimento("2026-10-02", "despesa", "transporte", "Passe", 25,
                  id="3"),
        Movimento("2026-09-20", "despesa", "alimentacao", "Cantina", 10,
                  id="4"),
    ])


# ---------------------------------------------------------------- Movimento
def test_criar_movimento_valido():
    m = Movimento("2026-10-19", "Despesa", "Lazer", " Cinema ", "7,50")
    assert m.tipo == "despesa"
    assert m.categoria == "lazer"
    assert m.descricao == "Cinema"
    assert m.valor == 7.5
    assert m.valor_com_sinal == -7.5
    assert len(m.id) == 36  # uuid4


@pytest.mark.parametrize("data", ["2026-02-30", "19-10-2026", "2026-13-01",
                                  ""])
def test_data_invalida(data):
    with pytest.raises(DataInvalidaError):
        Movimento(data, "despesa", "lazer", "X", 1)


@pytest.mark.parametrize("data, esperado", [
    ("2026-12-7", "2026-12-07"),
    ("2026-1-5", "2026-01-05"),
    (" 2026-10-19 ", "2026-10-19"),
])
def test_data_normalizada(data, esperado):
    """Datas sem zeros à esquerda são guardadas no formato AAAA-MM-DD."""
    assert Movimento(data, "despesa", "lazer", "X", 1).data == esperado


def test_from_dict_normaliza_data():
    """Dados antigos do JSON (ex.: '2026-12-7') são corrigidos ao carregar."""
    m = Movimento.from_dict({"data": "2026-12-7", "tipo": "receita",
                             "categoria": "salario", "descricao": "Ordenado",
                             "valor": 1000})
    assert m.data == "2026-12-07"


def test_tipo_invalido():
    with pytest.raises(TipoInvalidoError):
        Movimento("2026-10-01", "transferencia", "outros", "X", 1)


def test_categoria_invalida_para_tipo():
    with pytest.raises(CategoriaInvalidaError):
        Movimento("2026-10-01", "despesa", "salario", "X", 1)


@pytest.mark.parametrize("valor", [0, -5, "abc", None])
def test_valor_invalido(valor):
    with pytest.raises(ValorInvalidoError):
        Movimento("2026-10-01", "despesa", "lazer", "X", valor)


def test_descricao_vazia():
    with pytest.raises(ValueError):
        Movimento("2026-10-01", "despesa", "lazer", "   ", 1)


def test_conversao_dict_e_tuplo():
    m = Movimento("2026-10-01", "receita", "bolsa", "Bolsa", 350)
    assert Movimento.from_dict(m.to_dict()) == m
    assert Movimento.from_tuple(m.to_tuple()) == m
    assert m.to_tuple()[1:] == ("2026-10-01", "receita", "bolsa", "Bolsa",
                                350.0)


def test_from_dict_incompleto():
    with pytest.raises(ValueError):
        Movimento.from_dict({"data": "2026-10-01"})


def test_str_e_repr():
    m = Movimento("2026-10-01", "despesa", "lazer", "Cinema", 7.5, id="9")
    assert "-7.50 €" in str(m)
    assert repr(m).startswith("Movimento(")


# ----------------------------------------------------------------- Carteira
def test_tamanho_e_iteracao(carteira):
    assert len(carteira) == 4
    assert [m.id for m in carteira] == ["1", "2", "3", "4"]
    assert carteira[0].descricao == "Bolsa"


def test_adicionar_tipo_errado(carteira):
    with pytest.raises(TypeError):
        carteira.adicionar_movimento("não sou um movimento")


def test_listar_devolve_copia(carteira):
    lista = carteira.listar_movimentos()
    lista.clear()
    assert len(carteira) == 4


def test_obter_por_id(carteira):
    assert carteira.obter_por_id("2").descricao == "Supermercado"
    with pytest.raises(MovimentoNaoEncontradoError):
        carteira.obter_por_id("99")


def test_remover(carteira):
    removido = carteira.remover_movimento("3")
    assert removido.id == "3"
    assert len(carteira) == 3
    with pytest.raises(MovimentoNaoEncontradoError):
        carteira.remover_movimento("3")


def test_atualizar(carteira):
    novo = carteira.atualizar_movimento("2", valor=50)
    assert novo.valor == 50
    assert carteira.obter_por_id("2").valor == 50
    assert carteira[1] is novo  # mantém a posição


def test_atualizar_invalido_nao_altera(carteira):
    with pytest.raises(CategoriaInvalidaError):
        carteira.atualizar_movimento("2", categoria="salario")
    assert carteira.obter_por_id("2").categoria == "alimentacao"
    with pytest.raises(ValueError):
        carteira.atualizar_movimento("2", id="novo")
    with pytest.raises(MovimentoNaoEncontradoError):
        carteira.atualizar_movimento("99", valor=1)


def test_como_tuplos_e_limpar(carteira):
    tuplos = carteira.como_tuplos()
    assert tuplos[0] == ("1", "2026-10-01", "receita", "bolsa", "Bolsa",
                         350.0)
    carteira.limpar()
    assert len(carteira) == 0
