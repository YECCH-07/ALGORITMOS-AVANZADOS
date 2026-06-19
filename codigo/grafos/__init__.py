"""
[OBSOLETO] Este paquete fue renombrado a `codigo/datos/`.

Por favor borra esta carpeta `codigo/grafos/` y usa los módulos en `codigo/datos/`:

    from datos.sinteticos import grafo_erdos_renyi, grafo_barabasi_albert, grafo_grid
    from datos.osm_loader   import descargar_ciudad

Manteniendo este re-export por compatibilidad temporal:
"""
import warnings

warnings.warn(
    "El paquete 'grafos' está obsoleto. Usa 'datos' en su lugar. "
    "Borra la carpeta 'codigo/grafos/' manualmente.",
    DeprecationWarning,
    stacklevel=2,
)

try:
    from datos.sinteticos import (
        grafo_erdos_renyi as generar_erdos_renyi,
        grafo_barabasi_albert as generar_barabasi_albert,
        grafo_grid as generar_grid,
    )
except ImportError:
    pass

__all__ = [
    "generar_erdos_renyi",
    "generar_barabasi_albert",
    "generar_grid",
]
