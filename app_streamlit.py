import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from pathlib import Path
import numpy as np

# ===== CONFIGURAÇÃO DA PÁGINA =====
st.set_page_config(
    page_title="Análise Escolas PI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== ESTILO CUSTOMIZADO =====
st.markdown("""
<style>
    .metric-container {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .title-custom {
        color: #1a3a52;
        font-size: 2.5em;
        font-weight: bold;
    }
    .subtitle-custom {
        color: #2c5aa0;
        font-size: 1.2em;
    }
</style>
""", unsafe_allow_html=True)

# ===== CARREGA DADOS =====
BASE = Path(".")
CRUZAMENTO_PATH = BASE / "saida" / "modulo3" / "cruzamento.xlsx"

@st.cache_data
def load_data():
    df = pd.read_excel(CRUZAMENTO_PATH)
    # Converte Latitude e Longitude para float
    df['Latitude'] = pd.to_numeric(df['Latitude'], errors='coerce')
    df['Longitude'] = pd.to_numeric(df['Longitude'], errors='coerce')
    return df

print("Carregando dados...")
df = load_data()
print("✓ Dados carregados")

# ===== CABEÇALHO =====
st.markdown('<p class="title-custom">📊 Análise de Escolas do Piauí</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle-custom">Dashboard Interativo - Escolas, Municípios e Servidores</p>', unsafe_allow_html=True)

# ===== SIDEBAR - FILTROS =====
st.sidebar.markdown("## 🔍 Filtros")

# Filtro por Região
regioes = sorted(df['Região'].dropna().unique().tolist())
regiao_selecionada = st.sidebar.multiselect(
    "Selecione Região(ões):",
    options=regioes,
    default=regioes,
    key="regiao_filter"
)

# Filtro por Dependência
dependencias = sorted(df['Dependência'].dropna().unique().tolist())
dependencia_selecionada = st.sidebar.multiselect(
    "Selecione Dependência(s):",
    options=dependencias,
    default=dependencias,
    key="dependencia_filter"
)

# Aplicar filtros
df_filtrado = df[
    (df['Região'].isin(regiao_selecionada)) &
    (df['Dependência'].isin(dependencia_selecionada))
].copy()

st.sidebar.markdown(f"### 📈 Dados Filtrados: {len(df_filtrado)} registros")

# ===== SEÇÃO DE KPIs =====
st.markdown("---")
st.markdown("## 📊 KPIs Principais")

# Calcula métricas
total_escolas = df_filtrado['Nome_Escola'].nunique()
total_matriculas = df_filtrado['Matrículas'].sum()
total_servidores = df_filtrado['CPF'].nunique()

# Exibe KPIs em colunas
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="🏫 Total de Escolas",
        value=f"{total_escolas:,}",
        delta=f"{total_escolas} escolas únicas",
    )

with col2:
    st.metric(
        label="👥 Total de Matrículas",
        value=f"{total_matriculas:,}",
        delta=f"{total_matriculas} alunos",
    )

with col3:
    st.metric(
        label="👔 Total de Servidores",
        value=f"{total_servidores:,}",
        delta=f"{total_servidores} funcionários",
    )

# ===== SEÇÃO DE MAPA =====
st.markdown("---")
st.markdown("## 🗺️ Mapa Interativo")

# Prepara dados para o mapa (remove linhas sem coordenadas)
df_mapa = df_filtrado.dropna(subset=['Latitude', 'Longitude'])

if len(df_mapa) > 0:
    # Centro do mapa (média das coordenadas)
    centro_lat = df_mapa['Latitude'].mean()
    centro_lon = df_mapa['Longitude'].mean()
    
    # Cria mapa
    mapa = folium.Map(
        location=[centro_lat, centro_lon],
        zoom_start=7,
        tiles='OpenStreetMap'
    )
    
    # Adiciona marcadores
    for idx, row in df_mapa.iterrows():
        try:
            lat = float(row['Latitude'])
            lon = float(row['Longitude'])
            
            # Cor baseada na dependência
            cor_map = {
                'Federal': 'blue',
                'Estadual': 'green',
                'Municipal': 'red',
                'Privada': 'orange'
            }
            cor = cor_map.get(row['Dependência'], 'gray')
            
            # Popup com informações
            popup_text = f"""
            <b>{row['Nome_Escola']}</b><br>
            Município: {row['Município_x']}<br>
            Dependência: {row['Dependência']}<br>
            Matrículas: {row['Matrículas']}<br>
            Região: {row['Região']}
            """
            
            folium.CircleMarker(
                location=[lat, lon],
                radius=5,
                popup=folium.Popup(popup_text, max_width=300),
                color=cor,
                fill=True,
                fillColor=cor,
                fillOpacity=0.7,
                weight=2
            ).add_to(mapa)
        except (ValueError, TypeError):
            continue
    
    # Adiciona legenda
    legenda_html = '''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 180px; height: 200px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:14px; padding: 10px">
    <p style="margin: 0; font-weight: bold;">Legenda</p>
    <p style="margin: 5px 0;"><i class="fa fa-circle" style="color:blue"></i> Federal</p>
    <p style="margin: 5px 0;"><i class="fa fa-circle" style="color:green"></i> Estadual</p>
    <p style="margin: 5px 0;"><i class="fa fa-circle" style="color:red"></i> Municipal</p>
    <p style="margin: 5px 0;"><i class="fa fa-circle" style="color:orange"></i> Privada</p>
    </div>
    '''
    mapa.get_root().html.add_child(folium.Element(legenda_html))
    
    # Exibe mapa
    st_folium(mapa, width=1400, height=600)
else:
    st.warning("⚠️ Nenhuma escola com coordenadas válidas para exibir no mapa.")

# ===== SEÇÃO DE TABELAS ANALÍTICAS =====
st.markdown("---")
st.markdown("## 📋 Análises por Agrupamento")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Escolas por Região")
    escolas_por_regiao = df_filtrado.groupby('Região').agg({
        'Nome_Escola': 'nunique',
        'Matrículas': 'sum',
        'CPF': 'nunique'
    }).rename(columns={
        'Nome_Escola': 'Quantidade de Escolas',
        'Matrículas': 'Total de Matrículas',
        'CPF': 'Total de Servidores'
    }).reset_index()
    st.dataframe(escolas_por_regiao, use_container_width=True)

with col2:
    st.markdown("### Escolas por Dependência")
    escolas_por_dependencia = df_filtrado.groupby('Dependência').agg({
        'Nome_Escola': 'nunique',
        'Matrículas': 'sum',
        'CPF': 'nunique'
    }).rename(columns={
        'Nome_Escola': 'Quantidade de Escolas',
        'Matrículas': 'Total de Matrículas',
        'CPF': 'Total de Servidores'
    }).reset_index()
    st.dataframe(escolas_por_dependencia, use_container_width=True)

# ===== SEÇÃO DE DADOS DETALHADOS =====
st.markdown("---")
st.markdown("## 📊 Dados Detalhados")

# Colunas principais para exibição
colunas_display = [
    'Nome_Escola', 'Município_x', 'Região', 'Dependência',
    'Matrículas', 'Latitude', 'Longitude', 'Nome', 'Cargo'
]

colunas_existentes = [col for col in colunas_display if col in df_filtrado.columns]

st.dataframe(
    df_filtrado[colunas_existentes],
    use_container_width=True,
    height=400
)

# ===== DOWNLOAD DE DADOS =====
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    csv = df_filtrado.to_csv(index=False, encoding='utf-8')
    st.download_button(
        label="📥 Baixar Dados (CSV)",
        data=csv,
        file_name="escolas_filtradas.csv",
        mime="text/csv"
    )

with col2:
    with pd.ExcelWriter(index=False) as writer:
        excel_buffer = pd.io.excel.ExcelWriter(index=False)
    
    excel_buffer_bytes = None
    try:
        import io
        excel_buffer = io.BytesIO()
        with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
            df_filtrado.to_excel(writer, sheet_name='Dados', index=False)
        excel_buffer.seek(0)
        excel_buffer_bytes = excel_buffer.getvalue()
        
        st.download_button(
            label="📥 Baixar Dados (Excel)",
            data=excel_buffer_bytes,
            file_name="escolas_filtradas.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    except:
        st.info("Excel export não disponível")

# ===== RODAPÉ =====
st.markdown("---")
st.markdown("""
<center>
    <p style="font-size: 0.9em; color: #666;">
    Dashboard criado com Streamlit • Dados: Escolas, Municípios e Servidores do Piauí
    </p>
</center>
""", unsafe_allow_html=True)
