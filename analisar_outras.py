import pandas as pd

print("=" * 70)
print("MUNICIPIOS")
print("=" * 70)
df_municipios = pd.read_excel('municipios_piaui_suja.xlsx')
print("Colunas:", list(df_municipios.columns))
print("\nPrimeiras 5 linhas:")
print(df_municipios.head())

print("\n" + "=" * 70)
print("SERVIDORES")
print("=" * 70)
df_servidores = pd.read_excel('servidores_piaui_suja.xlsx')
print("Colunas:", list(df_servidores.columns))
print("\nPrimeiras 5 linhas:")
print(df_servidores.head())
print("\nValores únicos em Situação:")
for val in df_servidores['Situação'].unique():
    print(f"  '{val}'")
