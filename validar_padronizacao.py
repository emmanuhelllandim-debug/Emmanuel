import pandas as pd

arquivos = ['escolas_piaui_limpo.xlsx', 'municipios_piaui_limpo.xlsx', 'servidores_piaui_limpo.xlsx']

for arquivo in arquivos:
    df = pd.read_excel(arquivo)
    df["Código_IBGE"] = df["Código_IBGE"].astype(str)
    print(f'\n{arquivo}:')
    print(f'  Total de linhas: {len(df)}')
    print(f'  Códigos IBGE únicos: {df["Código_IBGE"].nunique()}')
    print(f'  Todos têm 6 dígitos? {(df["Código_IBGE"].str.len() == 6).all()}')
    print(f'  Tipo de dados: {df["Código_IBGE"].dtype}')
    print(f'  Primeiros 5: {df["Código_IBGE"].head().tolist()}')
