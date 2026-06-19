"""
Algoritmo A* (A-estrella) con heurística parametrizable.

Para redes viales, usar la heurística Haversine (distancia esférica).

Referencia:
    Hart, P. E., Nilsson, N. J., & Raphael, B. (1968).
    A formal basis for the heuristic determination of minimum cost paths.
    IEEE Transactions on Systems Science and Cybernetics, 4(2), 100-107.
"""

import heapq
import math
import time
from typing import Callable, Dict, Optional, Tuple

import networkx as nx


def heuristica_cero(u, v, G) -> float:
    """Heurística trivial (degenera A* en Dijkstra)."""
    return 0.0


def heuristica_haversine(u, v, G) -> float:
    """
    Distancia Haversine entre dos nodos con atributos 'y' (lat) y 'x' (lon).

    Apta para grafos descargados con OSMnx (que usa lat/lon en grados).
    Devuelve la distancia en metros.
    """
    R = 6371000.0  # radio terrestre en metros
    phi_u = math.radians(G.nodes[u]["y"])
    phi_v = math.radians(G.nodes[v]["y"])
    d_phi = math.radians(G.nodes[v]["y"] - G.nodes[u]["y"])
    d_lambda = math.radians(G.nodes[v]["x"] - G.nodes[u]["x"])
    a = (math.sin(d_phi / 2) ** 2
         + math.cos(phi_u) * math.cos(phi_v) * math.sin(d_lambda / 2) ** 2)
    return 2 * R * math.asin(math.sqrt(a))


def heuristica_euclidiana(u, v, G) -> float:
    """Distancia euclidiana usando atributo 'pos' = (x, y)."""
    xu, yu = G.nodes[u]["pos"]
    xv, yv = G.nodes[v]["pos"]
    return math.hypot(xu - xv, yu - yv)


def shortest_path(
    G: nx.Graph,
    source,
    target,
    weight: str = "weight",
    heuristic: Callable = heuristica_haversine,
) -> Tuple[Dict, Dict, Dict]:
    """
    Calcula el camino más corto source -> target usando A*.

    Args:
        G: Grafo de NetworkX.
        source: Nodo origen.
        target: Nodo destino (OBLIGATORIO en A*).
        weight: Atributo de peso.
        heuristic: Función h(u, v, G) admisible.

    Returns:
        dist, parent, stats.

    Raises:
        ValueError: Si target es None o si hay pesos negativos.
    """
    if target is None:
        raise ValueError("A* requiere un nodo destino. Use Dijkstra para SSSP completo.")

    inicio = time.perf_counter()

    for _, _, w in G.edges(data=weight, default=1.0):
        if w < 0:
            raise ValueError("A* requiere pesos no negativos.")

    g: Dict = {nodo: float("inf") for nodo in G.nodes()}
    parent: Dict = {nodo: None for nodo in G.nodes()}
    g[source] = 0.0

    # Heap: (f, contador, nodo). El contador resuelve empates.
    contador = 0
    heap = [(heuristic(source, target, G), contador, source)]

    nodos_explorados = 0
    aristas_relajadas = 0

    while heap:
        _, _, u = heapq.heappop(heap)
        nodos_explorados += 1

        if u == target:
            break

        for v in G.neighbors(u):
            w_uv = G[u][v].get(weight, 1.0)
            aristas_relajadas += 1
            tentativo = g[u] + w_uv
            if tentativo < g[v]:
                g[v] = tentativo
                parent[v] = u
                f = tentativo + heuristic(v, target, G)
                contador += 1
                heapq.heappush(heap, (f, contador, v))

    tiempo = time.perf_counter() - inicio
    stats = {
        "nodos_explorados": nodos_explorados,
        "aristas_relajadas": aristas_relajadas,
        "tiempo_ejecucion": tiempo,
    }
    return g, parent, stats


if __name__ == "__main__":
    # Grafo geográfico simple
    G = nx.Graph()
    G.add_node("A", y=-13.516, x=-71.978)  # Plaza de Armas, Cusco
    G.add_node("B", y=-13.514, x=-71.976)
    G.add_node("C", y=-13.510, x=-71.974)  # Sacsayhuamán cercano
    G.add_edge("A", "B", weight=300)
    G.add_edge("B", "C", weight=500)
    G.add_edge("A", "C", weight=900)

    dist, parent, stats = shortest_path(G, "A", "C", heuristic=heuristica_haversine)
    print(f"Distancia A->C: {dist['C']:.1f} m")
    print("Stats:", stats)
