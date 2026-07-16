import pandas as pd

def limpar_texto(valor):
    """Remove espaços extras antes e depois"""
    if pd.isna(valor):
        return valor
    return str(valor).strip()

def padronizar_titulo(valor):
    """Padroniza para Title Case"""
    if pd.isna(valor):
        return valor
    return str(valor).strip().title()

# Ler arquivo municipios
df = pd.read_excel('municipios_piaui_suja.xlsx')

print("Limpando dados da planilha municipios_piaui_suja.xlsx...\n")

# Limpar coluna Município
print("1. Limpando Município...")
df['Município'] = df['Município'].apply(limpar_texto)

# Padronizar coluna Região
print("2. Padronizando Região (Title Case)...")
print("   ANTES:")
for val in sorted(df['Região'].unique()):
    print(f"     '{val}'")

df['Região'] = df['Região'].apply(padronizar_titulo)

print("   DEPOIS:")
for val in sorted(df['Região'].unique()):
    print(f"     '{val}'")

# Salvar arquivo limpo
df.to_excel('municipios_piaui_limpo.xlsx', index=False)

print("\n✓ Arquivo salvo como: municipios_piaui_limpo.xlsx")
print(f"  Total de linhas: {len(df)}")
