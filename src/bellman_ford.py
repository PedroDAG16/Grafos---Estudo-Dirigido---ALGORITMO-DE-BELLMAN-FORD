def bellman_ford(vertices, arestas, origem, verbose=True):
    """
    Calcula menores caminhos a partir de 'origem' em grafo direcionado com pesos
    negativos e detecta ciclos negativos alcançáveis a partir da origem.
    """
    # INICIALIZAR DISTÂNCIAS E PREDECESSORES
    distancia = {}
    anterior = {}
    for v in vertices:
        distancia[v] = float("inf")  # Ainda não há rota conhecida
        anterior[v] = None  # Nenhum predecessor registrado
    distancia[origem] = 0  # Custo da origem para ela mesma

    # REPETIR ATÉ |V|-1 PASSADAS
    for i in range(1, len(vertices)):
        mudou = False  # Detecta se houve melhoria na passada
        for u, v, peso in arestas:
            # Calcula candidato apenas quando u for alcançável
            if distancia[u] != float("inf"):
                candidato = distancia[u] + peso
                if candidato < distancia[v]:
                    distancia[v] = candidato  # Relaxamento da aresta u -> v
                    anterior[v] = u  # Salvar predecessor
                    mudou = True
        if verbose:
            print(f"Passada {i}:")
            print("  distancia:", distancia)
            print("  anterior: ", anterior)
        if not mudou:  # Nenhuma melhora: pode encerrar antecipadamente
            break

    # TESTAR CICLO NEGATIVO ALCANÇÁVEL
    for u, v, peso in arestas:
        if distancia[u] != float("inf") and distancia[u] + peso < distancia[v]:
            # Ainda é possível melhorar: existe ciclo negativo alcançável
            return distancia, anterior, True

    # DEVOLVER RESULTADOS
    return distancia, anterior, False
