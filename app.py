import os
import sys

# Pega o caminho absoluto da pasta onde o app.py está
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(ROOT_DIR)

import streamlit as st
import pandas as pd

# Tenta importar com debug
try:
    from src.utils import load_data
    from src.simulation import simulate_score_cutoff
    st.sidebar.success("✅ Módulos 'src' carregados!")
except Exception as e:
    st.error(f"❌ Erro Crítico: O Python não achou a pasta 'src' ou os arquivos dentro dela.")
    st.info(f"Procurando em: {ROOT_DIR}/src")
    st.code(f"Erro detalhado: {e}")
    st.stop()

st.title("💳 Sistema de Análise de Crédito")

# Tenta carregar os dados
if os.path.exists("data/raw/credit_data.csv"):
    df = pd.read_csv("data/raw/credit_data.csv")
    st.write("### Visão Geral da Carteira", df.head())
    
    # Exemplo simples de KPI
    st.metric("Taxa de Inadimplência Total", f"{df['default'].mean():.2%}")
else:
    st.warning("Dataset não encontrado em data/raw/credit_data.csv. Por favor, gere os dados.")
