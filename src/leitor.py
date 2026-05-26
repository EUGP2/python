import csv
from collections import defaultdict

def carregar_dados(caminho_csv):
    """
    Lê o CSV do INPE e retorna os dados agrupados por estado.
    """
    focos_por_estado = defaultdict(int)
    risco_por_estado = defaultdict(list)
    dias_sem_chuva_por_estado = defaultdict(list)

    with open(caminho_csv, encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            estado = linha["estado"].strip().upper()
            focos_por_estado[estado] += 1

            try:
                risco = float(linha["risco_fogo"])
                risco_por_estado[estado].append(risco)
            except:
                pass

            try:
                dias = float(linha["numero_dias_sem_chuva"])
                dias_sem_chuva_por_estado[estado].append(dias)
            except:
                pass

    return focos_por_estado, risco_por_estado, dias_sem_chuva_por_estado


def listar_estados(focos_por_estado):
    """
    Retorna lista de estados disponíveis no arquivo.
    """
    return sorted([e for e in focos_por_estado.keys() if e != "ESTADO"])
