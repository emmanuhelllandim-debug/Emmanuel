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

print("=" * 80)
print("LIMPEZA COMPLETA DE TODAS AS 3 PLANILHAS")
print("=" * 80)

# ===== ESCOLAS =====
print("\n📊 Processando: ESCOLAS")
print("-" * 80)
df_escolas = pd.read_excel('escolas_piaui_suja.xlsx')

# Limpar IBGE
df_escolas['Código_IBGE'] = df_escolas['Código_IBGE'].apply(padronizar_codigo_ibge)
# Limpar Nome_Escola
df_escolas['Nome_Escola'] = df_escolas['Nome_Escola'].apply(limpar_texto)
# Padronizar Dependência
df_escolas['Dependência'] = df_escolas['Dependência'].apply(padronizar_titulo)
# Padronizar Situação
df_escolas['Situação'] = df_escolas['Situação'].apply(padronizar_titulo)

df_escolas.to_excel('escolas_piaui_limpo.xlsx', index=False)
print(f"✓ Salvo: escolas_piaui_limpo.xlsx ({len(df_escolas)} linhas)")

# ===== MUNICIPIOS =====
print("\n📊 Processando: MUNICIPIOS")
print("-" * 80)
df_municipios = pd.read_excel('municipios_piaui_suja.xlsx')

# Limpar IBGE
df_municipios['Código_IBGE'] = df_municipios['Código_IBGE'].apply(padronizar_codigo_ibge)
# Limpar Município
df_municipios['Município'] = df_municipios['Município'].apply(limpar_texto)
# Padronizar Região
df_municipios['Região'] = df_municipios['Região'].apply(padronizar_titulo)

df_municipios.to_excel('municipios_piaui_limpo.xlsx', index=False)
print(f"✓ Salvo: municipios_piaui_limpo.xlsx ({len(df_municipios)} linhas)")

# ===== SERVIDORES =====
print("\n📊 Processando: SERVIDORES")
print("-" * 80)
df_servidores = pd.read_excel('servidores_piaui_suja.xlsx')

# Limpar IBGE
df_servidores['Código_IBGE'] = df_servidores['Código_IBGE'].apply(padronizar_codigo_ibge)
# Limpar Nome
df_servidores['Nome'] = df_servidores['Nome'].apply(limpar_texto).apply(padronizar_titulo)
# Limpar Cargo
df_servidores['Cargo'] = df_servidores['Cargo'].apply(limpar_texto).apply(padronizar_titulo)
# Limpar Lotação
df_servidores['Lotação'] = df_servidores['Lotação'].apply(limpar_texto).apply(padronizar_titulo)
# Padronizar Situação
df_servidores['Situação'] = df_servidores['Situação'].apply(padronizar_titulo)

df_servidores.to_excel('servidores_piaui_limpo.xlsx', index=False)
print(f"✓ Salvo: servidores_piaui_limpo.xlsx ({len(df_servidores)} linhas)")

print("\n" + "=" * 80)
print("✅ LIMPEZA CONCLUÍDA COM SUCESSO!")
print("=" * 80)
print("\nArquivos gerados:")
print("  • escolas_piaui_limpo.xlsx")
print("  • municipios_piaui_limpo.xlsx")
print("  • servidores_piaui_limpo.xlsx")
print("\nPróximas etapas:")
print("  1. Abra os arquivos _limpo.xlsx para validação")
print("  2. Se estiver tudo OK, pode deletar os arquivos _suja.xlsx")
print("  3. Renomear _limpo.xlsx para remover esse sufixo")
