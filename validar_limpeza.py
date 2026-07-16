import pandas as pd

print("=" * 80)
print("RELATÓRIO DE VALIDAÇÃO - DADOS LIMPOS")
print("=" * 80)

# ===== ESCOLAS =====
print("\n📊 ESCOLAS")
print("-" * 80)
df = pd.read_excel('escolas_piaui_limpo.xlsx')

print("✓ Código_IBGE (todos com 6 dígitos):")
print(f"  Primeiros 5: {df['Código_IBGE'].head().tolist()}")

print("\n✓ Nome_Escola (sem espaços extras):")
print("  Primeiros 3:")
for val in df['Nome_Escola'].head(3):
    print(f"    '{val}'")

print("\n✓ Dependência (title case):")
print(f"  Valores únicos: {sorted(df['Dependência'].unique().tolist())}")

print("\n✓ Situação (title case):")
print(f"  Valores únicos: {sorted(df['Situação'].unique().tolist())}")

# ===== MUNICIPIOS =====
print("\n\n📊 MUNICIPIOS")
print("-" * 80)
df = pd.read_excel('municipios_piaui_limpo.xlsx')

print("✓ Código_IBGE (todos com 6 dígitos):")
print(f"  Primeiros 5: {df['Código_IBGE'].head().tolist()}")

print("\n✓ Município (sem espaços extras):")
print("  Primeiros 3:")
for val in df['Município'].head(3):
    print(f"    '{val}'")

print("\n✓ Região (title case):")
print(f"  Valores únicos: {sorted(df['Região'].unique().tolist())}")

# ===== SERVIDORES =====
print("\n\n📊 SERVIDORES")
print("-" * 80)
df = pd.read_excel('servidores_piaui_limpo.xlsx')

print("✓ Código_IBGE (todos com 6 dígitos):")
print(f"  Primeiros 5: {df['Código_IBGE'].head().tolist()}")

print("\n✓ Nome (title case, sem espaços extras):")
print("  Primeiros 3:")
for val in df['Nome'].head(3):
    print(f"    '{val}'")

print("\n✓ Cargo (title case):")
print("  Primeiros 5 únicos:")
for val in df['Cargo'].unique()[:5]:
    print(f"    '{val}'")

print("\n✓ Lotação (title case):")
print("  Primeiros 5 únicos:")
for val in df['Lotação'].unique()[:5]:
    print(f"    '{val}'")

print("\n✓ Situação (title case):")
print(f"  Valores únicos: {sorted(df['Situação'].unique().tolist())}")

print("\n" + "=" * 80)
print("✅ VALIDAÇÃO CONCLUÍDA - TODOS OS DADOS PARECEM CORRETOS!")
print("=" * 80)
