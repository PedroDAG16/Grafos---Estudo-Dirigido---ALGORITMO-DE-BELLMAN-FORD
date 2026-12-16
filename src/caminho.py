def reconstruir_caminho(anterior, origem, destino, distancia):
    """
    Transforma o vetor de predecessores em uma rota da origem até o destino.
    """
    # VERIFICAR SE O DESTINO É ALCANÇÁVEL
    if distancia[destino] == float("inf"):
        return []  # Não existe caminho desde a origem

    # PERCORRER OS PREDECESSORES DE TRÁS PARA FRENTE
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]

    caminho.reverse()

    # ENTREGAR A ROTA DA ORIGEM AO DESTINO
    return caminho


def formatar_rota(caminho):
    """Formata a lista de vértices no padrão 'A -> ... -> F'."""
    if not caminho:
        return "Sem caminho"
    return " -> ".join(caminho)
