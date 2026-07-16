import pandas as pd
import re
from datetime import datetime
from openpyxl import load_workbook
from openpyxl.styles import numbers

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

def padronizar_data(valor):
    """Padroniza data para formato dd/mm/aaaa"""
    if pd.isna(valor):
        return valor
    
    valor_str = str(valor).strip()
    
    # Tentar diferentes formatos
    formatos = [
        '%d/%m/%Y',      # 09/05/2010
        '%d-%m-%Y',      # 14-03-2015
        '%Y/%m/%d',      # 2019/12/17
        '%Y-%m-%d',      # 2015-08-29
        '%d/%m/%y',      # 09/05/10
        '%d-%m-%y',      # 14-03-15
    ]
    
    for fmt in formatos:
        try:
            data = datetime.strptime(valor_str, fmt)
            return data.strftime('%d/%m/%Y')
        except ValueError:
            continue
    
    # Se nenhum formato funcionou, retornar como está
    return valor_str

def padronizar_cpf(valor):
    """Remove pontos e hífens, deixa apenas 11 dígitos"""
    if pd.isna(valor):
        return valor
    
    valor_str = str(valor).strip()
    # Remove tudo que não é dígito
    valor_str = re.sub(r'\D', '', valor_str)
    # Pega apenas os 11 primeiros dígitos e garante com zeros à esquerda
    valor_str = valor_str.zfill(11)[:11]
    return valor_str

def padronizar_remuneracao(valor):
    """Remove R$ e normaliza para formato com vírgula"""
    if pd.isna(valor):
        return valor
    
    valor_str = str(valor).strip()
    
    # Remove "R$" e espaços
    valor_str = valor_str.replace('R$', '').strip()
    
    # Verifica se usa ponto como decimal
    if '.' in valor_str and ',' not in valor_str:
        # Se tem ponto mas não tem vírgula, provavelmente é decimal
        # Substituir ponto por vírgula
        valor_str = valor_str.replace('.', ',')
    elif '.' in valor_str and ',' in valor_str:
        # Se tem ambos, assumir que . é milhar e , é decimal
        valor_str = valor_str.replace('.', '').replace(',', ',')
    
    return valor_str

print("=" * 80)
print("LIMPEZA COMPLETA - SERVIDORES COM PADRONIZAÇÃO DE DATAS, CPF E REMUNERAÇÃO")
print("=" * 80)

df = pd.read_excel('servidores_piaui_suja.xlsx', dtype={'CPF': str})

print("\n📊 Processando: SERVIDORES")
print("-" * 80)

# Padronizar IBGE
print("\n1. Padronizando Código_IBGE (6 dígitos)...")
df['Código_IBGE'] = df['Código_IBGE'].apply(padronizar_codigo_ibge)

# Limpar Nome
print("2. Limpando Nome (title case, sem espaços extras)...")
df['Nome'] = df['Nome'].apply(limpar_texto).apply(padronizar_titulo)

# Limpar Cargo
print("3. Limpando Cargo (title case)...")
df['Cargo'] = df['Cargo'].apply(limpar_texto).apply(padronizar_titulo)

# Limpar Lotação
print("4. Limpando Lotação (title case)...")
df['Lotação'] = df['Lotação'].apply(limpar_texto).apply(padronizar_titulo)

# Padronizar Situação
print("5. Padronizando Situação (title case)...")
df['Situação'] = df['Situação'].apply(padronizar_titulo)

# **NOVOS**: Padronizar Admissão
print("6. Padronizando Admissão (dd/mm/aaaa)...")
print("   ANTES (primeiros 5):")
for val in df['Admissão'].head(5):
    print(f"     '{val}'")
df['Admissão'] = df['Admissão'].apply(padronizar_data)
print("   DEPOIS (primeiros 5):")
for val in df['Admissão'].head(5):
    print(f"     '{val}'")

# **NOVOS**: Padronizar CPF
print("\n7. Padronizando CPF (removendo pontos e hífens, 11 dígitos)...")
print("   ANTES (primeiros 5):")
for val in df['CPF'].head(5):
    print(f"     '{val}'")
df['CPF'] = df['CPF'].apply(padronizar_cpf)
print("   DEPOIS (primeiros 5):")
for val in df['CPF'].head(5):
    print(f"     '{val}'")

# **NOVOS**: Padronizar Remuneração
print("\n8. Padronizando Remuneração (sem R$, formato simples)...")
print("   ANTES (primeiros 5):")
for val in df['Remuneração'].head(5):
    print(f"     '{val}'")
df['Remuneração'] = df['Remuneração'].apply(padronizar_remuneracao)
print("   DEPOIS (primeiros 5):")
for val in df['Remuneração'].head(5):
    print(f"     '{val}'")

# Converter CPF e Remuneração para string (para garantir que não sejam interpretados como números)
df['CPF'] = df['CPF'].astype(str)
df['Remuneração'] = df['Remuneração'].astype(str)

# Salvar arquivo limpo
df.to_excel('servidores_piaui_limpo.xlsx', index=False)

# Abrir com openpyxl para forçar CPF e Remuneração como texto
wb = load_workbook('servidores_piaui_limpo.xlsx')
ws = wb.active

# Encontrar os índices das colunas CPF e Remuneração
coluna_cpf = None
coluna_remuneracao = None
for col_idx, cell in enumerate(ws[1], 1):
    if cell.value == 'CPF':
        coluna_cpf = col_idx
    elif cell.value == 'Remuneração':
        coluna_remuneracao = col_idx

# Formatar coluna CPF como texto
if coluna_cpf:
    for row in range(2, len(df) + 2):
        cell = ws.cell(row=row, column=coluna_cpf)
        cell.number_format = '@'  # Format as text

# Formatar coluna Remuneração como texto
if coluna_remuneracao:
    for row in range(2, len(df) + 2):
        cell = ws.cell(row=row, column=coluna_remuneracao)
        cell.number_format = '@'  # Format as text

wb.save('servidores_piaui_limpo.xlsx')

print("\n✓ Salvo: servidores_piaui_limpo.xlsx")
print(f"  Total de linhas: {len(df)}")

print("\n" + "=" * 80)
print("✅ LIMPEZA DE SERVIDORES CONCLUÍDA!")
print("=" * 80)
