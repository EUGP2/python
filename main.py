import sys
import os

# garante que a pasta src seja encontrada
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from leitor import carregar_dados, listar_estados
from risco import calcular_risco

# caminho do CSV
CAMINHO_CSV = os.path.join(os.path.dirname(__file__), "dados", "focos_mensal_br_202605.csv")

def main():
    print("=" * 50)
    print("    🌱 AGROALERTA — RISCO DE QUEIMADA")
    print("    Dados reais do INPE — Maio/2026")
    print("=" * 50)

    # carrega os dados
    print("\nCarregando dados satelitais...")
    focos_por_estado, risco_por_estado, dias_por_estado = carregar_dados(CAMINHO_CSV)
    print("Dados carregados com sucesso!\n")

    # pergunta o nome
    nome = input("Digite seu nome: ").strip()

    # mostra os estados disponíveis
    print("\nEstados disponíveis:")
    estados = listar_estados(focos_por_estado)
    for e in estados:
        print(f"  - {e}")

    # pergunta o estado
    estado = input("\nDigite seu estado (ex: MATO GROSSO): ").strip().upper()

    # valida o estado
    if estado not in focos_por_estado:
        print(f"\n❌ Estado '{estado}' não encontrado.")
        print("Verifique a digitação e tente novamente.")
        return

    # calcula o risco
    resultado = calcular_risco(estado, focos_por_estado, risco_por_estado, dias_por_estado)

    # exibe o resultado
    print("\n" + "=" * 50)
    print(f"  Olá, {nome}!")
    print(f"  Região analisada: {resultado['estado']}")
    print(f"  Focos de queimada em maio/2026: {resultado['focos']}")
    print(f"  Risco médio de fogo: {resultado['risco_medio']}")
    print(f"  Média de dias sem chuva: {resultado['dias_sem_chuva']}")
    print(f"  Nível de risco: {resultado['emoji']} {resultado['nivel']}")
    print("=" * 50)

if __name__ == "__main__":
    main()
