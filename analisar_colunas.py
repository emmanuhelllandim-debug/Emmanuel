import pandas as pd

df = pd.read_excel('escolas_piaui_suja.xlsx')

print("=" * 70)
print("COLUNA: Nome_Escola")
print("=" * 70)
print("Primeiros 10 valores:")
for i, val in enumerate(df['Nome_Escola'].head(10)):
    print(f"  {i}: '{val}'")

print("\n" + "=" * 70)
print("COLUNA: Dependência")
print("=" * 70)
print("Valores únicos:")
for val in df['Dependência'].unique():
    print(f"  '{val}'")

print("\n" + "=" * 70)
print("COLUNA: Situação")
print("=" * 70)
print("Valores únicos:")
for val in df['Situação'].unique():
    print(f"  '{val}'")
