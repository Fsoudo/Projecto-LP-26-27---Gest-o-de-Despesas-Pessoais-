"""Exceções personalizadas do Gestor de Despesas."""


class GestorDespesasError(Exception):
    """Exceção base de todas as exceções da aplicação."""


class ValorInvalidoError(GestorDespesasError):
    """O valor não é um número positivo."""


class CategoriaInvalidaError(GestorDespesasError):
    """A categoria não existe para o tipo indicado."""


class MovimentoNaoEncontradoError(GestorDespesasError):
    """Não existe nenhum movimento com o id indicado."""


class DataInvalidaError(GestorDespesasError):
    """A data não está no formato AAAA-MM-DD ou não existe."""


class TipoInvalidoError(GestorDespesasError):
    """O tipo não é 'receita' nem 'despesa'."""
