"""Interface de linha de comandos (CLI)."""

from datetime import datetime

import services.finance_service as servico
from models import (CATEGORIAS, DESPESA, RECEITA, TIPOS, GestorDespesasError,
                    Movimento)
from storage import FICHEIRO_PADRAO, carregar_dados, salvar_dados


# =====================================================================
# Classe CLI (menus e ciclo principal)
# =====================================================================
class CLI:
    """Menu principal da aplicação de gestão de despesas pessoais."""

    def __init__(self, caminho=FICHEIRO_PADRAO):
        """Carrega os movimentos e prepara as opções do menu."""
        self.caminho = caminho
        self.carteira = _carregar_dados(caminho)
        self.acoes = {
            "Adicionar movimento": self.adicionar_movimento,
            "Listar movimentos": self.listar_movimentos,
        }

    # ------------------------------------------------------------------
    # Ciclo principal do menu
    # ------------------------------------------------------------------
    def iniciar(self):
        """Mostra o menu em ciclo até o utilizador sair."""
        while True:
            opcao = self._mostrar_menu_principal()
            if opcao == "Sair":
                _guardar_dados(self.carteira, self.caminho)
                print("  Até à próxima!")
                return
            try:
                self.acoes[opcao]()
            except (GestorDespesasError, ValueError) as erro:
                print(f"  ! {erro}")

    def _mostrar_menu_principal(self):
        """Mostra o menu e devolve a ação escolhida"""
        print("\n  === Gestão de Despesas Pessoais ===")
        return _pedir_opcao("Escolha uma opção: ", list(self.acoes) + ["Sair"])

    # ------------------------------------------------------------------
    # Adicionar e listar
    # ------------------------------------------------------------------

    def adicionar_movimento(self):
        """Pede os dados de um movimento e adiciona à carteira."""
        data = _pedir_data("Data (AAAA-MM-DD, vazio = hoje): ", True)
        print("Tipo:")
        tipo = _pedir_opcao("Escolha uma opção: ", TIPOS)
        print("Categoria:")
        categoria = _pedir_opcao("Escolha uma opção: ", CATEGORIAS[tipo])
        descricao = _pedir_texto("Descrição: ")
        valor = _pedir_float("Valor (€): ")
        movimento = Movimento(data, tipo, categoria, descricao, valor)
        self.carteira.adicionar_movimento(movimento)
        print(f"  Movimento adicionado com sucesso (id={movimento.id}).")

    def listar_movimentos(self):
        """Mostra todos os movimentos numa tabela"""
        _imprimir_tabela(self.carteira.listar_movimentos())


# =====================================================================
# Funções auxiliares de input/output
# =====================================================================
def _pedir_texto(mensagem, obrigatorio=True):
    """Pede texto; repete enquanto vier vazio (se obrigatório)."""
    while True:
        texto = input(mensagem).strip()
        if texto or not obrigatorio:
            return texto
        print("  ! Este campo não pode ficar vazio.")


def _pedir_float(mensagem, positivo=True):
    """Pede um número (aceita '12,50' ou '12.50')."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("  ! Introduza um número válido.")
            continue
        if positivo and valor <= 0:
            print("  ! O valor tem de ser positivo.")
            continue
        return round(valor, 2)


def _pedir_data(mensagem, permitir_vazio=False):
    """Pede uma data AAAA-MM-DD; vazio = hoje (se permitido)."""
    while True:
        texto = input(mensagem).strip()
        if not texto and permitir_vazio:
            return datetime.today().strftime("%Y-%m-%d")
        try:
            datetime.strptime(texto, "%Y-%m-%d")
            return texto
        except ValueError:
            print("  ! Data inválida (use AAAA-MM-DD).")


def _pedir_opcao(mensagem, opcoes):
    """Mostra opções numeradas e devolve a escolhida."""
    for numero, opcao in enumerate(opcoes, start=1):
        print(f"  {numero}. {opcao}")
    while True:
        texto = input(mensagem).strip()
        if texto.isdigit() and 1 <= int(texto) <= len(opcoes):
            return opcoes[int(texto) - 1]
        print(f"  ! Escolha um número entre 1 e {len(opcoes)}.")


def _imprimir_tabela(movimentos):
    """Imprime uma lista de movimentos em forma de tabela."""
    if not movimentos:
        print("  (sem movimentos)")
        return
    print(f"  {'#':>3} | {'Data':<10} | {'Tipo':<7} | {'Categoria':<11} | "
          f"{'Descrição':<20} | {'Valor':>10}")
    print("  " + "-" * 78)
    for numero, m in enumerate(movimentos, start=1):
        sinal = "+" if m.tipo == "receita" else "-"
        print(f"  {numero:>3} | {m.data:<10} | {m.tipo:<7} | "
              f"{m.categoria:<11} | {m.descricao[:20]:<20} | "
              f"{sinal}{m.valor:>8.2f} €")


def _carregar_dados(caminho=FICHEIRO_PADRAO):
    """Carrega a carteira e informa o utilizador."""
    carteira = carregar_dados(caminho)
    print(f"  {len(carteira)} movimento(s) carregado(s).")
    return carteira


def _guardar_dados(carteira, caminho=FICHEIRO_PADRAO):
    """Guarda a carteira; devolve True se correu bem."""
    try:
        salvar_dados(carteira, caminho)
    except IOError as erro:
        print(f"  ! {erro}")
        return False
    print("  Dados guardados com sucesso.")
    return True
