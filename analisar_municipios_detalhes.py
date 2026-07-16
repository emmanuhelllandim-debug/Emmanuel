import pandas as pd

df = pd.read_excel('municipios_piaui_suja.xlsx')

print("=" * 70)
print("ANÁLISE - PLANILHA MUNICIPIOS")
print("=" * 70)

print("\nColunas:", list(df.columns))

print("\n" + "=" * 70)
print("COLUNA: Município")
print("=" * 70)
print("Tipo de dados:", df['Município'].dtype)
print("Primeiros 12 valores:")
for i, val in enumerate(df['Município']):
    print(f"  {i}: '{val}'")

print("\n" + "=" * 70)
print("COLUNA: População")
print("=" * 70)
print("Tipo de dados:", df['População'].dtype)
print("Primeiros 12 valores:")
for i, val in enumerate(df['População']):
    print(f"  {i}: {repr(val)}")
