import pandas as pd

# Ler original para ver o problema
df_orig = pd.read_excel('servidores_piaui_suja.xlsx')
print("TODOS OS CPFs:")
for i, val in enumerate(df_orig['CPF']):
    sem_formato = str(val).replace('.', '').replace('-', '')
    print(f"  Linha {i}: '{val}' -> '{sem_formato}' ({len(sem_formato)} dígitos)")
    if len(sem_formato) != 11:
        print(f"    ⚠️ PROBLEMA!")

print("\nVerificando no arquivo limpo:")
df_limpo = pd.read_excel('servidores_piaui_limpo.xlsx')
for i, val in enumerate(df_limpo['CPF']):
    print(f"  Linha {i}: '{val}' ({len(str(val))} dígitos)")
    if len(str(val)) != 11:
        print(f"    ⚠️ PROBLEMA!")
