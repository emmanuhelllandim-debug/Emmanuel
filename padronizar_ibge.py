import pandas as pd
import re

def padronizar_codigo_ibge(valor):
    """
    Padroniza o código IBGE para o formato correto (6 dígitos)
    """
    if pd.isna(valor):
        return valor
    
    # Converter para string
    valor_str = str(valor).strip()
    
    # Remover espaços e caracteres especiais
    valor_str = valor_str.replace(' ', '').replace(',', '.')
    
    # Se contiver ponto, pode ser decimal ou separador (ex: 220.39 deveria ser 220390)
    if '.' in valor_str:
        partes = valor_str.split('.')
        # Se tem 2 partes, tentar juntar
        if len(partes) == 2:
            parte1 = partes[0].strip()
            parte2 = partes[1].strip()
            
            # Se segunda parte tem menos de 3 dígitos, é um número dividido
            # Ex: 220.39 → 220390 (completar com zeros à direita)
            if len(parte2) < 3:
                valor_str = parte1 + parte2.ljust(3, '0')
            else:
                # Se tem 3 ou mais dígitos, usar primeiro grupo
                valor_str = parte1 + parte2
    else:
        # Remover ponto decimal se for notação como "221100.0"
        if valor_str.endswith('.0'):
            valor_str = valor_str[:-2]
    
    # Remover todos os caracteres não-dígitos
    valor_str = re.sub(r'\D', '', valor_str)
    
    # Preencer com zeros à esquerda para ter 6 dígitos
    valor_str = valor_str.zfill(6)
    
    # Se ficar com mais de 6 dígitos, pegar os 6 primeiros
    if len(valor_str) > 6:
        valor_str = valor_str[:6]
    
    return valor_str

# Lista de arquivos a processar
arquivos = [
    'escolas_piaui_suja.xlsx',
    'municipios_piaui_suja.xlsx',
    'servidores_piaui_suja.xlsx'
]

print("Iniciando padronização de códigos IBGE...\n")

for arquivo in arquivos:
    print(f"Processando: {arquivo}")
    
    # Ler a planilha
    df = pd.read_excel(arquivo)
    
    # Mostrar antes
    print(f"  Códigos IBGE ANTES (primeiros 10 únicos):")
    for val in df['Código_IBGE'].unique()[:10]:
        print(f"    {repr(val)}")
    
    # Aplicar a função de padronização
    df['Código_IBGE'] = df['Código_IBGE'].apply(padronizar_codigo_ibge)
    
    # Mostrar depois
    print(f"  Códigos IBGE DEPOIS (primeiros 10 únicos):")
    for val in df['Código_IBGE'].unique()[:10]:
        print(f"    {repr(val)}")
    
    # Salvar com novo nome (sem 'suja')
    novo_nome = arquivo.replace('_suja.xlsx', '_limpo.xlsx')
    df.to_excel(novo_nome, index=False)
    print(f"  ✓ Salvo como: {novo_nome}\n")

print("Padronização concluída com sucesso! ✓")
