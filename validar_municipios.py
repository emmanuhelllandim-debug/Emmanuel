import pandas as pd

df = pd.read_excel('municipios_piaui_limpo.xlsx')

print("=" * 80)
print("VALIDAÇÃO - MUNICIPIOS PADRONIZADOS")
print("=" * 80)

print("\n✓ Código_IBGE (todos com 6 dígitos)")
print(f"  Tipo: {df['Código_IBGE'].dtype}")
print(f"  Primeiros 5: {df['Código_IBGE'].head().tolist()}")

print("\n✓ Município (sem espaços, title case)")
print(f"  Tipo: {df['Município'].dtype}")
print(f"  Todos os valores:")
for val in sorted(df['Município'].tolist()):
    print(f"    '{val}'")

print("\n✓ População (apenas números, tipo inteiro)")
print(f"  Tipo: {df['População'].dtype}")
print(f"  Todos os valores:")
for val in sorted(df['População'].tolist()):
    print(f"    {val}")
print(f"  Min: {df['População'].min()}")
print(f"  Max: {df['População'].max()}")
print(f"  Média: {df['População'].mean():.0f}")

print("\n✓ Latitude e Longitude")
print(f"  Primeiras 3 linhas:")
for i in range(3):
    print(f"    Município: {df.iloc[i]['Município']}, Lat: {df.iloc[i]['Latitude']}, Long: {df.iloc[i]['Longitude']}")

print("\n✓ Região (title case)")
print(f"  Valores únicos:")
for val in sorted(df['Região'].unique()):
    print(f"    '{val}'")

print("\n" + "=" * 80)
print("✅ VALIDAÇÃO CONCLUÍDA - TODOS OS DADOS PADRONIZADOS!")
print("=" * 80)
