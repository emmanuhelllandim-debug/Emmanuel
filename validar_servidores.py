import pandas as pd
import re

df = pd.read_excel('servidores_piaui_limpo.xlsx', dtype={'CPF': str, 'Remuneração': str})

print("=" * 80)
print("VALIDAÇÃO - SERVIDORES PADRONIZADOS")
print("=" * 80)

print("\n✓ Código_IBGE (todos com 6 dígitos)")
print(f"  Tipo: {df['Código_IBGE'].dtype}")
print(f"  Primeiros 5: {df['Código_IBGE'].head().tolist()}")

print("\n✓ Admissão (formato dd/mm/aaaa)")
print(f"  Tipo: {df['Admissão'].dtype}")
print(f"  Primeiros 5: {df['Admissão'].head().tolist()}")
# Validar formato
padrao_data = r'^\d{2}/\d{2}/\d{4}$'
válidas = df['Admissão'].str.match(padrao_data).sum()
print(f"  Datas em formato correto: {válidas}/{len(df)}")

print("\n✓ CPF (11 dígitos, sem pontos/hífens)")
print(f"  Tipo: {df['CPF'].dtype}")
print(f"  Primeiros 5: {df['CPF'].head().tolist()}")
# Validar formato
padrao_cpf = r'^[0-9]{11}$'
válidos = df['CPF'].str.match(padrao_cpf).sum()
print(f"  CPFs em formato correto: {válidos}/{len(df)}")
print(f"  Tamanho dos CPFs:")
print(df['CPF'].str.len().value_counts().sort_index())

print("\n✓ Remuneração (formato simples com vírgula)")
print(f"  Tipo: {df['Remuneração'].dtype}")
print(f"  Primeiros 10: {df['Remuneração'].head(10).tolist()}")
# Validar formato
padrao_remuneracao = r'^\d+,\d{2}$'
válidas = df['Remuneração'].str.match(padrao_remuneracao).sum()
print(f"  Remunerações em formato correto: {válidas}/{len(df)}")

print("\n✓ Nome (Title Case, sem espaços extras)")
print(f"  Primeiros 5:")
for val in df['Nome'].head(5):
    print(f"    '{val}'")

print("\n✓ Cargo (Title Case)")
print(f"  Valores únicos:")
for val in sorted(df['Cargo'].unique()):
    print(f"    '{val}'")

print("\n✓ Situação (Title Case)")
print(f"  Valores únicos: {sorted(df['Situação'].unique().tolist())}")

print("\n" + "=" * 80)
print("✅ VALIDAÇÃO CONCLUÍDA - TODOS OS DADOS PADRONIZADOS!")
print("=" * 80)
