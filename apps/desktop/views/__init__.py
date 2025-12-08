"""
Módulo de vistas para la aplicación desktop
"""
from .main_window import MainWindow
from .cursos import CursosView
from .eventos import EventosView
from .categorias import CategoriasView
from .proyectos import ProyectosView
from .usuarios import UsuariosView

__all__ = [
    'MainWindow',
    'CursosView',
    'EventosView',
    'CategoriasView',
    'ProyectosView',
    'UsuariosView'
]