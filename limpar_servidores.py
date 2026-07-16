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

# Ler arquivo servidores
df = pd.read_excel('servidores_piaui_suja.xlsx')

print("Limpando dados da planilha servidores_piaui_suja.xlsx...\n")

# Limpar coluna Nome
print("1. Limpando Nome...")
df['Nome'] = df['Nome'].apply(limpar_texto).apply(padronizar_titulo)

# Limpar coluna Cargo
print("2. Limpando Cargo (Title Case)...")
df['Cargo'] = df['Cargo'].apply(limpar_texto).apply(padronizar_titulo)

# Limpar coluna Lotação
print("3. Limpando Lotação (Title Case)...")
df['Lotação'] = df['Lotação'].apply(limpar_texto).apply(padronizar_titulo)

# Padronizar coluna Situação
print("4. Padronizando Situação (Title Case)...")
print("   ANTES:")
for val in sorted(df['Situação'].unique()):
    print(f"     '{val}'")

df['Situação'] = df['Situação'].apply(padronizar_titulo)

print("   DEPOIS:")
for val in sorted(df['Situação'].unique()):
    print(f"     '{val}'")

# Salvar arquivo limpo
df.to_excel('servidores_piaui_limpo.xlsx', index=False)

print("\n✓ Arquivo salvo como: servidores_piaui_limpo.xlsx")
print(f"  Total de linhas: {len(df)}")
