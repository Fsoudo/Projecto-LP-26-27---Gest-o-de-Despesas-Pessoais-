"""Classe Movimento: uma receita ou despesa."""

import uuid
from datetime import datetime

from models.exceptions import (
    CategoriaInvalidaError,
    DataInvalidaError,
    TipoInvalidoError,
    ValorInvalidoError,
)

RECEITA = "receita"
DESPESA = "despesa"
TIPOS = (RECEITA, DESPESA)

CATEGORIAS = {
    RECEITA: ("salario", "bolsa", "presente", "vendas", "outros"),
    DESPESA: ("alimentacao", "transporte", "lazer", "habitacao",
              "saude", "educacao", "outros"),
}

FORMATO_DATA = "%Y-%m-%d"
CAMPOS = ("id", "data", "tipo", "categoria", "descricao", "valor")


class Movimento:
    """Representa um movimento financeiro (receita ou despesa).

    Todos os dados são validados no construtor; se algum for inválido
    é lançada a exceção personalizada correspondente.
    """

    def __init__(self, data, tipo, categoria, descricao, valor, id=None):
        self._data = self._validar_data(data)
        self._tipo = self._validar_tipo(tipo)
        self._categoria = self._validar_categoria(self._tipo, categoria)
        self._descricao = self._validar_descricao(descricao)
        self._valor = self._validar_valor(valor)
        self._id = id if id else str(uuid.uuid4())

    # ------------------------------------------------------------------
    # Validações (métodos estáticos: não dependem do objeto)
    # ------------------------------------------------------------------
    @staticmethod
    def _validar_data(data):
        """Devolve a data normalizada (str AAAA-MM-DD) se for válida.

        A data é sempre reescrita com zeros à esquerda ('2026-12-7' passa a
        '2026-12-07'), porque os filtros e a ordenação comparam as datas
        como texto e só funcionam com um formato de tamanho fixo.
        """
        data = str(data).strip()
        try:
            data_convertida = datetime.strptime(data, FORMATO_DATA)
        except ValueError:
            raise DataInvalidaError(
                f"Data inválida: '{data}' (use AAAA-MM-DD).")
        return data_convertida.strftime(FORMATO_DATA)

    @staticmethod
    def _validar_tipo(tipo):
        """Devolve o tipo normalizado se for 'receita' ou 'despesa'."""
        tipo = str(tipo).strip().lower()
        if tipo not in TIPOS:
            raise TipoInvalidoError(
                f"Tipo inválido: '{tipo}' (use receita ou despesa).")
        return tipo

    @staticmethod
    def _validar_categoria(tipo, categoria):
        """Devolve a categoria se pertencer às categorias do tipo."""
        categoria = str(categoria).strip().lower()
        if categoria not in CATEGORIAS[tipo]:
            raise CategoriaInvalidaError(
                f"Categoria '{categoria}' inválida para {tipo}. "
                f"Opções: {', '.join(CATEGORIAS[tipo])}.")
        return categoria

    @staticmethod
    def _validar_descricao(descricao):
        """A descrição não pode ser vazia."""
        descricao = str(descricao).strip()
        if not descricao:
            raise ValueError("A descrição não pode ser vazia.")
        return descricao

    @staticmethod
    def _validar_valor(valor):
        """Aceita número ou texto ('12,50'); tem de ser > 0."""
        try:
            if isinstance(valor, str):
                valor = valor.strip().replace(",", ".")
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValorInvalidoError(f"Valor inválido: '{valor}'.")
        if valor <= 0:
            raise ValorInvalidoError("O valor tem de ser positivo.")
        return round(valor, 2)

    # ------------------------------------------------------------------
    # Propriedades (só leitura -> encapsulamento)
    # ------------------------------------------------------------------
    @property
    def id(self):
        return self._id

    @property
    def data(self):
        return self._data

    @property
    def tipo(self):
        return self._tipo

    @property
    def categoria(self):
        return self._categoria

    @property
    def descricao(self):
        return self._descricao

    @property
    def valor(self):
        return self._valor

    @property
    def valor_com_sinal(self):
        """Valor positivo para receitas e negativo para despesas."""
        return self._valor if self._tipo == RECEITA else -self._valor

    # ------------------------------------------------------------------
    # Conversões
    # ------------------------------------------------------------------
    def to_dict(self):
        """Converte o movimento num dicionário (usado no JSON)."""
        return {
            "id": self._id,
            "data": self._data,
            "tipo": self._tipo,
            "categoria": self._categoria,
            "descricao": self._descricao,
            "valor": self._valor,
        }

    @classmethod
    def from_dict(cls, dados):
        """Cria um Movimento a partir de um dicionário."""
        try:
            return cls(
                data=dados["data"],
                tipo=dados["tipo"],
                categoria=dados["categoria"],
                descricao=dados["descricao"],
                valor=dados["valor"],
                id=dados.get("id"),
            )
        except (KeyError, TypeError, AttributeError) as erro:
            raise ValueError(f"Dicionário de movimento inválido: {erro}")

    def to_tuple(self):
        """Converte num tuplo (id, data, tipo, categoria, descricao, valor)."""
        return (self._id, self._data, self._tipo, self._categoria,
                self._descricao, self._valor)

    @classmethod
    def from_tuple(cls, tuplo):
        """Cria um Movimento a partir de um tuplo com 6 campos."""
        if len(tuplo) != len(CAMPOS):
            raise ValueError("O tuplo tem de ter 6 campos.")
        id_, data, tipo, categoria, descricao, valor = tuplo
        return cls(data, tipo, categoria, descricao, valor, id=id_)

    # ------------------------------------------------------------------
    # Métodos especiais
    # ------------------------------------------------------------------
    def __eq__(self, outro):
        if not isinstance(outro, Movimento):
            return NotImplemented
        return self.to_tuple() == outro.to_tuple()

    def __str__(self):
        sinal = "+" if self._tipo == RECEITA else "-"
        return (f"{self._data} | {self._tipo:<7} | {self._categoria:<11} | "
                f"{self._descricao:<20} | {sinal}{self._valor:.2f} €")

    def __repr__(self):
        return (f"Movimento(data={self._data!r}, tipo={self._tipo!r}, "
                f"categoria={self._categoria!r}, "
                f"descricao={self._descricao!r}, valor={self._valor!r}, "
                f"id={self._id!r})")
