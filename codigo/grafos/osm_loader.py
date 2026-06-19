"""
Cargador de grafos viales desde OpenStreetMap usando OSMnx.

Permite descargar redes viales de cualquier ciudad del mundo.
"""

import os
import pickle
from typing import Tuple

import networkx as nx

try:
    import osmnx as ox
    OSMNX_DISPONIBLE = True
except ImportError:
    OSMNX_DISPONIBLE = False


def descargar_red_vial(
    lugar: str,
    tipo_red: str = "drive",
    cache_dir: str = "datos/osm_cache",
) -> nx.Graph:
    """
    Descarga la red vial de un lugar especificado.

    Args:
        lugar: Nombre del lugar, ej. "Cusco, Peru" o "Manhattan, New York, USA".
        tipo_red: "drive" (automóviles), "walk" (peatonal), "bike" (bicicleta), "all".
        cache_dir: Carpeta de caché para no re-descargar.

    Returns:
        Grafo NetworkX con:
            - Atributo 'length' en aristas (metros).
            - Atributos 'x' (longitud) e 'y' (latitud) en nodos.
    """
    if not OSMNX_DISPONIBLE:
        raise ImportError("Instala osmnx: pip install osmnx")

    os.makedirs(cache_dir, exist_ok=True)
    cache_path = os.path.join(cache_dir, f"{lugar.replace(', ', '_')}_{tipo_red}.gpickle")

    if os.path.exists(cache_path):
        print(f"Cargando desde caché: {cache_path}")
        with open(cache_path, "rb") as f:
            G = pickle.load(f)
    else:
        print(f"Descargando red vial de {lugar} (esto puede tardar)...")
        G = ox.graph_from_place(lugar, network_type=tipo_red)
        with open(cache_path, "wb") as f:
            pickle.dump(G, f)

    # Convertir a grafo simple no dirigido y usar 'length' como 'weight'
    G = nx.Graph(G) if not isinstance(G, nx.Graph) else G
    for u, v, data in G.edges(data=True):
        if "length" in data:
            G[u][v]["weight"] = float(data["length"])

    return G


def descargar_red_punto(
    lat: float,
    lon: float,
    radio_metros: int = 2000,
    tipo_red: str = "drive",
) -> nx.Graph:
    """Descarga la red vial alrededor de un punto (lat, lon)."""
    if not OSMNX_DISPONIBLE:
        raise ImportError("Instala osmnx: pip install osmnx")
    G = ox.graph_from_point((lat, lon), dist=radio_metros, network_type=tipo_red)
    G = nx.Graph(G)
    for u, v, data in G.edges(data=True):
        if "length" in data:
            G[u][v]["weight"] = float(data["length"])
    return G


if __name__ == "__main__":
    if not OSMNX_DISPONIBLE:
        print("OSMnx no instalado. Ejecuta: pip install osmnx")
    else:
        G = descargar_red_vial("Cusco, Peru")
        print(f"Cusco: {G.number_of_nodes()} nodos, {G.number_of_edges()} aristas")
