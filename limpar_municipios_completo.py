import pandas as pd
import re

def padronizar_codigo_ibge(valor):
    """Padroniza o código IBGE para o formato correto (6 dígitos)"""
    if pd.isna(valor):
        return valor
    
    valor_str = str(valor).strip().replace(' ', '').replace(',', '.')
    
    if '.' in valor_str:
        partes = valor_str.split('.')
        if len(partes) == 2:
            parte1 = partes[0].strip()
            parte2 = partes[1].strip()
            
            if len(parte2) < 3:
                valor_str = parte1 + parte2.ljust(3, '0')
            else:
                valor_str = parte1 + parte2
    else:
        if valor_str.endswith('.0'):
            valor_str = valor_str[:-2]
    
    valor_str = re.sub(r'\D', '', valor_str)
    valor_str = valor_str.zfill(6)
    
    if len(valor_str) > 6:
        valor_str = valor_str[:6]
    
    return valor_str

def limpar_texto(valor):
    """Remove espaços extras"""
    if pd.isna(valor):
        return valor
    return str(valor).strip()

def padronizar_titulo(valor):
    """Padroniza para Title Case"""
    if pd.isna(valor):
        return valor
    return str(valor).strip().title()

def padronizar_populacao(valor):
    """Remove tudo que não é número"""
    if pd.isna(valor):
        return valor
    
    valor_str = str(valor).strip()
    # Remove tudo que não é dígito
    valor_str = re.sub(r'\D', '', valor_str)
    return valor_str

print("=" * 80)
print("LIMPEZA - MUNICIPIOS (Município e População)")
print("=" * 80)

df = pd.read_excel('municipios_piaui_suja.xlsx')

print("\n📊 Processando: MUNICIPIOS")
print("-" * 80)

# Padronizar IBGE
print("\n1. Padronizando Código_IBGE (6 dígitos)...")
df['Código_IBGE'] = df['Código_IBGE'].apply(padronizar_codigo_ibge)

# Limpar Município
print("2. Limpando Município (sem espaços extras, title case)...")
print("   ANTES (primeiros 5):")
for val in df['Município'].head(5):
    print(f"     '{val}'")

df['Município'] = df['Município'].apply(limpar_texto).apply(padronizar_titulo)

print("   DEPOIS (primeiros 5):")
for val in df['Município'].head(5):
    print(f"     '{val}'")

# Padronizar População
print("\n3. Padronizando População (apenas números)...")
print("   ANTES:")
for val in df['População']:
    print(f"     '{val}'")

df['População'] = df['População'].apply(padronizar_populacao)

print("   DEPOIS:")
for val in df['População']:
    print(f"     '{val}'")

# Padronizar Região
print("\n4. Padronizando Região (title case)...")
df['Região'] = df['Região'].apply(limpar_texto).apply(padronizar_titulo)

# Converter População para int
print("\n5. Convertendo População para inteiro...")
df['População'] = df['População'].astype(int)

# Salvar arquivo limpo
df.to_excel('municipios_piaui_limpo.xlsx', index=False)

print("\n✓ Salvo: municipios_piaui_limpo.xlsx")
print(f"  Total de linhas: {len(df)}")

print("\n" + "=" * 80)
print("✅ LIMPEZA DE MUNICIPIOS CONCLUÍDA!")
print("=" * 80)
