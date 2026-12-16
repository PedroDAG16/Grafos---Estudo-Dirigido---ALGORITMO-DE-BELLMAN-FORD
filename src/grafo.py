def criar_grafo(vertices, arestas):
    """
    Representa um grafo direcionado por lista de adjacência.
    """
    # INICIALIZAR AS LISTAS
    lista = {}
    for v in vertices:
        lista[v] = []  # Todos os vértices devem existir

    # REGISTRAR ARCOS COM PESOS
    for u, v, peso in arestas:
        lista[u].append((v, peso))  # Apenas u -> v (grafo direcionado)

    return lista
