def calcular_risco(estado, focos_por_estado, risco_por_estado, dias_sem_chuva_por_estado):
    """
    Calcula o score de risco de queimada para um estado.
    Retorna focos, risco médio, dias sem chuva e nível de risco.
    """
    focos = focos_por_estado.get(estado, 0)
    riscos = risco_por_estado.get(estado, [])
    dias = dias_sem_chuva_por_estado.get(estado, [])

    risco_medio = sum(riscos) / len(riscos) if riscos else 0
    dias_medio = sum(dias) / len(dias) if dias else 0

    if focos > 500 or risco_medio > 0.7:
        nivel = "ALTO"
        emoji = "🔴"
    elif focos > 100 or risco_medio > 0.4:
        nivel = "MÉDIO"
        emoji = "🟡"
    else:
        nivel = "BAIXO"
        emoji = "🟢"

    return {
        "estado": estado,
        "focos": focos,
        "risco_medio": round(risco_medio, 2),
        "dias_sem_chuva": round(dias_medio, 1),
        "nivel": nivel,
        "emoji": emoji
    }
