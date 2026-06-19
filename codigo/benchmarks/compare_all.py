"""
Compara los seis algoritmos sobre los mismos grafos y genera tablas/gráficas.

Uso:
    python -m benchmarks.compare_all
"""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))

from benchmarks.runner import ejecutar_un_experimento, ALGORITMOS_DISPONIBLES
from datos.sinteticos import grafo_erdos_renyi, grafo_barabasi_albert, grafo_grid


def comparar_en_grafo(G, source: int, target: int, etiqueta: str) -> pd.DataFrame:
    """Ejecuta los 6 algoritmos en el mismo grafo y devuelve un DataFrame."""
    resultados = []
    for alg in ALGORITMOS_DISPONIBLES.keys():
        # Algoritmos que requieren target
        if alg in ("a_star", "bidirectional_a_star", "bidirectional_dijkstra"):
            res = ejecutar_un_experimento(alg, G, source, target=target)
        else:
            res = ejecutar_un_experimento(alg, G, source, target=None)
        res["grafo"] = etiqueta
        resultados.append(res)
    return pd.DataFrame(resultados)


def main():
    print("=" * 70)
    print("Benchmark comparativo de algoritmos SSSP")
    print("=" * 70)

    todos = []

    # 1. Grid 50x50
    G = grafo_grid(50, 50)
    df = comparar_en_grafo(G, 0, 2499, "Grid 50x50")
    todos.append(df)
    print("\n--- Grid 50x50 ---")
    print(df[["algoritmo", "estado", "tiempo_ejecucion", "nodos_explorados"]].to_string(index=False))

    # 2. Erdős-Rényi denso
    G = grafo_erdos_renyi(500, 0.1)
    df = comparar_en_grafo(G, 0, 499, "ER 500 p=0.1")
    todos.append(df)
    print("\n--- Erdős-Rényi 500 nodos, p=0.1 ---")
    print(df[["algoritmo", "estado", "tiempo_ejecucion", "nodos_explorados"]].to_string(index=False))

    # 3. Barabási-Albert disperso
    G = grafo_barabasi_albert(1000, 3)
    df = comparar_en_grafo(G, 0, 999, "BA 1000 m=3")
    todos.append(df)
    print("\n--- Barabási-Albert 1000 nodos ---")
    print(df[["algoritmo", "estado", "tiempo_ejecucion", "nodos_explorados"]].to_string(index=False))

    # Guardar resultados
    resultados_finales = pd.concat(todos, ignore_index=True)
    out = Path("resultados_benchmark.csv")
    resultados_finales.to_csv(out, index=False)
    print(f"\n[OK] Resultados guardados en {out.resolve()}")


if __name__ == "__main__":
    main()
