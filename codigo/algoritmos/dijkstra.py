"""
Algoritmo de Dijkstra con heap binario.

Resuelve el problema SSSP (Single-Source Shortest Path) para grafos con
pesos no negativos en tiempo O((n + m) log n).

Referencia:
    Dijkstra, E. W. (1959). A note on two problems in connexion with graphs.
    Numerische Mathematik, 1(1), 269-271.
"""

import heapq
import time
from typing import Dict, Tuple, Optional

import networkx as nx


def shortest_path(
    G: nx.Graph,
    source,
    target=None,
    weight: str = "weight",
) -> Tuple[Dict, Dict, Dict]:
    """
    Calcula los caminos más cortos desde `source` usando Dijkstra.

    Args:
        G: Grafo de NetworkX (dirigido o no, pesos no negativos).
        source: Nodo origen.
        target: Si se especifica, termina al alcanzar este nodo (P2P).
        weight: Nombre del atributo de peso de las aristas.

    Returns:
        dist: Diccionario {nodo: distancia mínima desde source}.
        parent: Diccionario {nodo: predecesor en el camino más corto}.
        stats: Métricas {nodos_explorados, aristas_relajadas, tiempo_ejecucion}.

    Raises:
        ValueError: Si alguna arista tiene peso negativo.
    """
    inicio = time.perf_counter()

    # Validación: pesos no negativos
    for _, _, w in G.edges(data=weight, default=1.0):
        if w < 0:
            raise ValueError(
                "Dijkstra requiere pesos no negativos. Use Bellman-Ford para pesos negativos."
            )

    # Inicialización
    dist: Dict = {nodo: float("inf") for nodo in G.nodes()}
    parent: Dict = {nodo: None for nodo in G.nodes()}
    dist[source] = 0.0

    # Heap binario de tuplas (distancia, nodo)
    heap = [(0.0, source)]

    nodos_explorados = 0
    aristas_relajadas = 0

    while heap:
        d_u, u = heapq.heappop(heap)

        # Saltamos entradas obsoletas (lazy deletion)
        if d_u > dist[u]:
            continue

        nodos_explorados += 1

        # Si tenemos un destino y lo alcanzamos, terminamos
        if target is not None and u == target:
            break

        # Relajación de las aristas salientes
        for v in G.neighbors(u):
            w_uv = G[u][v].get(weight, 1.0)
            aristas_relajadas += 1
            if dist[u] + w_uv < dist[v]:
                dist[v] = dist[u] + w_uv
                parent[v] = u
                heapq.heappush(heap, (dist[v], v))

    tiempo = time.perf_counter() - inicio
    stats = {
        "nodos_explorados": nodos_explorados,
        "aristas_relajadas": aristas_relajadas,
        "tiempo_ejecucion": tiempo,
    }
    return dist, parent, stats


def reconstruir_camino(parent: Dict, source, target) -> list:
    """Reconstruye el camino source -> target a partir del diccionario parent."""
    camino = []
    actual = target
    while actual is not None:
        camino.append(actual)
        if actual == source:
            return list(reversed(camino))
        actual = parent[actual]
    return []  # No hay camino


if __name__ == "__main__":
    # Test con un grafo de juguete
    G = nx.Graph()
    aristas = [
        ("A", "B", 4), ("A", "D", 1), ("B", "C", 2), ("B", "E", 5),
        ("C", "F", 3), ("D", "E", 2), ("E", "F", 1), ("A", "E", 7),
    ]
    G.add_weighted_edges_from(aristas)

    dist, parent, stats = shortest_path(G, "A")
    print("Distancias desde A:", dist)
    print("Camino A -> F:", reconstruir_camino(parent, "A", "F"))
    print("Stats:", stats)

    # Verificación contra NetworkX
    dist_nx = nx.single_source_dijkstra_path_length(G, "A")
    assert dist == dict(dist_nx), "Discrepancia con NetworkX!"
    print("✓ Resultado coincide con NetworkX.")
