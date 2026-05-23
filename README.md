# Judicial Calculator

Projeto Python para atualização de débitos judiciais com correção monetária, juros compensatórios, juros moratórios, multa, honorários e acréscimos do art. 523 do CPC. A biblioteca foi organizada para uso corporativo: o cálculo é modular, as fontes de dados são isoladas, a memória de cálculo é auditável e a saída pode ser consumida por sistemas internos ou exportada para Excel.

> Observação: este projeto executa cálculos financeiros conforme parâmetros informados. A escolha jurídica do índice, termo inicial, incidências e regime de juros deve ser validada por pessoa responsável pelo processo.

## Principais melhorias desta versão

- Remoção de arquivos e dependências não utilizados, incluindo a extração por PDF e a dependência `pdfplumber`.
- Renomeação de módulos e planilhas para nomenclatura neutra e corporativa.
- Remoção de referências ao nome legado do projeto original.
- Cache do registro de índices e das séries locais para reduzir releituras da planilha mensal.
- Uso direto das tabelas diárias já normalizadas quando não há tabela customizada, evitando normalizações repetidas.
- Docstrings em todas as funções e classes, com entradas, saídas e exemplos simples quando aplicável.
- README refeito como documentação técnica e funcional.

## Arquitetura do projeto

```mermaid
flowchart LR
    A[Entrada: parcelas + parâmetros] --> B[calcular_debitos]
    B --> C[Normalização de parâmetros]
    C --> D[Pré-carga de tabelas]
    D --> D1[Planilhas locais]
    D --> D2[SGS/Bacen quando necessário]
    C --> E[Cálculo linha a linha]
    E --> F[Correção monetária]
    E --> G[Juros compensatórios]
    E --> H[Juros moratórios]
    E --> I[Multa manual]
    I --> J[Honorários informados]
    J --> K[Art. 523 CPC]
    K --> L[Resumo consolidado]
    L --> M[ResultadoCalculo]
    M --> N[Excel opcional]
```

## Estrutura de diretórios

```text
judicial_calculator_otimizado/
├── README.md
├── pyproject.toml
├── requirements.txt
├── examples/
│   └── run_exemplo.py
└── src/
    └── judicial_calc/
        ├── __init__.py
        ├── calculator.py
        ├── cli.py
        ├── core/
        ├── data/
        ├── data_sources/
        ├── extraction/
        ├── indices/
        ├── interest/
        ├── io/
        └── services/
```

### Finalidade de cada pasta

| Diretório | Finalidade | Quando alterar |
|---|---|---|
| `examples/` | Exemplos executáveis de uso da biblioteca. | Para criar cenários demonstrativos ou validar novas regras com casos simples. |
| `src/judicial_calc/core/` | Funções utilitárias de datas, números, tabelas e tipos de retorno. | Para alterar regras gerais de parsing, arredondamento ou estrutura do resultado. |
| `src/judicial_calc/data/` | Planilhas empacotadas com índices mensais e taxas diárias. | Para atualizar bases locais de índices ou trocar arquivos de referência. |
| `src/judicial_calc/data_sources/` | Leitura eficiente das planilhas locais e cliente HTTP. | Para mudar formato das planilhas ou forma de acesso a arquivos empacotados. |
| `src/judicial_calc/extraction/` | Download de séries oficiais SGS/Bacen e contratos de extração mensal. | Para integrar novas fontes oficiais externas. |
| `src/judicial_calc/indices/` | Estratégias de correção monetária. | Para adicionar novo índice, nova forma de acumulação ou fallback de fonte. |
| `src/judicial_calc/interest/` | Regras de juros simples, compostos, Taxa Legal, Selic e tabelas diárias. | Para alterar regimes de juros ou adicionar novo tipo em `juros_*_tipo`. |
| `src/judicial_calc/io/` | Exportação do resultado para Excel. | Para modificar layout de saída ou adicionar outros formatos. |
| `src/judicial_calc/services/` | Orquestração do cálculo completo. | Para alterar a ordem de cálculo, bases de incidência, multa, honorários ou resumo. |

## Instalação

### Usando ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

### Instalação como pacote local

```bash
pip install -e .
```

Depois da instalação, a CLI fica disponível como:

```bash
judicial-calc --entrada-json entrada.json --saida-xlsx saida.xlsx
```

## Execução do exemplo

Na raiz do projeto:

```bash
PYTHONPATH=src python examples/run_exemplo.py
```

O exemplo usa duas parcelas:

| Item | Data da parcela | Valor base |
|---:|---|---:|
| 1 | `2011-01-01` | `740.00` |
| 2 | `2011-02-01` | `740.00` |

Parâmetros principais do exemplo:

| Parâmetro | Valor |
|---|---|
| Competência de atualização | Agosto/2024 (`2024-08`) |
| Índice de correção | `tjsp_inpc_ipca15_lei_14905` |
| Juros compensatórios | 0% mensal, capitalização simples |
| Juros moratórios | 1% mensal, capitalização simples |
| Multa | 0% |
| Honorários | 0% |
| Art. 523 CPC | Não aplicar |

Resultado esperado no exemplo atual:

| Campo | Valor |
|---|---:|
| Total singelo | `1480.00` |
| Total atualizado | `3198.17` |
| Total de juros moratórios | `5197.10` |
| Total geral | `8395.27` |

O arquivo Excel será gerado em `output/exemplo.xlsx` com duas abas: `memoria` e `resumo`.

## API pública principal

```python
from judicial_calc import calcular_debitos, salvar_resultado_excel

parcelas = [
    {"item": 1, "descricao": "Parcela", "data": "2011-01-01", "valor_singelo": "740.00"},
]

resultado = calcular_debitos(
    parcelas,
    mes_atualizacao="Agosto",
    ano_atualizacao=2024,
    indice="tjsp_inpc_ipca15_lei_14905",
    juros_compensatorios_taxa="0",
    juros_compensatorios_periodicidade="mensal",
    juros_compensatorios_tipo="capitalizacao_simples",
    juros_moratorios_taxa="1",
    juros_moratorios_periodicidade="mensal",
    juros_moratorios_tipo="capitalizacao_simples",
    multa_percentual="0",
    honorarios="0",
    honorarios_tipo="percentual",
    art_523="nao_aplicar",
)

salvar_resultado_excel(resultado, "output/calculo.xlsx")
```

`calcular_debitos` retorna um objeto `ResultadoCalculo` com:

| Atributo | Tipo | Conteúdo |
|---|---|---|
| `memoria` | `pandas.DataFrame` | Cálculo detalhado por parcela. |
| `resumo` | `pandas.DataFrame` | Totais consolidados. |
| `parametros` | `dict[str, Any]` | Parâmetros usados no cálculo, incluindo competência normalizada. |

## Formato das entradas

### Parcelas

`parcelas` pode ser `list[dict]` ou `pandas.DataFrame` com, no mínimo:

| Coluna | Tipo aceito | Exemplo | Obrigatória |
|---|---|---|---|
| `item` | `int` ou texto numérico | `1` | Sim |
| `data` | `YYYY-MM-DD`, `DD/MM/YYYY`, `date` ou `datetime` | `2011-01-01` | Sim |
| `valor_singelo` | `str`, `int`, `float` ou `Decimal` | `740.00` | Sim |
| `descricao` | `str` | `Parcela contratual` | Não |

### Parâmetros principais

| Parâmetro | Tipo | Exemplo | Finalidade |
|---|---|---|---|
| `mes_atualizacao` | `str` ou `int` | `"Agosto"` ou `8` | Mês-alvo do cálculo. |
| `ano_atualizacao` | `str` ou `int` | `2024` | Ano-alvo do cálculo. |
| `indice` | `str` | `"tjsp_inpc_ipca15_lei_14905"` | Índice de correção monetária. |
| `deflacionar_valor_nominal` | `bool` | `False` | Permite fator de correção menor que 1. |
| `juros_compensatorios_taxa` | `str`/número | `"0"` | Taxa percentual dos juros compensatórios. |
| `juros_compensatorios_periodicidade` | `str` | `"mensal"` | Periodicidade: `mensal`, `anual` ou `diaria`. |
| `juros_compensatorios_tipo` | `str` | `"capitalizacao_simples"` | Regra de juros compensatórios. |
| `juros_moratorios_taxa` | `str`/número | `"1"` | Taxa percentual dos juros moratórios. |
| `juros_moratorios_periodicidade` | `str` | `"mensal"` | Periodicidade dos juros moratórios. |
| `juros_moratorios_tipo` | `str` | `"capitalizacao_simples"` | Regra de juros moratórios. |
| `multa_percentual` | `str`/número | `"10"` | Multa manual em percentual. |
| `honorarios` | `str`/número | `"10"` | Honorários percentuais ou fixos. |
| `honorarios_tipo` | `str` | `"percentual"` | `percentual` ou `fixo`. |
| `art_523` | `str` | `"nao_aplicar"` | `nao_aplicar`, `aplicar_multa` ou `aplicar_multa_honorarios`. |

## Ordem de execução das funções

Abaixo está o fluxo real até o cálculo final, com entradas e saídas de cada etapa relevante.

### 1. `calcular_debitos(parcelas, **params)`

Arquivo: `src/judicial_calc/services/calculation_service.py`

Entrada:

- `parcelas`: `DataFrame` ou `list[dict]` com `item`, `data`, `valor_singelo` e opcionalmente `descricao`.
- `params`: dicionário de parâmetros de atualização, juros, multa, honorários e art. 523.

Saída:

- `ResultadoCalculo(memoria, resumo, parametros)`.

O que faz:

1. Converte `parcelas` em `DataFrame`.
2. Valida colunas obrigatórias.
3. Converte `data` em `datetime.date` na coluna interna `_data_parcela`.
4. Normaliza parâmetros.
5. Pré-carrega tabelas.
6. Calcula cada linha da memória.
7. Aplica honorários e art. 523.
8. Monta o resumo.

Exemplo:

```python
resultado = calcular_debitos(parcelas, mes_atualizacao="Agosto", ano_atualizacao=2024, indice="sem_correcao")
```

### 2. `CalculoParams.from_raw(params)`

Entrada:

- `params`: `dict[str, Any]` recebido pela API pública.

Saída:

- `CalculoParams`, objeto interno imutável com campos normalizados.

O que faz:

- Transforma `mes_atualizacao` e `ano_atualizacao` em `competencia_atualizacao`, por exemplo `Agosto/2024` vira `2024-08`.
- Normaliza `indice`, flags de deflação, tipos de juros e opção do art. 523.

### 3. `normalizar_art_523(valor)`

Entrada:

- `valor`: texto como `"nao_aplicar"`, `"aplicar_multa"` ou `"aplicar_multa_honorarios"`.

Saída:

- `str` normalizada para uma das opções aceitas.

O que faz:

- Aceita variações com espaço/acento e converte para a chave interna.
- Lança `ValueError` se a opção for inválida.

### 4. `_precarregar_tabelas(df, cfg, params)`

Entrada:

- `df`: parcelas já normalizadas.
- `cfg`: `CalculoParams`.
- `params`: parâmetros originais.

Saída:

- `TabelasCalculo`, dataclass com tabelas de índices, Taxa Legal, Selic, dedução e taxas diárias.

O que faz:

- Evita downloads e leituras repetidas.
- Usa tabelas informadas pelo usuário quando presentes.
- Carrega somente o que será necessário para os tipos de índice e juros escolhidos.

Subfunções executadas:

| Função | Entrada | Saída | Finalidade |
|---|---|---|---|
| `_precarregar_indices` | Parcelas, configuração e tabelas | `None` | Baixa índice SGS se o índice não estiver na planilha local. |
| `_precarregar_taxa_legal` | Parcelas, configuração e tabelas | `None` | Carrega Taxa Legal mensal local quando necessária. |
| `_precarregar_selic` | Parcelas, configuração e tabelas | `None` | Baixa Selic mensal/diária para modo STJ 1368 quando necessário. |
| `_precarregar_ipca_deducao` | Parcelas, configuração e tabelas | `None` | Baixa IPCA/IPCA-15/INPC de dedução no modo STJ 1368. |

### 5. `_linha_memoria(row, cfg, params, tabelas)`

Entrada:

- `row`: dicionário de uma parcela.
- `cfg`: parâmetros normalizados.
- `params`: parâmetros originais.
- `tabelas`: fontes pré-carregadas.

Saída:

- `dict[str, Any]` representando uma linha da memória de cálculo.

O que faz:

1. Lê `valor_singelo`.
2. Calcula fator de correção.
3. Calcula `valor_atualizado`.
4. Calcula juros compensatórios.
5. Define base dos juros moratórios.
6. Calcula juros moratórios.
7. Calcula multa manual.
8. Calcula total parcial da linha.

Campos principais gerados:

| Campo | Significado |
|---|---|
| `valor_singelo` | Valor histórico da parcela. |
| `fator_correcao` | Fator multiplicativo do índice. |
| `valor_atualizado` | `valor_singelo * fator_correcao`, arredondado em moeda. |
| `juros_compensatorios` | Juros compensatórios da linha. |
| `juros_moratorios` | Juros moratórios da linha. |
| `multa` | Multa manual da linha. |
| `total` | Total antes de honorários finais e art. 523. |

### 6. `obter_fator_correcao(...)`

Entrada:

- `indice`: chave do índice.
- `data_parcela`: data original.
- `competencia_atualizacao`: competência `AAAA-MM`.
- `tabela_indices`: tabela opcional.
- `deflacionar_valor_nominal`: `bool`.

Saída:

- Fator `Decimal`.

O que faz:

- Resolve a estratégia do índice.
- Calcula o fator conforme o tipo de índice.
- Se `deflacionar_valor_nominal=False`, impede fator menor que `1`.

Estratégias possíveis:

| Estratégia | Quando usada | Cálculo |
|---|---|---|
| `NoCorrectionIndex` | `indice="sem_correcao"`, `"nenhum"` ou `"0"` | Fator `1`. |
| `LocalExcelCorrectionIndex` | Índices presentes em `taxas_mensais.xlsx` | Taxa mensal composta ou razão final/inicial. |
| `SGSPercentageCorrectionIndex` | Fallback para índices SGS não cobertos localmente | Percentual mensal composto. |
| `ValueTableCorrectionIndex` | Quando `tabela_indices` é fornecida para chave customizada | Razão por número-índice mensal. |

### 7. Correção monetária por planilha local

Arquivo: `src/judicial_calc/indices/local_excel.py`

Funções principais:

| Função | Entrada | Saída | Finalidade |
|---|---|---|---|
| `load_monthly_indices(path=None)` | Caminho opcional da planilha | `DataFrame` largo | Carrega `taxas_mensais.xlsx`. |
| `load_index_series(key_or_label, path=None)` | Chave ou rótulo do índice | `DataFrame` com `mes`/`indice` | Extrai uma coluna específica. |
| `fator_por_taxa_decimal(tabela, inicio, fim)` | Tabela mensal com taxa decimal | `Decimal` | Acumula `Π(1 + taxa_mensal)`. |
| `fator_por_numero_indice(tabela, inicio, fim)` | Tabela mensal de número-índice | `Decimal` | Calcula `indice_final / indice_inicial`. |
| `available_indices()` | Nenhuma | `DataFrame` | Lista índices disponíveis. |
| `missing_indices()` | Nenhuma | `DataFrame` | Lista índices conhecidos sem coluna local. |

Diferença entre modos:

- `rate_decimal`: a planilha armazena variação mensal em decimal. Exemplo: `0.0062` significa 0,62% no mês. O fator é composto mês a mês.
- `value_index`: a planilha armazena número-índice acumulado. O fator é a divisão do número final pelo inicial.

### 8. `_calcular_juros_da_linha(...)` e `calcular_juros(...)`

Arquivo: `src/judicial_calc/interest/service.py`

Entrada:

- Base monetária.
- Valor nominal.
- Data da parcela.
- Competência de atualização.
- Taxa, periodicidade, tipo e termo inicial.
- Tabelas pré-carregadas.

Saída:

- Tupla `(juros, percentual_decimal, n_periodos)`.

O que faz:

- Direciona o cálculo para a regra correta conforme `tipo`:
  - `capitalizacao_simples` ou `capitalizacao_composta` em `interest/fixed.py`.
  - Taxas diárias locais em `interest/daily_rates.py`.
  - Taxa Legal/STJ 1368/critério histórico em `interest/taxa_legal.py`.

Tipos aceitos mais comuns:

| Tipo | Regra |
|---|---|
| `capitalizacao_simples` | Juros simples sobre a base. |
| `capitalizacao_composta` | Juros compostos por períodos inteiros. |
| `taxa_legal_14905` | Taxa Legal oficial mensal. |
| `taxa_legal_14905_stj1368` | Selic menos correção até a transição e Taxa Legal depois. |
| `juros_moratorios_stj1368_lei_14905` | Alias do modo STJ 1368. |
| `juros_moratorios_ctn_lei_14905` | 6% a.a./12% a.a. + Taxa Legal. |
| `taxa_legal_diaria_selic_ipcae` | Soma diária da tabela SELIC-IPCAE. |
| `taxa_legal_12_aa_6_aa` | Soma diária da tabela 12% a.a./6% a.a. |

### 9. Juros fixos: `calcular_juros_fixo(...)`

Entrada:

- `valor_base`: `Decimal`.
- `data_inicio`: `date`.
- `competencia_atualizacao`: `AAAA-MM`.
- `taxa`: percentual por período.
- `periodicidade`: `mensal`, `anual` ou `diaria`.
- `pro_rata`: `bool`.
- `tipo`: `capitalizacao_simples` ou `capitalizacao_composta`.

Saída:

- `(juros, percentual_decimal, n_periodos)`.

Exemplo:

- Base `1000`, taxa `1`, periodicidade `mensal`, 2 meses.
- Percentual: `0.02`.
- Juros: `20.00`.

### 10. Juros por tabelas diárias

Arquivo: `src/judicial_calc/interest/daily_rates.py`

Funções principais:

| Função | Entrada | Saída | Finalidade |
|---|---|---|---|
| `soma_taxas_diarias` | Data inicial, data final, tabela e tipo | `(percentual_decimal, n_dias)` | Soma taxas diárias em intervalo fechado. |
| `calcular_juros_moratorios_diario` | Base, data inicial, competência e tabela | `(juros, percentual_decimal, n_dias)` | Aplica o percentual diário acumulado sobre a base. |

As taxas das planilhas diárias já estão em decimal ao dia. Exemplo: `0.00019526` representa `0,019526%` no dia.

### 11. Taxa Legal e critérios especiais

Arquivo: `src/judicial_calc/interest/taxa_legal.py`

Principais funções:

| Função | Entrada | Saída | Finalidade |
|---|---|---|---|
| `baixar_tabela_taxa_legal_oficial` | `inicio`, `fim` | `DataFrame` | Baixa SGS 29543. |
| `gerar_tabela_taxa_legal` | `inicio`, `fim` | `DataFrame` | Normaliza Taxa Legal mensal. |
| `baixar_tabela_selic_mensal` | `inicio`, `fim` | `DataFrame` | Baixa SGS 4390. |
| `baixar_tabela_selic_diaria` | `data_inicio`, `data_fim` | `DataFrame` | Baixa SGS 11. |
| `baixar_tabela_ipca_deducao` | `inicio`, `fim`, `codigo_sgs` | `DataFrame` | Baixa IPCA/IPCA-15/INPC para dedução. |
| `soma_taxa_legal` | Base, data inicial, competência, tabela | `(juros, percentual)` | Soma Taxa Legal mensal em regime simples. |
| `calcular_juros_stj1368_selic_menos_correcao` | Valor nominal, valor corrigido, datas e tabelas | `(juros, percentual, n)` | Calcula Selic menos correção e Taxa Legal pós-Lei. |
| `soma_juros_moratorios_ctn_lei_14905` | Base, data inicial, competência e tabela | `(juros, percentual, n)` | Aplica 6% a.a./12% a.a. + Taxa Legal. |

Marcos implementados:

| Marco | Valor |
|---|---|
| Início da Taxa Legal | `2024-08` |
| Dedução de correção no modo STJ 1368 | Até `2024-07` |
| Selic pré-Lei com dedução | Até `2024-08-30` |
| Selic pré-Lei sem dedução | Até `2024-09-30` |
| Taxa fixa CC/1916 | `0.5%` a.m. (`6%` a.a.) |
| Taxa fixa CC/2002/CTN | `1%` a.m. (`12%` a.a.) |

### 12. Multa manual: `_calcular_multa_linha(...)`

Entrada:

- Data da parcela.
- Valor atualizado.
- Juros compensatórios.
- Juros moratórios.
- Parâmetros de incidência.

Saída:

- `MultaLinha(base_manual, manual, total)`.

O que faz:

- Base padrão: valor atualizado.
- Pode incluir juros compensatórios e/ou moratórios se as flags forem verdadeiras.
- Pode deixar de incidir sobre parcelas a vencer, conforme parâmetro.

### 13. Honorários informados

Função: `_calcular_honorarios_informados(...)`

Entrada:

- Totais de valor atualizado, juros compensatórios, juros moratórios e multa.
- `params` com `honorarios`, `honorarios_tipo` e `incidir_honorarios_sobre_multa`.

Saída:

- `(base_honorarios, honorarios_informados)`.

Regras:

- `honorarios_tipo="percentual"`: aplica percentual sobre a base.
- `honorarios_tipo="fixo"`: usa o valor informado diretamente.
- `incidir_honorarios_sobre_multa=True`: inclui multa manual na base.

### 14. Art. 523 do CPC

Funções: `_total_art_523(...)` e `_aplicar_art_523_na_memoria(...)`

Entrada:

- Opção `art_523` normalizada.
- Base final após subtotal e honorários informados.
- Memória de cálculo.

Saída:

- Campos adicionais na memória:
  - `base_art_523`
  - `multa_art_523`
  - `honorarios_art_523`
  - `total_art_523`
  - `total_com_honorarios_e_art_523`

Opções:

| `art_523` | Efeito |
|---|---|
| `nao_aplicar` | Não acrescenta multa nem honorários legais. |
| `aplicar_multa` | Acrescenta multa legal de 10%. |
| `aplicar_multa_honorarios` | Acrescenta multa legal de 10% e honorários legais de 10%. |

### 15. Resumo final: `_montar_resumo(...)`

Entrada:

- `memoria`: `DataFrame` calculado.
- `params`: parâmetros originais.
- `cfg`: parâmetros normalizados.

Saída:

- `DataFrame` com totais consolidados.

Ordem do resumo:

1. Soma valor singelo.
2. Soma valor atualizado.
3. Soma juros compensatórios.
4. Soma juros moratórios.
5. Calcula multa total.
6. Calcula subtotal.
7. Calcula honorários informados.
8. Aplica art. 523, quando configurado.
9. Calcula total geral.

### 16. Exportação: `salvar_resultado_excel(resultado, caminho)`

Entrada:

- `resultado`: `ResultadoCalculo`.
- `caminho`: `str` ou `Path` para arquivo `.xlsx`.

Saída:

- `None`. Gera Excel com abas `memoria` e `resumo`.

Exemplo:

```python
salvar_resultado_excel(resultado, "output/calculo.xlsx")
```

## Fontes de dados e periodicidade dos índices

### Planilhas locais

| Arquivo | Periodicidade | Colunas/uso | Intervalo observado nesta versão |
|---|---|---|---|
| `taxas_mensais.xlsx` | Mensal | Índices de correção e Taxa Legal mensal local | `2000-01` a `2027-01` na planilha geral |
| `TAXA LEGAL DIARIA (SELIC-IPCAE).xlsx` | Diária | Taxa diária decimal do modo SELIC-IPCAE | `2000-01-01` a `2025-12-31` |
| `TAXA LEGAL - 12% aa - 6% aa.xlsx` | Diária | Taxa diária decimal do modo 12% a.a./6% a.a. | `2000-01-01` a `2026-05-31` |

Observações sobre `taxas_mensais.xlsx`:

- A coluna `TJSP (INPC/IPCA-15 - Lei 14905)` possui dados de `2000-01` a `2026-05`.
- A coluna `IPCA (IBGE)` possui dados de `2000-01` a `2026-04`.
- A coluna `INPC-IBGE` possui dados de `2000-01` a `2026-04`.
- A coluna `TAXA LEGAL - art. 406 CC` possui dados de `2024-08` a `2026-05`.

### Séries SGS/Bacen usadas quando necessário

| Série | Código SGS | Periodicidade | Uso |
|---|---:|---|---|
| Taxa Legal | `29543` | Mensal | Juros legais oficiais. |
| Selic diária | `11` | Diária | Trecho pré-Lei em alguns modos STJ 1368. |
| Selic mensal | `4390` | Mensal | Trecho pré-Lei em modo sem dedução. |
| IPCA | `433` | Mensal | Dedução de correção. |
| IPCA-15 | `7478` | Mensal | Dedução de correção. |
| INPC | `188` | Mensal | Dedução de correção. |

## Detalhamento dos cálculos

### Correção monetária

Para cada parcela:

```text
valor_atualizado = moeda(valor_singelo * fator_correcao)
```

O fator depende do tipo do índice:

```text
rate_decimal: fator = Π(1 + taxa_mensal_decimal)
value_index:  fator = indice_final / indice_inicial
sem_correcao: fator = 1
```

No exemplo:

- Valor base por parcela: `740.00`.
- Datas das parcelas: `2011-01-01` e `2011-02-01`.
- Competência de atualização: `2024-08`.
- Índice: `tjsp_inpc_ipca15_lei_14905`.
- Periodicidade do índice: mensal, por número-índice (`value_index`).
- Competência final de correção: `2024-08`, pois esse índice usa a competência de atualização.

### Juros compensatórios

No exemplo, a taxa é `0%`, portanto:

```text
juros_compensatorios = 0.00
```

Quando configurados, os juros podem ser simples, compostos, diários, anuais ou vinculados aos critérios legais implementados.

### Juros moratórios simples

No exemplo:

```text
juros_moratorios = moeda(valor_atualizado * percentual_mora)
percentual_mora = taxa_mensal_decimal * número_de_meses
```

Parâmetros:

- Taxa: `1%` ao mês.
- Tipo: `capitalizacao_simples`.
- Pro rata: `False`.
- Competência final: a competência de atualização (`2024-08`) como fim exclusivo para contagem mensal simples.

### Multa manual

```text
base_multa = valor_atualizado
multa = moeda(base_multa * multa_percentual / 100)
```

A base pode incluir juros compensatórios e/ou moratórios conforme flags. No exemplo, `multa_percentual=0`, então a multa é `0.00`.

### Honorários

```text
base_honorarios = total_atualizado + total_juros_compensatorios + total_juros_moratorios
honorarios = moeda(base_honorarios * percentual / 100)
```

Se `honorarios_tipo="fixo"`, o valor informado é usado diretamente. No exemplo, `honorarios=0`.

### Art. 523 CPC

Quando aplicado:

```text
base_art_523 = subtotal + honorarios_informados
multa_art_523 = 10% da base_art_523, se selecionado
honorarios_art_523 = 10% da base_art_523, se selecionado
```

No exemplo, `art_523="nao_aplicar"`, portanto os campos do art. 523 ficam zerados.

## Onde alterar cada regra

| Necessidade | Arquivo principal | O que alterar |
|---|---|---|
| Adicionar índice local | `data_sources/local_excel.py` | Incluir `_spec(...)` em `_INDEX_SPECS` e adicionar coluna na planilha. |
| Atualizar dados mensais | `data/taxas_mensais.xlsx` | Substituir ou complementar as colunas da planilha. |
| Atualizar dados diários | `data/TAXA LEGAL DIARIA (SELIC-IPCAE).xlsx` ou `data/TAXA LEGAL - 12% aa - 6% aa.xlsx` | Atualizar linhas `data`/`valor_indice`. |
| Adicionar fallback SGS | `indices/sgs_percentage.py` | Incluir chave em `INDICES_SGS`. |
| Alterar modo de correção | `indices/local_excel.py` | Ajustar `RATE_DECIMAL`, `VALUE_INDEX` ou funções de fator. |
| Alterar juros simples/compostos | `interest/fixed.py` | Modificar `calcular_juros_fixo`. |
| Alterar Taxa Legal ou STJ 1368 | `interest/taxa_legal.py` | Ajustar marcos, séries SGS ou funções de acumulação. |
| Alterar tabelas diárias | `interest/daily_rates.py` | Modificar soma diária, validação ou extensão. |
| Alterar incidência de multa | `services/calculation_service.py` | Modificar `_base_multa_manual` e `_calcular_multa_linha`. |
| Alterar honorários | `services/calculation_service.py` | Modificar `_calcular_honorarios_informados`. |
| Alterar art. 523 | `services/calculation_service.py` | Modificar `_total_art_523` e `_aplicar_art_523_na_memoria`. |
| Alterar Excel de saída | `io/excel.py` | Modificar `salvar_resultado_excel`. |

## CLI com JSON

Exemplo de `entrada.json`:

```json
{
  "parcelas": [
    {"item": 1, "descricao": "Parcela", "data": "2011-01-01", "valor_singelo": "740.00"}
  ],
  "params": {
    "mes_atualizacao": "Agosto",
    "ano_atualizacao": 2024,
    "indice": "sem_correcao",
    "juros_compensatorios_taxa": "0",
    "juros_compensatorios_periodicidade": "mensal",
    "juros_compensatorios_tipo": "capitalizacao_simples",
    "juros_moratorios_taxa": "1",
    "juros_moratorios_periodicidade": "mensal",
    "juros_moratorios_tipo": "capitalizacao_simples",
    "multa_percentual": "0",
    "honorarios": "0",
    "honorarios_tipo": "percentual",
    "art_523": "nao_aplicar"
  }
}
```

Execução:

```bash
PYTHONPATH=src python -m judicial_calc.cli --entrada-json entrada.json --saida-xlsx output/saida.xlsx
```

Ou, após `pip install -e .`:

```bash
judicial-calc --entrada-json entrada.json --saida-xlsx output/saida.xlsx
```

## Validação básica

Com o ambiente instalado, execute:

```bash
python -m compileall -q src
PYTHONPATH=src python examples/run_exemplo.py
```

O primeiro comando valida sintaxe dos módulos. O segundo executa um cálculo de ponta a ponta e gera um Excel de demonstração.
