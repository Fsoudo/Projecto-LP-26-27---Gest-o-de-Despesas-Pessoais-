"""Leitura e escrita dos movimentos num ficheiro JSON."""

import json
import os

from models import Carteira, GestorDespesasError, Movimento

FICHEIRO_PADRAO = os.path.join("dados", "movimentos.json")


def salvar_dados(carteira, caminho=FICHEIRO_PADRAO):
    """Guarda todos os movimentos da carteira no ficheiro JSON."""
    pasta = os.path.dirname(caminho)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    dados = [movimento.to_dict() for movimento in carteira]
    try:
        with open(caminho, "w", encoding="utf-8") as ficheiro:
            json.dump(dados, ficheiro, ensure_ascii=False, indent=4)
    except OSError as erro:
        raise IOError(f"Não foi possível guardar os dados: {erro}")


def carregar_dados(caminho=FICHEIRO_PADRAO):
    """Lê o ficheiro JSON e devolve uma Carteira.

    - ficheiro inexistente -> carteira vazia
    - JSON corrompido      -> carteira vazia
    - movimento inválido   -> é ignorado (os restantes são carregados)
    """
    carteira = Carteira()
    if not os.path.exists(caminho):
        return carteira

    try:
        with open(caminho, "r", encoding="utf-8") as ficheiro:
            dados = json.load(ficheiro)
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        return carteira

    if not isinstance(dados, list):
        return carteira

    for item in dados:
        try:
            carteira.adicionar_movimento(Movimento.from_dict(item))
        except (GestorDespesasError, ValueError):
            continue  # movimento inválido: ignora
    return carteira
