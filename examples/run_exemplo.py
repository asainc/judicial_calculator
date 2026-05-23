"""Exemplo mínimo de uso da biblioteca ``judicial_calc``.

Execute na raiz do projeto com:
    PYTHONPATH=src python examples/run_exemplo.py
"""
from __future__ import annotations

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from judicial_calc import calcular_debitos, salvar_resultado_excel


parcelas = [
    # {"item": 1, "descricao": "", "data": "2018-01-31", "valor_singelo": "10000"},

    {"item": 1, "descricao": "Parcela de débito", "data": "2017-02-01", "valor_singelo": "45"},
    {"item": 2, "descricao": "Parcela de débito", "data": "2017-03-01", "valor_singelo": "45"},
    {"item": 3, "descricao": "Parcela de débito", "data": "2017-04-01", "valor_singelo": "45"},
    {"item": 4, "descricao": "Parcela de débito", "data": "2017-05-01", "valor_singelo": "45"},
    {"item": 5, "descricao": "Parcela de débito", "data": "2017-06-01", "valor_singelo": "45"},

    # {'item': 1, 'descricao': '', 'data': '2011-01-01', 'valor_singelo': '740'},
    # {'item': 2, 'descricao': '', 'data': '2011-02-01', 'valor_singelo': '740'},
    # {'item': 3, 'descricao': '', 'data': '2011-03-01', 'valor_singelo': '740'},
    # {'item': 4, 'descricao': '', 'data': '2011-04-01', 'valor_singelo': '740'},
    # {'item': 5, 'descricao': '', 'data': '2011-05-01', 'valor_singelo': '740'},
    # {'item': 6, 'descricao': '', 'data': '2011-06-01', 'valor_singelo': '740'},
    # {'item': 7, 'descricao': '', 'data': '2011-07-01', 'valor_singelo': '740'},
    # {'item': 8, 'descricao': '', 'data': '2011-08-01', 'valor_singelo': '740'},
    # {'item': 9, 'descricao': '', 'data': '2011-09-01', 'valor_singelo': '740'},
    # {'item': 10, 'descricao': '', 'data': '2011-10-01', 'valor_singelo': '740'},
    # {'item': 11, 'descricao': '', 'data': '2011-11-01', 'valor_singelo': '740'},
    # {'item': 12, 'descricao': '', 'data': '2011-12-01', 'valor_singelo': '740'},
    # {'item': 13, 'descricao': '', 'data': '2012-01-01', 'valor_singelo': '740'},
    # {'item': 14, 'descricao': '', 'data': '2012-02-01', 'valor_singelo': '740'},
    # {'item': 15, 'descricao': '', 'data': '2012-03-01', 'valor_singelo': '740'},
    # {'item': 16, 'descricao': '', 'data': '2012-04-01', 'valor_singelo': '740'},
    # {'item': 17, 'descricao': '', 'data': '2012-05-01', 'valor_singelo': '740'},
    # {'item': 18, 'descricao': '', 'data': '2012-06-01', 'valor_singelo': '740'},
    # {'item': 19, 'descricao': '', 'data': '2012-07-01', 'valor_singelo': '740'},
    # {'item': 20, 'descricao': '', 'data': '2012-08-01', 'valor_singelo': '740'},
    # {'item': 21, 'descricao': '', 'data': '2012-09-01', 'valor_singelo': '740'},
    # {'item': 22, 'descricao': '', 'data': '2012-10-01', 'valor_singelo': '740'},
    # {'item': 23, 'descricao': '', 'data': '2012-11-01', 'valor_singelo': '740'},
    # {'item': 24, 'descricao': '', 'data': '2012-12-01', 'valor_singelo': '740'},
    # {'item': 25, 'descricao': '', 'data': '2013-01-01', 'valor_singelo': '740'},
    # {'item': 26, 'descricao': '', 'data': '2013-02-01', 'valor_singelo': '740'},
    # {'item': 27, 'descricao': '', 'data': '2013-03-01', 'valor_singelo': '740'},
    # {'item': 28, 'descricao': '', 'data': '2013-04-01', 'valor_singelo': '740'},
    # {'item': 29, 'descricao': '', 'data': '2013-05-01', 'valor_singelo': '740'},
    # {'item': 30, 'descricao': '', 'data': '2013-06-01', 'valor_singelo': '740'},
    # {'item': 31, 'descricao': '', 'data': '2013-07-01', 'valor_singelo': '740'},
    # {'item': 32, 'descricao': '', 'data': '2013-08-01', 'valor_singelo': '740'},
    # {'item': 33, 'descricao': '', 'data': '2013-09-01', 'valor_singelo': '740'},
    # {'item': 34, 'descricao': '', 'data': '2013-10-01', 'valor_singelo': '740'},
    # {'item': 35, 'descricao': '', 'data': '2013-11-01', 'valor_singelo': '740'},
    # {'item': 36, 'descricao': '', 'data': '2013-12-01', 'valor_singelo': '740'},
    # {'item': 37, 'descricao': '', 'data': '2014-01-01', 'valor_singelo': '740'},
    # {'item': 38, 'descricao': '', 'data': '2014-02-01', 'valor_singelo': '740'},
    # {'item': 39, 'descricao': '', 'data': '2014-03-01', 'valor_singelo': '740'},
    # {'item': 40, 'descricao': '', 'data': '2014-04-01', 'valor_singelo': '740'},
    # {'item': 41, 'descricao': '', 'data': '2014-05-01', 'valor_singelo': '740'},
    # {'item': 42, 'descricao': '', 'data': '2014-06-01', 'valor_singelo': '740'},
    # {'item': 43, 'descricao': '', 'data': '2014-07-01', 'valor_singelo': '740'},
    # {'item': 44, 'descricao': '', 'data': '2014-08-01', 'valor_singelo': '740'},
    # {'item': 45, 'descricao': '', 'data': '2014-09-01', 'valor_singelo': '740'},
    # {'item': 46, 'descricao': '', 'data': '2014-10-01', 'valor_singelo': '740'},
    # {'item': 47, 'descricao': '', 'data': '2014-11-01', 'valor_singelo': '740'},
    # {'item': 48, 'descricao': '', 'data': '2014-12-01', 'valor_singelo': '740'},

]

params = dict(
    mes_atualizacao="Março",
    ano_atualizacao=2026,
    indice="ipca_15_ibge", # acoes_acidentarias, cesta_basica, cesta_basica_sao_paulo, cub_sinduscon_sp, debitos_judiciais_acoes_acidentarias, debitos_judiciais_relativos_as_acoes_acidentarias, encoge, encoge_xi_encontro, icv_dieese, igp_di_fgv, igp_m_fgv, igpm_fgv, incc_di_fgv, inpc_ibge, ipa_di_fgv, ipc_di_fgv, ipc_fipe, ipca_15_ibge, ipca_e_ibge, ipca_ibge, ist_telecomunicacoes, jf_beneficio_previdenciario_res_267_2013, jf_condenatorias_da_fazenda_publica, jf_condenatorias_fazenda_publica, jf_condenatorias_geral_exceto_fazenda_publica, jf_desapropriacoes_res_267_2013, nenhum, precatorios_acoes_acidentarias_ec_62_2009, precatorios_e_acoes_acidentarias_ec_62_2009, salario_minimo, sem_correcao, tj_df_expurgada, tj_mg_expurgada, tj_ro_s_expurgos, tj_ro_sem_expurgos, tjce_condenatorias_tj_ceara, tjdf_expurgada, tjdf_nao_expurgada, tjes_tabela_tribunal_just_es, tjmg_expurgada, tjmg_nao_expurgada, tjpr_ipca_e_precatorios, tjpr_media_igp_inpc, tjrj_tabela_tribunal_just_rj, tjro_s_expurgos, tjro_sem_expurgos, tjrs_igpm, tjrs_tabela_tribunal_just_rs, tjrs_tabela_tribunal_just_rs_igpm, tjsc_tabela_tribunal_just_sc_icgj, tjsp_fazenda_publica_e_precatorios_ate_25_3_15_cnj_303_selic, tjsp_fazenda_publica_precatorios_ate_25_3_15_cnj_303_selic, tjsp_inpc_ipca15_lei_14905, tjsp_inpc_ipca_15_lei_14905, tjsp_precatorios_apos_25_3_15_cnj_303_com_selic, tst_debitos_trabalhistas_ipca_e, tst_debitos_trabalhistas_tr
    juros_compensatorios_taxa="0",
    juros_compensatorios_periodicidade="mensal", # mensal, anual, diaria
    juros_compensatorios_pro_rata=False,
    juros_compensatorios_tipo="capitalizacao_simples", # juros_moratorios_stj1368_lei_14905, capitalizacao_simples, capitalizacao_composta
    juros_compensatorios_data_inicio=None,
    juros_moratorios_taxa="1",
    juros_moratorios_periodicidade="mensal",
    juros_moratorios_pro_rata=False,
    juros_moratorios_tipo="juros_moratorios_stj1368_lei_14905", # juros_moratorios_stj1368_lei_14905, capitalizacao_simples, capitalizacao_composta
    juros_moratorios_data_inicio=None,
    juros_moratorios_sobre_compensatorios=False,
    multa_percentual="0",
    incidir_multa_sobre_juros_compensatorios=False,
    incidir_multa_sobre_juros_moratorios=False,
    incidir_multa_sobre_parcelas_a_vencer=False,
    honorarios="20",
    honorarios_tipo="percentual", # percentual, fixo
    incidir_honorarios_sobre_multa=False,
    art_523="nao_aplicar", # nao_aplicar, aplicar_multa, aplicar_multa_honorarios
)

resultado = calcular_debitos(parcelas, **params)
print("\n=== Memória de cálculo ===")
print(resultado.memoria)
print("\n=== Resumo ===")
print(resultado.resumo)

output = PROJECT_ROOT / "output" / "exemplo.xlsx"
salvar_resultado_excel(resultado, output)
print(f"\nArquivo gerado: {output}")
