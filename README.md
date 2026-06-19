# Comparación de Algoritmos para Caminos Más Cortos: Dijkstra vs. Nuevos Avances en Complejidad Sub-Óptima

**UNSAAC — Algoritmos Avanzados — Mag. Raúl Huillca Huallparimachi**

Código fuente y experimentos del proyecto semestral que compara el algoritmo clásico de Dijkstra con algoritmos que rompen la barrera O(m + n log n) en el modelo de comparación y suma: Thorup (1999) O(m) y Duan et al. (STOC 2025) O(m log²/³ n).

## Algoritmos implementados

| Algoritmo | Archivo | Complejidad | Característica |
|-----------|---------|-------------|----------------|
| BFS | `algoritmos/bfs.py` | O(n + m) | Baseline para grafos sin pesos |
| Dijkstra | `algoritmos/dijkstra.py` | O((n+m) log n) | Heap binario, verificado contra NetworkX |
| Bellman-Ford | `algoritmos/bellman_ford.py` | O(n·m) | Soporta pesos negativos, detecta ciclos |
| A* | `algoritmos/a_star.py` | O((n+m) log n) | Heurísticas: Haversine, Euclidiana, cero |
| Bidirectional Dijkstra | `algoritmos/bidirectional_dijkstra.py` | — | Búsqueda simultánea origen↔destino |
| Bidirectional A* | `algoritmos/bidirectional_a_star.py` | — | Combina A* + búsqueda bidireccional |

## Instalación

```bash
git clone https://github.com/YECCH-07/ALGORITMOS-AVANZADOS.git
cd ALGORITMOS-AVANZADOS/codigo
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Ejecutar benchmarks

```bash
cd codigo
python -m benchmarks.compare_all
```

Resultados en `resultados_benchmark.csv`.

## Estructura

```
codigo/
├── algoritmos/          ← Implementaciones (6 algoritmos)
├── benchmarks/          ← Framework de evaluación
│   ├── runner.py        ← Orquestador de experimentos
│   └── compare_all.py   ← Comparación sistemática
├── datos/               ← Generadores de grafos
│   ├── sinteticos.py    ← Erdős–Rényi, Barabási–Albert, Grid
│   └── osm_loader.py    ← Carga desde OpenStreetMap
├── grafos/              ← [DEPRECADO] Usar datos/ en su lugar
├── graficos/            ← Gráficas generadas
└── requirements.txt
```

## Reproducibilidad

- Semillas fijas: `random.seed(42)`, `numpy.random.seed(42)`
- Entorno: Python 3.12.3, dependencias exactas en `requirements.txt`
- Hardware de referencia: Intel i7-12700KF, 62 GB RAM, Ubuntu 24.04
