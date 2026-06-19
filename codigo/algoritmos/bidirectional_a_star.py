"""
Bidirectional A* — búsqueda heurística simultánea.

Combina las ventajas de A* (heurística) y bidirectional search.
La implementación naive de Bidirectional A* requiere un criterio especial
de parada (NBA*) para garantizar optimalidad.

Referencias:
    Pohl, I. (1971). Bi-directional Search.
    Goldberg, A. V., & Harrelson, C. (2005). Computing the Shortest Path:
        A* Search Meets Graph Theory. SODA.
"""

import heapq
import time
from typing import Callable, Dict, Tuple

import networkx as nx

from .a_star import heuristica_haversine


def shortest_path(
    G: nx.Graph,
    source,
    target,
    weight: str = "weight",
    heuristic: Callable = heuristica_haversine,
) -> Tuple[Dict, Dict, Dict]:
    """
    Bidirectional A* (versión simplificada con criterio de parada por suma).

    Args:
        G: Grafo con atributos geográficos.
        source: Nodo origen.
        target: Nodo destino.
        weight: Atributo de peso.
        heuristic: Función h(u, v, G).

    Returns:
        dist (del nodo destino), parent, stats.
    """
    if target is None:
        raise ValueError("Bidirectional A* requiere un nodo destino.")
    if source == target:
        return ({source: 0.0}, {source: None},
                {"nodos_explorados": 1, "aristas_relajadas": 0, "tiempo_ejecucion": 0.0})

    inicio = time.perf_counter()

    g_f: Dict = {source: 0.0}
    g_b: Dict = {target: 0.0}
    parent_f: Dict = {source: None}
    parent_b: Dict = {target: None}
    visited_f: Dict = {}
    visited_b: Dict = {}

    # Heaps: (f, contador, nodo)
    contador = 0
    heap_f = [(heuristic(source, target, G), contador, source)]
    contador += 1
    heap_b = [(heuristic(target, source, G), contador, target)]
    contador += 1

    mejor_dist = float("inf")
    mejor_meeting = None

    nodos_explorados = 0
    aristas_relajadas = 0

    G_rev = G.reverse(copy=False) if G.is_directed() else G

    while heap_f and heap_b:
        # Parada: si la mínima f en ambos lados >= mejor, terminamos
        if heap_f[0][0] + heap_b[0][0] >= mejor_dist + heuristic(source, target, G):
            break

        if heap_f[0][0] <= heap_b[0][0]:
            _, _, u = heapq.heappop(heap_f)
            if u in visited_f:
                continue
            visited_f[u] = g_f[u]
            nodos_explorados += 1
            if u in visited_b:
                total = g_f[u] + visited_b[u]
                if total < mejor_dist:
                    mejor_dist = total
                    mejor_meeting = u
            for v in G.neighbors(u):
                w_uv = G[u][v].get(weight, 1.0)
                aristas_relajadas += 1
                tentativo = g_f[u] + w_uv
                if tentativo < g_f.get(v, float("inf")):
                    g_f[v] = tentativo
                    parent_f[v] = u
                    f = tentativo + heuristic(v, target, G)
                    heapq.heappush(heap_f, (f, contador, v))
                    contador += 1
        else:
            _, _, u = heapq.heappop(heap_b)
            if u in visited_b:
                continue
            visited_b[u] = g_b[u]
            nodos_explorados += 1
            if u in visited_f:
                total = visited_f[u] + g_b[u]
                if total < mejor_dist:
                    mejor_dist = total
                    mejor_meeting = u
            for v in G_rev.neighbors(u):
                w_vu = G_rev[u][v].get(weight, 1.0)
                aristas_relajadas += 1
                tentativo = g_b[u] + w_vu
                if tentativo < g_b.get(v, float("inf")):
                    g_b[v] = tentativo
                    parent_b[v] = u
                    f = tentativo + heuristic(v, source, G)
                    heapq.heappush(heap_b, (f, contador, v))
                    contador += 1

    # Reconstrucción
    parent_final: Dict = {}
    if mejor_meeting is not None:
        n = mejor_meeting
        while n is not None:
            parent_final[n] = parent_f.get(n)
            n = parent_f.get(n)
        n = mejor_meeting
        while n is not None:
            nxt = parent_b.get(n)
            if nxt is not None:
                parent_final[nxt] = n
            n = nxt

    tiempo = time.perf_counter() - inicio
    stats = {
        "nodos_explorados": nodos_explorados,
        "aristas_relajadas": aristas_relajadas,
        "tiempo_ejecucion": tiempo,
        "meeting_point": mejor_meeting,
    }
    return {target: mejor_dist}, parent_final, stats


if __name__ == "__main__":
    print("Bidirectional A* implementado. Probar con grafos geográficos (OSMnx).")
