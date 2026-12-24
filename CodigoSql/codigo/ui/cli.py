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
            "Pesquisar/Filtrar": self.menu_filtros,
            "Ordenar": self.menu_ordenacao,
            "Atualizar movimento": self.atualizar_movimento,
            "Remover movimento": self.remover_movimento,
            "Resumo e totais": self.mostrar_resumo,
            "Totais por categoria": self.mostrar_totais_categoria,
            "Gasto de um dia": self.mostrar_gasto_do_dia,
            "Verificar orçamento": self.verificar_orcamento,
            "Ver movimentos (tuplos)": self.mostrar_como_tuplos,
        }

    # ------------------------------------------------------------------
    # Ciclo principal do menu
    # ------------------------------------------------------------------
    def iniciar(self):
        """Mostra o menu em ciclo até o utilizador sair."""
        try:
            self._ciclo()
        except (KeyboardInterrupt, EOFError):
            print("\n  Programa interrompido.")
        _guardar_dados(self.carteira, self.caminho)
        print("  Até à próxima!")

    def _ciclo(self):
        """Repete o menu até o utilizador escolher sair."""
        while True:
            opcao = self._mostrar_menu_principal()
            if opcao == "Sair":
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

    # ------------------------------------------------------------------
    # Filtrar e ordenar
    # ------------------------------------------------------------------
    def menu_filtros(self):
        """Pergunta o filtro, aplica-o e mostra o resultado."""
        print("Filtrar por:")
        filtro = _pedir_opcao("Escolha uma opção: ", (
            "Tipo", "Categoria", "Mês", "Período", "Intervalo de valores",
            "Descrição"))
        movs = self.carteira.listar_movimentos()
        if filtro == "Tipo":
            tipo = _pedir_opcao("Escolha uma opção: ", TIPOS)
            resultado = servico.filtrar_por_tipo(movs, tipo)
        elif filtro == "Categoria":
            todas = sorted(set(CATEGORIAS[RECEITA] + CATEGORIAS[DESPESA]))
            categoria = _pedir_opcao("Escolha uma opção: ", todas)
            resultado = servico.filtrar_por_categoria(movs, categoria)
        elif filtro == "Mês":
            ano, mes = self._pedir_mes()
            resultado = servico.filtrar_por_mes(movs, ano, mes)
        elif filtro == "Período":
            inicio = _pedir_data("Data inicial (AAAA-MM-DD): ")
            fim = _pedir_data("Data final (AAAA-MM-DD): ")
            resultado = servico.filtrar_por_periodo(movs, inicio, fim)
        elif filtro == "Intervalo de valores":
            minimo = _pedir_float("Valor mínimo (€): ")
            maximo = _pedir_float("Valor máximo (€): ")
            resultado = servico.filtrar_por_intervalo_valores(
                movs, minimo, maximo)
        else:
            texto = _pedir_texto("Texto a procurar: ")
            resultado = servico.pesquisar_descricao(movs, texto)
        _imprimir_tabela(resultado)

    def menu_ordenacao(self):
        """Ordena os movimentos por data ou por valor e mostra o resultado."""
        print("Ordenar por:")
        criterio = _pedir_opcao("Escolha uma opção: ", ("Data", "Valor"))
        print("Ordem:")
        ordem = _pedir_opcao("Escolha uma opção: ",
                             ("Crescente", "Decrescente"))
        decrescente = (ordem == "Decrescente")
        movs = self.carteira.listar_movimentos()
        if criterio == "Data":
            resultado = servico.ordenar_por_data(movs, decrescente)
        else:
            resultado = servico.ordenar_por_valor(movs, decrescente)
        _imprimir_tabela(resultado)

    # ------------------------------------------------------------------
    # Atualizar e remover
    # ------------------------------------------------------------------
    def atualizar_movimento(self):
        """Altera a descrição, o valor ou a data de um movimento existente."""
        movimento = self._escolher_movimento()
        if movimento is None:
            return
        print("Alterar movimento:")
        campo = _pedir_opcao("Escolha o campo a alterar: ",
                             ("Descrição", "Valor", "Data"))
        if campo == "Descrição":
            novos = {"descricao": _pedir_texto("Nova descrição: ")}
        elif campo == "Valor":
            novos = {"valor": _pedir_float("Novo valor (€): ")}
        else:
            novos = {"data": _pedir_data("Nova data (AAAA-MM-DD): ")}
        self.carteira.atualizar_movimento(movimento.id, **novos)
        print("  Movimento atualizado com sucesso.")

    def remover_movimento(self):
        """Remove um movimento existente."""
        movimento = self._escolher_movimento()
        if movimento is None:
            return
        print(f"Remover '{movimento.descricao}'?")
        if _pedir_opcao("Escolha uma opção: ", ("Sim", "Não")) == "Sim":
            self.carteira.remover_movimento(movimento.id)
            print("  Movimento removido.")
        else:
            print("  Cancelado.")

    # ------------------------------------------------------------------
    # Resumo e totais
    # ------------------------------------------------------------------
    def mostrar_resumo(self):
        """Mostra os totais de sempre e o resumo de um mês específico."""
        receitas, despesas, saldo = servico.calcular_totais(self.carteira)
        print(f" Receitas: {receitas:>10.2f} €")
        print(f" Despesas: {despesas:>10.2f} €")
        print(f" Saldo:    {saldo:>10.2f} €")
        ano, mes = self._pedir_mes()
        resumo = servico.resumo_mensal(self.carteira, ano, mes)
        print(f" {ano}-{mes:02d}: Receitas={resumo['receitas']:.2f} €, "
              f"Despesas={resumo['despesas']:.2f} €, "
              f"Saldo={resumo['saldo']:.2f} €")

    def mostrar_totais_categoria(self):
        """Mostra o total de despesas por categoria."""
        tipo = _pedir_opcao("Escolha o tipo: ", TIPOS)
        totais = servico.total_por_categoria(self.carteira, tipo)
        if not totais:
            print("  (sem movimentos)")
        for categoria, total in sorted(totais.items()):
            print(f"  {categoria:<12}: {total:>10.2f} €")

    def mostrar_gasto_do_dia(self):
        """Mostra quanto se gastou num dia."""
        dia = _pedir_data("Dia (AAAA-MM-DD, vazio = hoje): ", True)
        total = servico.total_do_dia(self.carteira, dia)
        print(f"  Gasto em {dia}: {total:.2f} €")

    def verificar_orcamento(self):
        """Compara as despesas de um mês com um orçamento."""
        ano, mes = self._pedir_mes()
        limite = _pedir_float("Orçamento do mês (€): ")
        gasto, restante, percentagem, excedido = servico.verificar_orcamento(
            self.carteira, ano, mes, limite)
        print(f"  Gasto: {gasto:.2f} € ({percentagem}% do orçamento)")
        if excedido:
            print(f"  ! Orçamento excedido em {-restante:.2f} €")
        else:
            print(f"  Ainda pode gastar {restante:.2f} €")

    def mostrar_como_tuplos(self):
        """Mostra os movimentos exportados como tuplos."""
        for tuplo in servico.exportar_para_lista_tuplos(self.carteira):
            print(f"   {tuplo}")

    # ------------------------------------------------------------------
    # Funções auxiliares(Parte B)
    # ------------------------------------------------------------------
    def _escolher_movimento(self):
        """Mostra a lista e devolve o movimento escolhido pelo número (#)"""
        movs = self.carteira.listar_movimentos()
        _imprimir_tabela(movs)
        if not movs:
            return None
        while True:
            texto = _pedir_texto("Escolha o número (#) do movimento: ")
            if texto.isdigit() and 1 <= int(texto) <= len(movs):
                return movs[int(texto) - 1]
            print(f"  ! Escolha um número entre 1 e {len(movs)}.")

    @staticmethod
    def _pedir_mes():
        """Pede um mês no formato AAAA-MM e devolve (ano,mes)."""
        while True:
            texto = _pedir_texto("Mês (AAAA-MM): ")
            try:
                data = datetime.strptime(texto, "%Y-%m")
                return data.year, data.month
            except ValueError:
                print("  ! Formato inválido (use AAAA-MM).")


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
    """Pede uma data AAAA-MM-DD; vazio = hoje (se permitido).

    Devolve sempre a data normalizada com zeros à esquerda (ex.: 2026-12-07).
    """
    while True:
        texto = input(mensagem).strip()
        if not texto and permitir_vazio:
            return datetime.today().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(texto, "%Y-%m-%d").strftime("%Y-%m-%d")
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
