import pandas as pd

def limpar_nome_escola(valor):
    """Remove espaços antes e depois do nome"""
    if pd.isna(valor):
        return valor
    return str(valor).strip()

def padronizar_titulo(valor):
    """Padroniza para Title Case (primeira letra maiúscula)"""
    if pd.isna(valor):
        return valor
    return str(valor).strip().title()

# Ler arquivo
df = pd.read_excel('escolas_piaui_suja.xlsx')

print("Limpando dados da planilha escolas_piaui_suja.xlsx...\n")

# ===== COLUNA: Nome_Escola =====
print("1. Limpando Nome_Escola (removendo espaços)...")
print("   ANTES (primeiros 5):")
for val in df['Nome_Escola'].head().tolist():
    print(f"     '{val}'")

df['Nome_Escola'] = df['Nome_Escola'].apply(limpar_nome_escola)

print("   DEPOIS (primeiros 5):")
for val in df['Nome_Escola'].head().tolist():
    print(f"     '{val}'")

# ===== COLUNA: Dependência =====
print("\n2. Padronizando Dependência (Title Case)...")
print("   ANTES:")
for val in sorted(df['Dependência'].unique()):
    print(f"     '{val}'")

df['Dependência'] = df['Dependência'].apply(padronizar_titulo)

print("   DEPOIS:")
for val in sorted(df['Dependência'].unique()):
    print(f"     '{val}'")

# ===== COLUNA: Situação =====
print("\n3. Padronizando Situação (Title Case)...")
print("   ANTES:")
for val in sorted(df['Situação'].unique()):
    print(f"     '{val}'")

df['Situação'] = df['Situação'].apply(padronizar_titulo)

print("   DEPOIS:")
for val in sorted(df['Situação'].unique()):
    print(f"     '{val}'")

# Salvar arquivo limpo
df.to_excel('escolas_piaui_limpo.xlsx', index=False)

print("\n✓ Arquivo salvo como: escolas_piaui_limpo.xlsx")
print(f"  Total de linhas: {len(df)}")
