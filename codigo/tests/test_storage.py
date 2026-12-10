"""Testes da persistência em JSON."""

import json

from models import Carteira, Movimento
from storage import carregar_dados, salvar_dados


def _carteira_exemplo():
    return Carteira([
        Movimento("2026-10-01", "receita", "bolsa", "Bolsa", 350),
        Movimento("2026-10-02", "despesa", "alimentacao", "Supermercado",
                  42.35),
    ])


def test_guardar_e_carregar(tmp_path):
    caminho = tmp_path / "movimentos.json"
    original = _carteira_exemplo()
    salvar_dados(original, str(caminho))
    carregada = carregar_dados(str(caminho))
    assert carregada.listar_movimentos() == original.listar_movimentos()


def test_cria_pasta_se_nao_existir(tmp_path):
    caminho = tmp_path / "nova" / "pasta" / "dados.json"
    salvar_dados(_carteira_exemplo(), str(caminho))
    assert caminho.exists()


def test_ficheiro_inexistente(tmp_path):
    carteira = carregar_dados(str(tmp_path / "nao_existe.json"))
    assert len(carteira) == 0


def test_json_corrompido(tmp_path):
    caminho = tmp_path / "corrompido.json"
    caminho.write_text("{isto não é json", encoding="utf-8")
    assert len(carregar_dados(str(caminho))) == 0


def test_json_que_nao_e_lista(tmp_path):
    caminho = tmp_path / "objeto.json"
    caminho.write_text('{"a": 1}', encoding="utf-8")
    assert len(carregar_dados(str(caminho))) == 0


def test_movimentos_invalidos_sao_ignorados(tmp_path):
    caminho = tmp_path / "misto.json"
    dados = [
        {"id": "1", "data": "2026-10-01", "tipo": "receita",
         "categoria": "bolsa", "descricao": "Bolsa", "valor": 350},
        {"id": "2", "data": "2026-02-30", "tipo": "despesa",
         "categoria": "lazer", "descricao": "Data errada", "valor": 5},
        {"id": "3", "tipo": "despesa"},
        "lixo",
    ]
    caminho.write_text(json.dumps(dados), encoding="utf-8")
    carteira = carregar_dados(str(caminho))
    assert len(carteira) == 1
    assert carteira[0].id == "1"
