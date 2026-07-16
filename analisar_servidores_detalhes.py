import pandas as pd

df = pd.read_excel('servidores_piaui_suja.xlsx')

print("=" * 70)
print("ANÁLISE - PLANILHA SERVIDORES")
print("=" * 70)

print("\nColunas:", list(df.columns))

print("\n" + "=" * 70)
print("COLUNA: Admissão")
print("=" * 70)
print("Tipo de dados:", df['Admissão'].dtype)
print("Primeiros 10 valores:")
for i, val in enumerate(df['Admissão'].head(10)):
    print(f"  {i}: {repr(val)} (tipo: {type(val).__name__})")

print("\n" + "=" * 70)
print("COLUNA: CPF")
print("=" * 70)
print("Tipo de dados:", df['CPF'].dtype)
print("Primeiros 10 valores:")
for i, val in enumerate(df['CPF'].head(10)):
    print(f"  {i}: {repr(val)}")

print("\n" + "=" * 70)
print("COLUNA: Remuneração")
print("=" * 70)
print("Tipo de dados:", df['Remuneração'].dtype)
print("Primeiros 10 valores:")
for i, val in enumerate(df['Remuneração'].head(10)):
    print(f"  {i}: {repr(val)}")
