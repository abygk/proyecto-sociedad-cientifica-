"""
Módulo de modelos para la aplicación desktop
"""
from .usuario import Usuario
from .curso import Curso
from .evento import Evento
from .proyecto import Proyecto
from .categoria import Categoria

__all__ = [
    'Usuario',
    'Curso',
    'Evento',
    'Proyecto',
    'Categoria'
]