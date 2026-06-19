"""
Carga de redes viales reales desde OpenStreetMap usando OSMnx.

Requiere: pip install osmnx
"""

from typing import Optional

import networkx as nx


def descargar_ciudad(
    nombre: str,
    network_type: str = "drive",
    cache: bool = True,
) -> nx.MultiDiGraph:
    """
    Descarga la red vial de una ciudad desde OpenStreetMap.

    Args:
        nombre: Nombre de la ciudad/zona (ej. "Cusco, Peru", "Lima, Peru",
                "Manhattan, New York, USA").
        network_type: Tipo de red: 'drive', 'walk', 'bike', 'all'.
        cache: Si True, guarda el grafo localmente para no re-descargarlo.

    Returns:
        Grafo MultiDiGraph con coordenadas geográficas en cada nodo.
    """
    try:
        import osmnx as ox
    except ImportError:
        raise ImportError(
            "OSMnx no está instalado. Ejecuta: pip install osmnx"
        )

    ox.settings.use_cache = cache
    G = ox.graph_from_place(nombre, network_type=network_type)

    # OSMnx ya añade 'x' e 'y' a los nodos (longitud, latitud)
    # y 'length' a las aristas (en metros). Lo renombramos a 'weight':
    for u, v, data in G.edges(data=True):
        data["weight"] = data.get("length", 1.0)

    return G


def simplificar_a_grafo_simple(G: nx.MultiDiGraph) -> nx.DiGraph:
    """
    Convierte el MultiDiGraph de OSMnx a un DiGraph simple
    (quedándose con la arista de menor peso entre cada par).
    """
    H = nx.DiGraph()
    H.add_nodes_from(G.nodes(data=True))
    for u, v, data in G.edges(data=True):
        peso = data.get("weight", data.get("length", 1.0))
        if H.has_edge(u, v):
            if peso < H[u][v]["weight"]:
                H[u][v]["weight"] = peso
        else:
            H.add_edge(u, v, weight=peso)
    return H


def ejemplos_ciudades():
    """Lista sugerida de ciudades para benchmarking."""
    return [
        "Cusco, Peru",
        "Lima, Peru",
        "Arequipa, Peru",
        "Manhattan, New York City, USA",
        "Paris, France",
        "Tokyo, Japan",
    ]


if __name__ == "__main__":
    print("Ciudades sugeridas:", ejemplos_ciudades())
    print("\nPara descargar Cusco:")
    print(">>> G = descargar_ciudad('Cusco, Peru')")
    print(">>> print(G.number_of_nodes(), G.number_of_edges())")
