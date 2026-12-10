## Estado Atual do Repositório

*Última atualização: 10 de dezembro de 2026*

### Organização do repositório

| Pasta | Conteúdo |
|---|---|
| `codigo/` | **Código Python da aplicação** (protótipo funcional da Fase 2). Ver `codigo/README.md` para instalação, execução e testes. |
| `Implementação/` | Plano de implementação do Grupo 4, organizado em sprints. |

> As pastas `0.01/` (pseudocódigo da Fase 1) e `Projecto/gestao_despesas/`
> (esqueleto de referência) foram removidas a 10 de dezembro. Continuam
> disponíveis no histórico do Git.

### Progresso por fase

| Fase | Prazo | Estado |
|---|---|---|
| Fase 1 - Proposta e modelação | 22 de outubro | Concluída (pseudocódigo e modelação, no histórico do Git) |
| Fase 2 - Protótipo, persistência e testes | 17 de dezembro | Concluída no código; falta completar a documentação |
| Fase 3 - Entrega final | 13 de janeiro | Por iniciar |

### Ponto de situação do código (`codigo/`)

| Ficheiro | Estado |
|---|---|
| `main.py` | Concluído. Ponto de entrada que cria a `CLI` e inicia o menu. |
| `models/exceptions.py` | Concluído. `GestorDespesasError` e subclasses `ValorInvalidoError`, `CategoriaInvalidaError`, `MovimentoNaoEncontradoError`, `DataInvalidaError` e `TipoInvalidoError`. |
| `models/movimento.py` | Concluído. Classe `Movimento` com validação no construtor, ids `uuid4`, propriedades só de leitura, `valor_com_sinal`, conversões dict/tuplo, `__eq__`, `__str__` e `__repr__`. As datas são normalizadas para `AAAA-MM-DD`. |
| `models/carteira.py` | Concluído (reimplementado a 8 dez). CRUD completo (`adicionar`, `listar`, `obter_por_id`, `atualizar`, `remover`), `como_tuplos`, `limpar`, `__len__`, `__iter__` e `__getitem__`. |
| `services/finance_service.py` | Concluído. Filtros com `filter` + `lambda` (tipo, categoria, mês, período, valores, descrição), ordenação com `sorted`, totais, saldo, totais por categoria (dicionário), resumo mensal, gasto diário, orçamento e exportação com `map`. |
| `storage/data_manager.py` | Concluído. Gravar e carregar em JSON, com tratamento de ficheiro inexistente, JSON corrompido e movimentos inválidos. |
| `ui/cli.py` | Concluído. Classe `CLI` com menu principal (11 opções), submenus de filtros e ordenação, confirmação antes de remover e gravação ao sair e com Ctrl+C. |
| `tests/` | 53 testes, todos a passar: 27 em `test_movimentos.py`, 20 em `test_service.py` e 6 em `test_storage.py`. |
| `requirements.txt` | Concluído (`pytest`). |
| `CHANGELOG.md` | Criado a 10 dez (correção da normalização de datas). |

### Histórico de desenvolvimento

| Data | Trabalho realizado |
|---|---|
| 8 out | Criação do repositório, plano do projeto e identificação dos autores |
| 19–21 out | Pseudocódigo e modelação da Fase 1 (versão 0.01) |
| 3 dez | Primeira versão do código: `Movimento`, exceções, persistência e testes |
| 8 dez | `finance_service`: filtros, ordenação, cálculos e exportação; reimplementação da `Carteira` |
| 9 dez | CLI: menu principal, adicionar e listar, filtros, ordenação, atualizar e remover (PR #1) |
| 10 dez | CLI: resumos, orçamento e tuplos; `.gitignore`; gravação com Ctrl+C; README com execução e exemplos (PR #2) |
| 10 dez | Correção: datas sem zeros à esquerda (`2026-12-7`) estragavam filtros e ordenação; +5 testes |

### Em falta

**Para a Fase 2 (17 dez):**
- Corrigir a estrutura do repositório: remover a pasta duplicada `codigo/codigo/` e o ficheiro `dados/movimentos.json` que foi enviado por engano.

**Para a Fase 3 (13 jan):**
- Relatório técnico (`docs/relatorio.md`).
- Gravar logo após cada alteração e fazer cópia de segurança do JSON antes de escrever por cima.
- Permitir alterar o tipo e a categoria de um movimento.
- Testes da CLI (com `monkeypatch`).
- Testar a aplicação num ambiente limpo.

### Como executar

```bash
cd codigo
pip install -r requirements.txt
python main.py
pytest -v
```
