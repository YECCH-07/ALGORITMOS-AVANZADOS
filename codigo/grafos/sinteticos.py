"""Generación de grafos sintéticos para experimentación controlada."""

import random
from typing import Tuple

import networkx as nx


def generar_erdos_renyi(
    n: int,
    p: float,
    peso_min: float = 1.0,
    peso_max: float = 100.0,
    seed: int = 42,
    directed: bool = False,
) -> nx.Graph:
    """
    Grafo aleatorio Erdős–Rényi G(n, p) con pesos uniformes.

    Args:
        n: Número de vértices.
        p: Probabilidad de que exista cada arista.
        peso_min: Peso mínimo de las aristas.
        peso_max: Peso máximo.
        seed: Semilla del generador.
        directed: Si es dirigido.

    Returns:
        Grafo de NetworkX con atributo 'weight' en las aristas.
    """
    rng = random.Random(seed)
    G = nx.erdos_renyi_graph(n, p, seed=seed, directed=directed)
    for u, v in G.edges():
        G[u][v]["weight"] = rng.uniform(peso_min, peso_max)
    return G


def generar_barabasi_albert(
    n: int,
    m: int,
    peso_min: float = 1.0,
    peso_max: float = 100.0,
    seed: int = 42,
) -> nx.Graph:
    """
    Grafo Barabási–Albert (modelo de attachment preferencial).

    Captura la propiedad de redes "scale-free" típica de muchas redes reales.

    Args:
        n: Número total de vértices.
        m: Número de aristas que cada nuevo nodo añade.
        peso_min, peso_max: Rango de pesos.
        seed: Semilla.
    """
    rng = random.Random(seed)
    G = nx.barabasi_albert_graph(n, m, seed=seed)
    for u, v in G.edges():
        G[u][v]["weight"] = rng.uniform(peso_min, peso_max)
    return G


def generar_grid(
    filas: int,
    columnas: int,
    peso_min: float = 1.0,
    peso_max: float = 10.0,
    seed: int = 42,
) -> nx.Graph:
    """
    Grafo en cuadrícula con coordenadas (x, y) en cada nodo.

    Útil para probar A* con heurística euclidiana.
    """
    rng = random.Random(seed)
    G = nx.grid_2d_graph(filas, columnas)
    # Renombrar nodos a enteros y guardar coordenadas
    mapping = {(i, j): i * columnas + j for i, j in G.nodes()}
    G = nx.relabel_nodes(G, mapping)
    for (i, j), nodo in mapping.items():
        G.nodes[nodo]["pos"] = (float(i), float(j))
    for u, v in G.edges():
        G[u][v]["weight"] = rng.uniform(peso_min, peso_max)
    return G


if __name__ == "__main__":
    G = generar_erdos_renyi(100, 0.05)
    print(f"Erdős-Rényi: {G.number_of_nodes()} nodos, {G.number_of_edges()} aristas")
    G = generar_barabasi_albert(100, 3)
    print(f"Barabási-Albert: {G.number_of_nodes()} nodos, {G.number_of_edges()} aristas")
    G = generar_grid(10, 10)
    print(f"Grid 10x10: {G.number_of_nodes()} nodos, {G.number_of_edges()} aristas")
