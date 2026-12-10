# Changelog

Todas as alterações relevantes do projeto são registadas neste ficheiro.
O formato segue [Keep a Changelog](https://keepachangelog.com/pt-PT/1.1.0/).

## [Não lançado] - 2026-12-10

### Corrigido
- **Datas sem zeros à esquerda** (ex.: `2026-12-7`) eram aceites tal como
  foram escritas. Como os filtros e a ordenação comparam as datas como texto,
  isto fazia com que:
  - `filtrar_por_periodo` excluísse movimentos válidos (o dia 7 ficava fora
    do intervalo `2026-12-01` a `2026-12-31`);
  - `ordenar_por_data` pusesse o dia 10 antes do dia 7.

  Agora todas as datas são normalizadas para `AAAA-MM-DD` com zeros à
  esquerda:
  - `models/movimento.py`: `Movimento._validar_data` devolve a data
    reescrita com `strftime`;
  - `ui/cli.py`: `_pedir_data` devolve também a data normalizada.

  Os movimentos já guardados em `dados/movimentos.json` com datas no formato
  antigo são corrigidos automaticamente ao carregar e gravados no formato
  correto na próxima vez que se sai da aplicação.

### Adicionado
- `tests/test_movimentos.py`: `test_data_normalizada` (3 casos) e
  `test_from_dict_normaliza_data`.
- `tests/test_service.py`: `test_periodo_e_ordenacao_com_dias_de_um_digito`
  (teste de regressão do erro acima).
- `CHANGELOG.md` (este ficheiro).

Resultado dos testes: 53 passam (eram 48).
