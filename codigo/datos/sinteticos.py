"""
Generadores de grafos sintéticos para benchmarking.
"""

import random
from typing import Optional

import networkx as nx
import numpy as np


def grafo_erdos_renyi(
    n: int,
    p: float,
    directed: bool = False,
    seed: int = 42,
    peso_min: float = 1.0,
    peso_max: float = 100.0,
) -> nx.Graph:
    """
    Genera un grafo de Erdős-Rényi G(n, p) con pesos aleatorios.

    Args:
        n: Número de vértices.
        p: Probabilidad de que exista una arista entre dos vértices.
        directed: Si True, genera grafo dirigido.
        seed: Semilla para reproducibilidad.
        peso_min, peso_max: Rango de pesos aleatorios (uniforme).

    Returns:
        Grafo de NetworkX con atributo 'weight' en las aristas.
    """
    G = nx.erdos_renyi_graph(n, p, seed=seed, directed=directed)
    rng = random.Random(seed)
    for u, v in G.edges():
        G[u][v]["weight"] = rng.uniform(peso_min, peso_max)
    return G


def grafo_barabasi_albert(
    n: int,
    m: int,
    seed: int = 42,
    peso_min: float = 1.0,
    peso_max: float = 100.0,
) -> nx.Graph:
    """
    Genera un grafo Barabási-Albert (scale-free) con pesos aleatorios.

    Args:
        n: Número de vértices.
        m: Aristas a añadir desde cada nuevo nodo.
        seed: Semilla.

    Returns:
        Grafo de NetworkX con pesos.
    """
    G = nx.barabasi_albert_graph(n, m, seed=seed)
    rng = random.Random(seed)
    for u, v in G.edges():
        G[u][v]["weight"] = rng.uniform(peso_min, peso_max)
    return G


def grafo_grid(
    rows: int,
    cols: int,
    seed: int = 42,
    peso_min: float = 1.0,
    peso_max: float = 10.0,
) -> nx.Graph:
    """
    Genera una cuadrícula 2D ponderada (simula una red de calles regular).

    Los nodos son enteros de 0 a rows*cols - 1.
    Cada nodo tiene atributos `x` (columna) e `y` (fila) para usar como
    coordenadas con A*.
    """
    G = nx.grid_2d_graph(rows, cols)
    # Renombrar nodos de tupla (i,j) a entero
    mapping = {(i, j): i * cols + j for i, j in G.nodes()}
    G = nx.relabel_nodes(G, mapping)

    # Asignar coordenadas
    for (i, j), n in mapping.items():
        G.nodes[n]["y"] = float(i)
        G.nodes[n]["x"] = float(j)

    # Asignar pesos
    rng = random.Random(seed)
    for u, v in G.edges():
        G[u][v]["weight"] = rng.uniform(peso_min, peso_max)
    return G


def grafo_dispersion_controlada(
    n: int,
    m: int,
    seed: int = 42,
    directed: bool = True,
) -> nx.Graph:
    """
    Genera un grafo con exactamente m aristas aleatorias para controlar
    la densidad m/n.

    Útil para comparar Dijkstra y Duan et al. en función de la dispersión.
    """
    rng = random.Random(seed)
    G = nx.DiGraph() if directed else nx.Graph()
    G.add_nodes_from(range(n))

    aristas_anadidas = 0
    intentos = 0
    max_intentos = 10 * m

    while aristas_anadidas < m and intentos < max_intentos:
        u = rng.randrange(n)
        v = rng.randrange(n)
        intentos += 1
        if u == v or G.has_edge(u, v):
            continue
        G.add_edge(u, v, weight=rng.uniform(1.0, 100.0))
        aristas_anadidas += 1

    return G


if __name__ == "__main__":
    # Demos
    G1 = grafo_erdos_renyi(100, 0.05)
    print(f"Erdős-Rényi: {G1.number_of_nodes()} nodos, {G1.number_of_edges()} aristas")

    G2 = grafo_barabasi_albert(100, 3)
    print(f"Barabási-Albert: {G2.number_of_nodes()} nodos, {G2.number_of_edges()} aristas")

    G3 = grafo_grid(10, 10)
    print(f"Grid 10x10: {G3.number_of_nodes()} nodos, {G3.number_of_edges()} aristas")
