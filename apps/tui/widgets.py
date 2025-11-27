from textual.widgets import Static, Button
from textual.containers import Vertical


class HeaderBar(Static):
    def __init__(self):
        super().__init__("📁 Proyecto Sociedad", id="header")


class Sidebar(Vertical):
    """Sidebar con botones navegables."""

    def compose(self):
        yield Button("🏠 Inicio", id="btn_home", classes="sidebar-item")
        yield Button("📚 Cursos", id="btn_cursos", classes="sidebar-item")
        yield Button("🎉 Eventos", id="btn_eventos", classes="sidebar-item")
        yield Button("📁 Proyectos", id="btn_proyectos", classes="sidebar-item")
        yield Button("👤 Usuarios", id="btn_usuarios", classes="sidebar-item")
        yield Button("🏷 Categorías", id="btn_categorias", classes="sidebar-item")


class MainContent(Static):
    def __init__(self):
        super().__init__(
            "Bienvenido a tu aplicación con Textual\n\nSeleccione una opción del menú.",
            id="main"
        )
