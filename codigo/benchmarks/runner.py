"""
Framework para ejecutar un algoritmo y medir sus métricas.
"""

import importlib
import time
import tracemalloc
from typing import Callable, Optional

import networkx as nx
import pandas as pd


ALGORITMOS_DISPONIBLES = {
    "bfs": "algoritmos.bfs",
    "dijkstra": "algoritmos.dijkstra",
    "bellman_ford": "algoritmos.bellman_ford",
    "a_star": "algoritmos.a_star",
    "bidirectional_dijkstra": "algoritmos.bidirectional_dijkstra",
    "bidirectional_a_star": "algoritmos.bidirectional_a_star",
}


def cargar_algoritmo(nombre: str) -> Callable:
    """Importa dinámicamente la función `shortest_path` del algoritmo."""
    if nombre not in ALGORITMOS_DISPONIBLES:
        raise ValueError(
            f"Algoritmo desconocido: {nombre}. Opciones: {list(ALGORITMOS_DISPONIBLES.keys())}"
        )
    mod = importlib.import_module(ALGORITMOS_DISPONIBLES[nombre])
    return mod.shortest_path


def ejecutar_un_experimento(
    algoritmo: str,
    G: nx.Graph,
    source: int,
    target: Optional[int] = None,
    medir_memoria: bool = True,
) -> dict:
    """
    Ejecuta un único algoritmo sobre un grafo y devuelve sus métricas.

    Args:
        algoritmo: Nombre del algoritmo ('dijkstra', 'a_star', ...).
        G: Grafo.
        source, target: nodos origen y destino.
        medir_memoria: Si True, mide pico de memoria con tracemalloc.

    Returns:
        Dict con todas las métricas.
    """
    fn = cargar_algoritmo(algoritmo)

    if medir_memoria:
        tracemalloc.start()

    try:
        if algoritmo in ("a_star", "bidirectional_a_star", "bidirectional_dijkstra"):
            dist, parent, stats = fn(G, source, target=target)
        else:
            dist, parent, stats = fn(G, source, target=target)
    except NotImplementedError:
        return {
            "algoritmo": algoritmo,
            "estado": "NO_IMPLEMENTADO",
            "n": G.number_of_nodes(),
            "m": G.number_of_edges(),
        }

    pico_memoria_kb = None
    if medir_memoria:
        _, pico = tracemalloc.get_traced_memory()
        pico_memoria_kb = pico / 1024
        tracemalloc.stop()

    resultado = {
        "estado": "OK",
        "n": G.number_of_nodes(),
        "m": G.number_of_edges(),
        "source": source,
        "target": target,
        **stats,
        "pico_memoria_kb": pico_memoria_kb,
    }

    if target is not None and target in dist:
        resultado["distancia_objetivo"] = dist[target]

    return resultado


def benchmark_multiple_runs(
    algoritmo: str,
    G: nx.Graph,
    source: int,
    target: Optional[int] = None,
    runs: int = 10,
) -> pd.DataFrame:
    """
    Ejecuta el algoritmo varias veces y devuelve un DataFrame con todas las corridas.
    """
    filas = []
    for i in range(runs):
        res = ejecutar_un_experimento(algoritmo, G, source, target, medir_memoria=False)
        res["run"] = i
        filas.append(res)
    return pd.DataFrame(filas)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, "..")
    from datos.sinteticos import grafo_grid

    G = grafo_grid(20, 20)
    res = ejecutar_un_experimento("dijkstra", G, source=0, target=399)
    print("Dijkstra en grid 20x20:")
    for k, v in res.items():
        print(f"  {k}: {v}")
