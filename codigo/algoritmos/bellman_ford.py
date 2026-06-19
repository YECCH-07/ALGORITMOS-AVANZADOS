"""
Algoritmo de Bellman-Ford para caminos más cortos.

Maneja pesos negativos y detecta ciclos de peso negativo.
Complejidad: O(n * m).

Referencias:
    Bellman, R. (1958). On a routing problem. Quart. Appl. Math.
    Ford, L. R. (1956). Network flow theory. RAND Corp.
"""

import time
from typing import Dict, Tuple

import networkx as nx


def shortest_path(
    G: nx.Graph,
    source,
    target=None,
    weight: str = "weight",
) -> Tuple[Dict, Dict, Dict]:
    """
    Calcula los caminos más cortos usando Bellman-Ford.

    Args:
        G: Grafo de NetworkX (admite pesos negativos).
        source: Nodo origen.
        target: Ignorado en Bellman-Ford (siempre calcula desde source a todos).
        weight: Nombre del atributo de peso.

    Returns:
        dist, parent, stats.

    Raises:
        ValueError: Si se detecta un ciclo de peso negativo alcanzable desde source.
    """
    inicio = time.perf_counter()

    dist: Dict = {nodo: float("inf") for nodo in G.nodes()}
    parent: Dict = {nodo: None for nodo in G.nodes()}
    dist[source] = 0.0

    nodos_explorados = 0
    aristas_relajadas = 0
    n = G.number_of_nodes()

    # n-1 pasadas de relajación
    for _ in range(n - 1):
        cambio = False
        for u, v, data in G.edges(data=True):
            w = data.get(weight, 1.0)
            aristas_relajadas += 1
            # En grafo no dirigido, relajar en ambos sentidos
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                cambio = True
            if not G.is_directed() and dist[v] + w < dist[u]:
                dist[u] = dist[v] + w
                parent[u] = v
                cambio = True
        if not cambio:
            break

    nodos_explorados = sum(1 for d in dist.values() if d != float("inf"))

    # Detección de ciclo negativo
    for u, v, data in G.edges(data=True):
        w = data.get(weight, 1.0)
        if dist[u] + w < dist[v]:
            raise ValueError("El grafo contiene un ciclo de peso negativo.")

    tiempo = time.perf_counter() - inicio
    stats = {
        "nodos_explorados": nodos_explorados,
        "aristas_relajadas": aristas_relajadas,
        "tiempo_ejecucion": tiempo,
    }
    return dist, parent, stats


if __name__ == "__main__":
    G = nx.DiGraph()
    G.add_weighted_edges_from([
        ("A", "B", 4), ("A", "C", 5), ("B", "C", -3),
        ("B", "D", 2), ("C", "D", 4), ("D", "E", 1),
    ])
    dist, parent, stats = shortest_path(G, "A")
    print("Distancias:", dist)
    print("Stats:", stats)
