"""
Bidirectional Dijkstra — búsqueda simultánea desde origen y destino.

Reduce el número esperado de nodos explorados a la mitad para problemas P2P.

Referencia:
    Pohl, I. (1971). Bi-directional Search. Machine Intelligence 6, 127-140.
"""

import heapq
import time
from typing import Dict, Tuple

import networkx as nx


def shortest_path(
    G: nx.Graph,
    source,
    target,
    weight: str = "weight",
) -> Tuple[Dict, Dict, Dict]:
    """
    Bidirectional Dijkstra para encontrar el camino más corto source -> target.

    Args:
        G: Grafo de NetworkX (puede ser dirigido).
        source: Nodo origen.
        target: Nodo destino (OBLIGATORIO).
        weight: Atributo de peso.

    Returns:
        dist (solo del nodo destino), parent (camino reconstruible), stats.
    """
    if target is None:
        raise ValueError("Bidirectional Dijkstra requiere un nodo destino.")
    if source == target:
        return ({source: 0.0}, {source: None},
                {"nodos_explorados": 1, "aristas_relajadas": 0, "tiempo_ejecucion": 0.0})

    inicio = time.perf_counter()

    # Inicialización doble (forward y backward)
    dist_f: Dict = {source: 0.0}
    dist_b: Dict = {target: 0.0}
    parent_f: Dict = {source: None}
    parent_b: Dict = {target: None}
    visited_f: Dict = {}
    visited_b: Dict = {}

    heap_f = [(0.0, source)]
    heap_b = [(0.0, target)]

    mejor_dist = float("inf")
    mejor_meeting = None

    nodos_explorados = 0
    aristas_relajadas = 0

    # Para grafos dirigidos, la búsqueda backward usa el grafo reverso
    G_rev = G.reverse(copy=False) if G.is_directed() else G

    while heap_f and heap_b:
        # Criterio de parada: si la suma de las distancias mínimas
        # en ambos heaps supera la mejor solución encontrada, terminamos.
        if heap_f[0][0] + heap_b[0][0] >= mejor_dist:
            break

        # Alternamos la dirección con menos progreso (estrategia balanceada)
        if heap_f[0][0] <= heap_b[0][0]:
            # Paso forward
            d_u, u = heapq.heappop(heap_f)
            if u in visited_f:
                continue
            visited_f[u] = d_u
            nodos_explorados += 1
            # Si u ya fue visitado en backward, candidato a meeting point
            if u in visited_b:
                total = d_u + visited_b[u]
                if total < mejor_dist:
                    mejor_dist = total
                    mejor_meeting = u
            for v in G.neighbors(u):
                if v in visited_f:
                    continue
                w_uv = G[u][v].get(weight, 1.0)
                aristas_relajadas += 1
                nueva = d_u + w_uv
                if nueva < dist_f.get(v, float("inf")):
                    dist_f[v] = nueva
                    parent_f[v] = u
                    heapq.heappush(heap_f, (nueva, v))
        else:
            # Paso backward
            d_u, u = heapq.heappop(heap_b)
            if u in visited_b:
                continue
            visited_b[u] = d_u
            nodos_explorados += 1
            if u in visited_f:
                total = visited_f[u] + d_u
                if total < mejor_dist:
                    mejor_dist = total
                    mejor_meeting = u
            for v in G_rev.neighbors(u):
                if v in visited_b:
                    continue
                w_vu = G_rev[u][v].get(weight, 1.0)
                aristas_relajadas += 1
                nueva = d_u + w_vu
                if nueva < dist_b.get(v, float("inf")):
                    dist_b[v] = nueva
                    parent_b[v] = u
                    heapq.heappush(heap_b, (nueva, v))

    # Reconstrucción del camino vía meeting point
    parent_final: Dict = {}
    if mejor_meeting is not None:
        # Forward: source -> meeting
        n = mejor_meeting
        while n is not None:
            parent_final[n] = parent_f.get(n)
            n = parent_f.get(n)
        # Backward: meeting -> target (invertir parent_b)
        n = mejor_meeting
        prev = None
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
    G = nx.Graph()
    aristas = [
        (0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1),
        (0, 6, 5), (6, 5, 1),
    ]
    G.add_weighted_edges_from(aristas)
    dist, parent, stats = shortest_path(G, 0, 5)
    print(f"Distancia 0->5: {dist[5]}")
    print("Stats:", stats)
