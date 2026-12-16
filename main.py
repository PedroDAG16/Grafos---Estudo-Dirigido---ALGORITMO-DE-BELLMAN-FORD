from src.bellman_ford import bellman_ford
from src.caminho import formatar_rota, reconstruir_caminho
from src.grafo import criar_grafo


def main():
    vertices = ["A", "B", "C", "D", "E", "F"]
    arestas = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("C", "B", -1),
        ("B", "D", 2),
        ("C", "D", 5),
        ("D", "E", -2),
        ("E", "F", 3),
        ("B", "F", 10),
        ("C", "E", 7),
    ]

    # --- PARTE I: LISTA DE ADJACÊNCIA (GRAFO DIRECIONADO) ---
    print("=== PARTE I: LISTA DE ADJACÊNCIA (DIRECIONADO) ===")
    grafo = criar_grafo(vertices, arestas)
    for v in vertices:
        print(f"{v}: {grafo[v]}")

    # --- PARTES II & III: EXECUÇÃO PASSO A PASSO ---
    print("\n=== PARTES II & III: EXECUÇÃO DE BELLMAN-FORD (ORIGEM A) ===")
    distancia, anterior, tem_ciclo = bellman_ford(vertices, arestas, "A", verbose=True)
    print(f"Ciclo negativo alcançável? {tem_ciclo}")

    # --- PARTE IV: RECONSTRUÇÃO DE CAMINHOS ---
    print("\n=== PARTE IV: RECONSTRUÇÃO DE CAMINHOS (ORIGEM A) ===")
    if not tem_ciclo:
        for destino in ["F", "B", "D", "E"]:
            rota = reconstruir_caminho(anterior, "A", destino, distancia)
            print(f"A -> {destino}: rota = {formatar_rota(rota)} | custo = {distancia[destino]}")

    # --- PARTE VI: BATERIA DE TESTES DE VALIDAÇÃO ---
    print("\n=== PARTE VI: TESTES DE VALIDAÇÃO ===")

    # Teste 1: Original; A -> F
    r1 = reconstruir_caminho(anterior, "A", "F", distancia)
    print(f"Teste 1 (Original A -> F): rota={r1}, custo={distancia['F']}, ciclo={tem_ciclo}")

    # Teste 2: Original; A -> A
    r2 = reconstruir_caminho(anterior, "A", "A", distancia)
    print(f"Teste 2 (Original A -> A): rota={r2}, custo={distancia['A']}")

    # Teste 3: Original; A -> D
    r3 = reconstruir_caminho(anterior, "A", "D", distancia)
    print(f"Teste 3 (Original A -> D): rota={r3}, custo={distancia['D']}, anterior[D]={anterior['D']}")

    # Teste 4: Adicionar G isolado; A -> G
    vertices_t4 = vertices + ["G"]
    d4, a4, c4 = bellman_ford(vertices_t4, arestas, "A", verbose=False)
    r4 = reconstruir_caminho(a4, "A", "G", d4)
    print(f"Teste 4 (G isolado A -> G): rota={r4}, custo={d4['G']}, ciclo={c4}")

    # Teste 5: Adicionar E -> B com peso -5 (ciclo negativo alcançável)
    arestas_t5 = arestas + [("E", "B", -5)]
    d5, a5, c5 = bellman_ford(vertices, arestas_t5, "A", verbose=False)
    print(f"Teste 5 (E -> B peso -5): ciclo negativo alcançável detectado = {c5}")

    # Teste 6: Adicionar G -> G com peso -1, G isolado (ciclo inalcançável desde A)
    vertices_t6 = vertices + ["G"]
    arestas_t6 = arestas + [("G", "G", -1)]
    d6, a6, c6 = bellman_ford(vertices_t6, arestas_t6, "A", verbose=False)
    print(f"Teste 6 (G -> G peso -1, G isolado): ciclo negativo alcançável desde A = {c6}")


if __name__ == "__main__":
    main()
