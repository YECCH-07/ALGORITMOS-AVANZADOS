"""
Algoritmo BFS (Breadth-First Search) para caminos más cortos en grafos sin pesos.

Complejidad: O(n + m).

Referencia:
    Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009).
    Introduction to Algorithms (3rd ed.). MIT Press.
"""

import time
from collections import deque
from typing import Dict, Tuple

import networkx as nx


def shortest_path(
    G: nx.Graph,
    source,
    target=None,
    weight: str = "weight",  # ignorado para BFS
) -> Tuple[Dict, Dict, Dict]:
    """
    Calcula los caminos más cortos en aristas desde `source` usando BFS.

    Args:
        G: Grafo de NetworkX.
        source: Nodo origen.
        target: Si se especifica, termina al alcanzarlo.
        weight: Ignorado (BFS asume pesos unitarios).

    Returns:
        dist: {nodo: distancia mínima en número de aristas}.
        parent: {nodo: predecesor}.
        stats: {nodos_explorados, aristas_relajadas, tiempo_ejecucion}.
    """
    inicio = time.perf_counter()

    dist: Dict = {nodo: float("inf") for nodo in G.nodes()}
    parent: Dict = {nodo: None for nodo in G.nodes()}
    dist[source] = 0

    cola = deque([source])
    nodos_explorados = 0
    aristas_relajadas = 0

    while cola:
        u = cola.popleft()
        nodos_explorados += 1

        if target is not None and u == target:
            break

        for v in G.neighbors(u):
            aristas_relajadas += 1
            if dist[v] == float("inf"):
                dist[v] = dist[u] + 1
                parent[v] = u
                cola.append(v)

    tiempo = time.perf_counter() - inicio
    stats = {
        "nodos_explorados": nodos_explorados,
        "aristas_relajadas": aristas_relajadas,
        "tiempo_ejecucion": tiempo,
    }
    return dist, parent, stats


if __name__ == "__main__":
    G = nx.path_graph(10)
    dist, parent, stats = shortest_path(G, 0)
    print("Distancias desde 0:", dist)
    print("Stats:", stats)
    assert dist[9] == 9
    print("✓ Test passed.")
