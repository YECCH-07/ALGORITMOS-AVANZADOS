# Prompt: Implementar un algoritmo en Python

Copia, pega y completa los `[campos]`:

---

Implementa el algoritmo **[NOMBRE_DEL_ALGORITMO]** en Python para nuestro proyecto de comparación de algoritmos SSSP.

**Archivo destino:** `codigo/algoritmos/[nombre_archivo].py`

**Interfaz unificada (TODOS los algoritmos deben seguirla):**

```python
from typing import Dict, List, Tuple, Optional
import networkx as nx

def shortest_path(
    G: nx.Graph,
    source: int,
    target: Optional[int] = None,
    weight: str = "weight"
) -> Tuple[Dict[int, float], Dict[int, int], dict]:
    """
    Calcula caminos más cortos desde 'source'.

    Args:
        G: Grafo de NetworkX (puede ser dirigido o no).
        source: Nodo origen.
        target: Si se especifica, termina al alcanzarlo (point-to-point).
        weight: Nombre del atributo de peso de las aristas.

    Returns:
        dist: Diccionario nodo -> distancia mínima desde source.
        parent: Diccionario nodo -> nodo predecesor en el camino más corto.
        stats: Métricas: nodos_explorados, aristas_relajadas, tiempo_ejecucion.
    """
    ...
```

**Requisitos técnicos:**
1. **Type hints obligatorios** en toda la firma.
2. **Docstring estilo Google** en español.
3. **Comentarios en español** explicando los pasos no triviales.
4. **Estructuras de datos correctas:**
   - Dijkstra/A\*: `heapq` (min-heap binario)
   - Bellman-Ford: relajación iterativa V-1 veces
   - BFS: `collections.deque`
   - Bidirectional: dos heaps + criterio de parada correcto
5. **Manejo de errores:** ValueError si hay pesos negativos en Dijkstra/A\*.
6. **Métricas** en el dict `stats`:
   - `nodos_explorados`: cuántos nodos sacó del heap/cola
   - `aristas_relajadas`: cuántas aristas evaluó
   - `tiempo_ejecucion`: segundos (usar `time.perf_counter()`)
7. **Test mínimo** al final del archivo dentro de `if __name__ == "__main__":` con un grafo de juguete (ej. 5 nodos) y verificación contra `nx.shortest_path` de NetworkX.

**Lo que NO quiero:**
- No uses la implementación de NetworkX disfrazada — implementa el algoritmo desde cero.
- No imports innecesarios.
- No uses recursión profunda donde una iteración funciona mejor.

**Para A\* específicamente:** la heurística debe ser parámetro:
```python
def shortest_path_a_star(G, source, target, weight="weight", heuristic=None):
    ...
```
donde `heuristic(u, v) -> float` es admisible (típicamente distancia Haversine si los nodos tienen `pos = (lat, lon)`).
