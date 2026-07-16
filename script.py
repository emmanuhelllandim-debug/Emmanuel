from pathlib import Path
import pandas as pd

# Diretórios
BASE = Path(".")
SAIDA = BASE / "saida" / "modulo3"
SAIDA.mkdir(parents=True, exist_ok=True)

# Carrega os dados (arquivos limpos)
print("=" * 80)
print("CARREGANDO DADOS")
print("=" * 80)

escolas = pd.read_excel("escolas_piaui_limpo.xlsx")
municipios = pd.read_excel("municipios_piaui_limpo.xlsx")
servidores = pd.read_excel("servidores_piaui_limpo.xlsx", dtype={'CPF': str})

print(f"\n✓ Escolas carregadas: {len(escolas)} linhas")
print(f"✓ Municípios carregados: {len(municipios)} linhas")
print(f"✓ Servidores carregados: {len(servidores)} linhas")

# =====================================
# MERGE 1: escolas + municípios (INNER)
# =====================================
print("\n" + "=" * 80)
print("MERGE 1: ESCOLAS + MUNICIPIOS (INNER)")
print("=" * 80)

linhas_escolas_antes = len(escolas)
print(f"\n📊 ANTES do merge:")
print(f"   Linhas de escolas: {linhas_escolas_antes}")
print(f"   Linhas de municípios: {len(municipios)}")

escolas_municipios = escolas.merge(
    municipios,
    on="Código_IBGE",
    how="inner"
)

linhas_escolas_depois = len(escolas_municipios)
linhas_perdidas = linhas_escolas_antes - linhas_escolas_depois

print(f"\n✓ DEPOIS do merge:")
print(f"   Linhas resultantes: {linhas_escolas_depois}")
print(f"   Linhas perdidas: {linhas_perdidas}")
if linhas_escolas_antes > 0:
    print(f"   Taxa de perda: {(linhas_perdidas/linhas_escolas_antes*100):.2f}%")

# =====================================
# MERGE 2: adiciona servidores (LEFT)
# =====================================
print("\n" + "=" * 80)
print("MERGE 2: RESULTADO ANTERIOR + SERVIDORES (LEFT)")
print("=" * 80)

linhas_antes_servidores = len(escolas_municipios)
print(f"\n📊 ANTES do merge:")
print(f"   Linhas do cruzamento escolas+municípios: {linhas_antes_servidores}")
print(f"   Linhas de servidores: {len(servidores)}")

cruzamento = escolas_municipios.merge(
    servidores,
    on="Código_IBGE",
    how="left"
)

linhas_depois_servidores = len(cruzamento)
linhas_adicionadas = linhas_depois_servidores - linhas_antes_servidores

print(f"\n✓ DEPOIS do merge:")
print(f"   Linhas resultantes: {linhas_depois_servidores}")
print(f"   Linhas adicionadas: {linhas_adicionadas}")

# =====================================
# Salva resultado
# =====================================
print("\n" + "=" * 80)
print("SALVANDO RESULTADO")
print("=" * 80)

arquivo_saida = SAIDA / "cruzamento.xlsx"

cruzamento.to_excel(
    arquivo_saida,
    index=False
)

print(f"\n✓ Arquivo salvo em: {arquivo_saida}")
print(f"✓ Colunas finais ({len(cruzamento.columns)}): {list(cruzamento.columns)}")
print(f"✓ Total de linhas no cruzamento: {len(cruzamento)}")

# =====================================
# Resumo final
# =====================================
print("\n" + "=" * 80)
print("RESUMO FINAL")
print("=" * 80)
print(f"\n📈 Evolução das linhas:")
print(f"   Escolas (inicial):              {linhas_escolas_antes:5d} linhas")
print(f"   Após merge com municípios:      {linhas_escolas_depois:5d} linhas (perdeu {linhas_perdidas})")
print(f"   Após merge com servidores:      {linhas_depois_servidores:5d} linhas")
print(f"\n✅ Processo finalizado com sucesso!")