# Código del Proyecto — Algoritmos de Caminos Más Cortos

## Estructura

```
codigo/
├── README.md
├── requirements.txt
├── algoritmos/             ← Implementaciones individuales
│   ├── __init__.py
│   ├── bfs.py
│   ├── dijkstra.py
│   ├── bellman_ford.py
│   ├── a_star.py
│   ├── bidirectional_dijkstra.py
│   └── bidirectional_a_star.py
├── grafos/                 ← Generación y carga de grafos
│   ├── __init__.py
│   ├── sinteticos.py       ← Erdős-Rényi, Barabási-Albert, grid
│   ├── osm_loader.py       ← Descarga desde OpenStreetMap
│   └── dimacs_loader.py    ← Lectura de archivos DIMACS
├── benchmarks/             ← Framework de evaluación
│   ├── __init__.py
│   ├── runner.py           ← Orquesta los experimentos
│   └── metricas.py         ← Cálculo de métricas
├── visualizacion/          ← Gráficos y mapas
│   └── plots.py
└── datos/                  ← Datasets descargados (gitignore)
```

## Instalación

```bash
cd codigo
python -m venv .venv
source .venv/bin/activate    # Linux/Mac
# .venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

## Uso rápido

```python
import networkx as nx
from algoritmos.dijkstra import shortest_path

G = nx.erdos_renyi_graph(100, 0.05)
for u, v in G.edges():
    G[u][v]["weight"] = 1.0

dist, parent, stats = shortest_path(G, source=0)
print(f"Tiempo: {stats['tiempo_ejecucion']:.4f}s")
print(f"Nodos explorados: {stats['nodos_explorados']}")
```

## Ejecutar benchmarks

```bash
python -m benchmarks.runner --dataset cusco --algorithms dijkstra,a_star,bfs
```
