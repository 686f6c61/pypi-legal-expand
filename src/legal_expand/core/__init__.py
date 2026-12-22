"""
legal-expand - Core module

@author https://github.com/686f6c61
@repository https://github.com/686f6c61/pypi-legal-expand
@license MIT
@date 12/2025

Módulo core que contiene el motor de expansión, matcher y normalizer.
Agrupa los componentes principales del sistema de procesamiento.

COMPONENTES:
- engine: Motor principal de expansión y orquestación
- matcher: Detección y validación de siglas
- normalizer: Normalización y validación de texto
"""

from .engine import (
    buscar_sigla,
    expandir_siglas,
    listar_siglas,
    obtener_estadisticas,
)
from .matcher import SiglasMatcher, get_matcher
from .normalizer import escape_regex, is_in_special_context, normalize

__all__ = [
    'SiglasMatcher',
    'buscar_sigla',
    'escape_regex',
    'expandir_siglas',
    'get_matcher',
    'is_in_special_context',
    'listar_siglas',
    'normalize',
    'obtener_estadisticas',
]
