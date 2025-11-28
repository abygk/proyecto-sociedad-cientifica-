from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Static, Button

from apps.tui.widgets import HeaderBar, Sidebar, MainContent

from apps.tui.screens.home import HomeScreen
from apps.tui.screens.cursos import CursosScreen
from apps.tui.screens.eventos import EventosScreen
from apps.tui.screens.proyectos import ProyectosScreen
from apps.tui.screens.usuarios import UsuariosScreen
from apps.tui.screens.categorias import CategoriasScreen


class MainScreen(Screen):

    def compose(self) -> ComposeResult:
        yield HeaderBar()
        with Horizontal():
            yield Sidebar()
            yield MainContent()

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id

        routes = {
            "btn_home": "home",
            "btn_cursos": "cursos",
            "btn_eventos": "eventos",
            "btn_proyectos": "proyectos",
            "btn_usuarios": "usuarios",
            "btn_categorias": "categorias",
        }

        if btn in routes:
            self.app.push_screen(routes[btn])


class MyApp(App):
    CSS_PATH = "styles.css"
    TITLE = "Sociedad Científica COM - TUI"

    # ⭐ Aquí asignamos teclas
    BINDINGS = [
        ("escape", "back", "Volver"),
    ]

    SCREENS = {
        "home": HomeScreen(),
        "cursos": CursosScreen(),
        "eventos": EventosScreen(),
        "proyectos": ProyectosScreen(),
        "usuarios": UsuariosScreen(),
        "categorias": CategoriasScreen(),
    }

    # ⭐ Acción del ESC
    def action_back(self):
        self.pop_screen()

    def on_mount(self):
        self.push_screen(MainScreen())


if __name__ == "__main__":
    app = MyApp()
    app.run()
