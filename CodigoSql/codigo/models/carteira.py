"""Classe Carteira: coleção de movimentos com operações CRUD."""

from models.exceptions import MovimentoNaoEncontradoError
from models.movimento import Movimento

class Carteira:
    """Guarda a lista de movimentos do utilizador."""

    def __init__(self, movimentos=None):
        self._movimentos = []
        for movimento in movimentos or []:
            self.adicionar_movimento(movimento)

    # ------------------------------------------------------------------
    # CRUD
    # ------------------------------------------------------------------
    def adicionar_movimento(self, movimento):
        """Acrescenta um movimento e devolve-o."""
        if not isinstance(movimento, Movimento):
            raise TypeError("Só é possível adicionar objetos Movimento.")
        self._movimentos.append(movimento)
        return movimento

    def listar_movimentos(self):
        """Devolve uma cópia da lista (protege a lista interna)."""
        return list(self._movimentos)

    def obter_por_id(self, id_movimento):
        """Devolve o movimento com o id indicado."""
        for movimento in self._movimentos:
            if movimento.id == id_movimento:
                return movimento
        raise MovimentoNaoEncontradoError(
            f"Não existe nenhum movimento com id '{id_movimento}'.")

    def remover_movimento(self, id_movimento):
        """Remove e devolve o movimento com o id indicado."""
        movimento = self.obter_por_id(id_movimento)
        self._movimentos.remove(movimento)
        return movimento

    def atualizar_movimento(self, id_movimento, **novos_dados):
        """Altera os campos indicados e devolve o movimento atualizado.

        Exemplo: carteira.atualizar_movimento(id, valor=50, descricao="X")
        É criado um novo Movimento com o mesmo id, por isso os novos
        dados passam pela mesma validação do construtor.
        """
        antigo = self.obter_por_id(id_movimento)
        dados = antigo.to_dict()
        for campo, valor in novos_dados.items():
            if campo == "id" or campo not in dados:
                raise ValueError(f"O campo '{campo}' não pode ser alterado.")
            dados[campo] = valor
        novo = Movimento.from_dict(dados)
        indice = self._movimentos.index(antigo)
        self._movimentos[indice] = novo
        return novo

 # ------------------------------------------------------------------
 # Utilitários
 # ------------------------------------------------------------------
    def como_tuplos(self):
        """Devolve todos os movimentos como lista de tuplos."""
        return [movimento.to_tuple() for movimento in self._movimentos]

    def limpar(self):
        """Remove todos os movimentos."""
        self._movimentos.clear()

    def __len__(self):
        return len(self._movimentos)

    def __iter__(self):
        return iter(self._movimentos)

    def __getitem__(self, indice):
        return self._movimentos[indice]
