"""Pacote storage: persistência em JSON."""

from storage.data_manager import FICHEIRO_PADRAO, carregar_dados, salvar_dados

__all__ = ["salvar_dados", "carregar_dados", "FICHEIRO_PADRAO"]
