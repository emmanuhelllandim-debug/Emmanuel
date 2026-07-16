from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuração
BASE = Path(".")
SAIDA = BASE / "saida" / "modulo3"
GRAFICOS = SAIDA / "graficos"
GRAFICOS.mkdir(parents=True, exist_ok=True)

# Configurar estilo dos gráficos
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

print("=" * 80)
print("CARREGANDO DADOS")
print("=" * 80)

# Carregar o arquivo de cruzamento
cruzamento = pd.read_excel(SAIDA / "cruzamento.xlsx")

print(f"\n✓ Arquivo cruzamento.xlsx carregado: {len(cruzamento)} linhas")
print(f"✓ Colunas disponíveis: {list(cruzamento.columns)}")

# ==========================
# AGRUPAMENTO 1: Região + Matrículas
# ==========================
print("\n" + "=" * 80)
print("AGRUPAMENTO 1: REGIÃO + MATRÍCULAS")
print("=" * 80)

# Agrupar por Região e somar Matrículas
matriculas_por_regiao = cruzamento.groupby('Região')['Matrículas'].sum().reset_index()
matriculas_por_regiao = matriculas_por_regiao.sort_values('Matrículas', ascending=False)

print("\n📊 Matrículas por Região:")
print(matriculas_por_regiao.to_string(index=False))
print(f"\nTotal de matrículas: {matriculas_por_regiao['Matrículas'].sum()}")

# Salvar em Excel
arquivo_regiao = GRAFICOS / "matriculas_por_regiao.xlsx"
matriculas_por_regiao.to_excel(arquivo_regiao, index=False)
print(f"✓ Arquivo salvo: {arquivo_regiao}")

# Criar gráfico
fig, ax = plt.subplots(figsize=(12, 6))
cores = sns.color_palette("husl", len(matriculas_por_regiao))
barras = ax.bar(matriculas_por_regiao['Região'], matriculas_por_regiao['Matrículas'], color=cores)

# Adicionar valores nas barras
for barra in barras:
    altura = barra.get_height()
    ax.text(barra.get_x() + barra.get_width()/2., altura,
            f'{int(altura):,}'.replace(',', '.'),
            ha='center', va='bottom', fontweight='bold')

ax.set_xlabel('Região', fontsize=12, fontweight='bold')
ax.set_ylabel('Total de Matrículas', fontsize=12, fontweight='bold')
ax.set_title('Total de Matrículas por Região', fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

grafico_regiao = GRAFICOS / "matriculas_por_regiao.png"
plt.savefig(grafico_regiao, dpi=300, bbox_inches='tight')
print(f"✓ Gráfico salvo: {grafico_regiao}")
plt.close()

# ==========================
# AGRUPAMENTO 2: Dependência + Contagem de Escolas
# ==========================
print("\n" + "=" * 80)
print("AGRUPAMENTO 2: DEPENDÊNCIA + CONTAGEM DE ESCOLAS")
print("=" * 80)

# Agrupar por Dependência e contar escolas (usando Nome_Escola)
# Precisamos contar linhas únicas de escolas por dependência
escolas_por_dependencia = cruzamento.groupby('Dependência')['Nome_Escola'].nunique().reset_index()
escolas_por_dependencia.columns = ['Dependência', 'Quantidade de Escolas']
escolas_por_dependencia = escolas_por_dependencia.sort_values('Quantidade de Escolas', ascending=False)

print("\n📊 Quantidade de Escolas por Dependência:")
print(escolas_por_dependencia.to_string(index=False))
print(f"\nTotal de escolas (únicas): {escolas_por_dependencia['Quantidade de Escolas'].sum()}")

# Salvar em Excel
arquivo_dependencia = GRAFICOS / "escolas_por_dependencia.xlsx"
escolas_por_dependencia.to_excel(arquivo_dependencia, index=False)
print(f"✓ Arquivo salvo: {arquivo_dependencia}")

# Criar gráfico
fig, ax = plt.subplots(figsize=(12, 6))
cores = sns.color_palette("Set2", len(escolas_por_dependencia))
barras = ax.bar(escolas_por_dependencia['Dependência'], 
                escolas_por_dependencia['Quantidade de Escolas'], 
                color=cores)

# Adicionar valores nas barras
for barra in barras:
    altura = barra.get_height()
    ax.text(barra.get_x() + barra.get_width()/2., altura,
            f'{int(altura)}',
            ha='center', va='bottom', fontweight='bold', fontsize=12)

ax.set_xlabel('Dependência', fontsize=12, fontweight='bold')
ax.set_ylabel('Quantidade de Escolas', fontsize=12, fontweight='bold')
ax.set_title('Quantidade de Escolas por Dependência', fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

grafico_dependencia = GRAFICOS / "escolas_por_dependencia.png"
plt.savefig(grafico_dependencia, dpi=300, bbox_inches='tight')
print(f"✓ Gráfico salvo: {grafico_dependencia}")
plt.close()

# ==========================
# Resumo Final
# ==========================
print("\n" + "=" * 80)
print("RESUMO FINAL")
print("=" * 80)

print(f"\n📁 Pasta de saída: {GRAFICOS}")
print(f"\n📊 Agrupamento 1 - Matrículas por Região:")
print(f"   ✓ Excel: matriculas_por_regiao.xlsx")
print(f"   ✓ Gráfico: matriculas_por_regiao.png")

print(f"\n📊 Agrupamento 2 - Escolas por Dependência:")
print(f"   ✓ Excel: escolas_por_dependencia.xlsx")
print(f"   ✓ Gráfico: escolas_por_dependencia.png")

print(f"\n✅ Processo finalizado com sucesso!")
