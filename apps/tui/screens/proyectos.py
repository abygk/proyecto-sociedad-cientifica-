from textual.screen import Screen
from textual.widgets import Static
from textual.containers import Vertical

class ProyectosScreen(Screen):

    def compose(self):
        yield Vertical(
            Static("📁 Gestión de Proyectos"),
            Static("Aún no implementado, pero ya tienes la estructura lista 💡")
        )
