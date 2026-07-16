from pathlib import Path
from datetime import datetime
import pandas as pd
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib import colors

# ===== CONFIGURAÇÕES =====
BASE = Path(".")
SAIDA = BASE / "saida" / "modulo3"
SAIDA.mkdir(parents=True, exist_ok=True)

PDF_PATH = SAIDA / "relatorio.pdf"
CRUZAMENTO_PATH = SAIDA / "cruzamento.xlsx"
GRAFICOS_DIR = SAIDA / "graficos"

# ===== CARREGA DADOS =====
print("Carregando dados para o relatório...")
cruzamento = pd.read_excel(CRUZAMENTO_PATH)

# Lista de gráficos
graficos = [
    GRAFICOS_DIR / "escolas_por_dependencia.png",
    GRAFICOS_DIR / "matriculas_por_regiao.png",
]

# ===== CONFIGURAÇÃO DE ESTILOS =====
styles = getSampleStyleSheet()

# Estilo para título
titulo_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#1a3a52'),
    spaceAfter=12,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

# Estilo para subtítulos
subtitulo_style = ParagraphStyle(
    'CustomSubtitle',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#2c5aa0'),
    spaceAfter=10,
    alignment=TA_LEFT,
    fontName='Helvetica-Bold'
)

# Estilo para texto corpo
corpo_style = ParagraphStyle(
    'CustomBody',
    parent=styles['BodyText'],
    fontSize=11,
    alignment=TA_JUSTIFY,
    spaceAfter=8,
)

# ===== CRIAR DOCUMENTO PDF =====
mm = cm * 0.4  # milímetros

doc = SimpleDocTemplate(
    str(PDF_PATH),
    pagesize=A4,
    rightMargin=15*mm,
    leftMargin=15*mm,
    topMargin=15*mm,
    bottomMargin=15*mm
)

# Armazena elementos do documento
elements = []

# ===== PÁGINA DE TÍTULO =====
elements.append(Spacer(1, 1*inch))

title = Paragraph("RELATÓRIO DE ANÁLISE", titulo_style)
elements.append(title)

subtitle = Paragraph("Escolas, Municípios e Servidores do Piauí", subtitulo_style)
elements.append(subtitle)

elements.append(Spacer(1, 0.3*inch))

# Informações de data e fonte
hoje = datetime.now().strftime("%d de %B de %Y").replace(
    "January", "Janeiro"
).replace(
    "February", "Fevereiro"
).replace(
    "March", "Março"
).replace(
    "April", "Abril"
).replace(
    "May", "Maio"
).replace(
    "June", "Junho"
).replace(
    "July", "Julho"
).replace(
    "August", "Agosto"
).replace(
    "September", "Setembro"
).replace(
    "October", "Outubro"
).replace(
    "November", "Novembro"
).replace(
    "December", "Dezembro"
)

info_text = f"""
<b>Data do Relatório:</b> {hoje}<br/>
<b>Fonte dos Dados:</b> Bases de dados públicas de Escolas, Municípios e Servidores do Estado do Piauí<br/>
<b>Total de Registros Analisados:</b> {len(cruzamento)} linhas
"""

elements.append(Paragraph(info_text, corpo_style))
elements.append(PageBreak())

# ===== SEÇÃO DE LIMITAÇÕES CONHECIDAS =====
elements.append(Paragraph("Limitações Conhecidas", subtitulo_style))

limitacoes = """
<b>1. Cobertura de Dados:</b> Os dados de servidores podem não estar completos para todas as escolas, 
resultando em registros com valores ausentes (NaN) em colunas relacionadas a servidores.<br/>
<br/>
<b>2. Correspondência de Códigos IBGE:</b> Nem todos os registros de escolas possuem um município correspondente 
na base de dados de municípios, resultando em perda de registros durante operações de merge inner.<br/>
<br/>
<b>3. Atualização dos Dados:</b> Os dados refletem o estado das bases no momento da coleta e podem estar 
desatualizados em relação à situação real atual.<br/>
<br/>
<b>4. Qualidade dos Dados:</b> Possíveis inconsistências nos dados originais não foram corrigidas automaticamente, 
recomenda-se validação manual de registros críticos.<br/>
<br/>
<b>5. Valores Ausentes:</b> Alguns campos podem conter valores nulos ou vazios, especialmente em atributos opcionais 
de servidores e informações complementares de municípios.
"""

elements.append(Paragraph(limitacoes, corpo_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(PageBreak())

# ===== SEÇÃO DE TABELAS DE AGRUPAMENTO =====
elements.append(Paragraph("Tabelas de Agrupamentos", subtitulo_style))
elements.append(Spacer(1, 0.2*inch))

# Resumo estatístico
resumo_text = f"""
<b>Resumo do Cruzamento de Dados:</b><br/>
Total de linhas na tabela consolidada: <b>{len(cruzamento)}</b><br/>
Total de colunas: <b>{len(cruzamento.columns)}</b>
"""
elements.append(Paragraph(resumo_text, corpo_style))
elements.append(Spacer(1, 0.2*inch))

# Tabela de primeiras linhas do cruzamento
dados_tabela = []
colunas = list(cruzamento.columns)

# Limita a 8 colunas e 10 linhas para caber no relatório
colunas_display = colunas[:8]
dados_tabela.append([Paragraph(f"<b>{col}</b>", styles['Normal']) for col in colunas_display])

for idx, row in cruzamento.head(10).iterrows():
    row_data = []
    for col in colunas_display:
        valor = row[col]
        # Converte para string e limita tamanho
        valor_str = str(valor)[:30] if valor is not None else "—"
        row_data.append(Paragraph(valor_str, styles['Normal']))
    dados_tabela.append(row_data)

# Cria tabela
tabela = Table(dados_tabela, colWidths=[1.2*cm] * len(colunas_display))
tabela.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5aa0')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
    ('FONTSIZE', (0, 1), (-1, -1), 8),
]))

elements.append(tabela)
elements.append(Spacer(1, 0.2*inch))
elements.append(Paragraph(f"<i>Mostrando os 10 primeiros registros de {len(cruzamento)} total</i>", styles['Normal']))
elements.append(PageBreak())

# ===== SEÇÃO DE GRÁFICOS =====
elements.append(Paragraph("Gráficos de Análise", subtitulo_style))
elements.append(Spacer(1, 0.2*inch))

for grafico_path in graficos:
    if grafico_path.exists():
        # Extrai nome do gráfico
        nome_grafico = grafico_path.stem.replace('_', ' ').title()
        elements.append(Paragraph(f"<b>{nome_grafico}</b>", styles['Heading3']))
        elements.append(Spacer(1, 0.1*inch))
        
        # Adiciona imagem
        try:
            img = Image(str(grafico_path), width=6.5*inch, height=4*inch)
            elements.append(img)
            elements.append(Spacer(1, 0.2*inch))
        except Exception as e:
            elements.append(Paragraph(f"<i>Erro ao carregar imagem: {e}</i>", styles['Normal']))
            elements.append(Spacer(1, 0.1*inch))
    else:
        print(f"⚠ Gráfico não encontrado: {grafico_path}")

# ===== RODAPÉ =====
elements.append(Spacer(1, 0.3*inch))
elements.append(Paragraph(
    "<i>Relatório gerado automaticamente pelo sistema de análise de dados do Piauí</i>",
    ParagraphStyle('Footer', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER, textColor=colors.grey)
))

# ===== GERA PDF =====
print("\nGerando PDF...")
try:
    doc.build(elements)
    print(f"✓ Relatório salvo com sucesso em: {PDF_PATH}")
    print(f"✓ Tamanho do arquivo: {PDF_PATH.stat().st_size / 1024:.2f} KB")
except Exception as e:
    print(f"✗ Erro ao gerar PDF: {e}")
    raise
