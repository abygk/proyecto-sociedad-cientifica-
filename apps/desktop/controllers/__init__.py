"""
Módulo de controladores para la aplicación desktop
"""
from .usuario_controller import UsuarioController
from .curso_controller import CursoController
from .evento_controller import EventoController
from .proyecto_controller import ProyectoController
from .categoria_controller import CategoriaController

__all__ = [
    'UsuarioController',
    'CursoController',
    'EventoController',
    'ProyectoController',
    'CategoriaController'
]