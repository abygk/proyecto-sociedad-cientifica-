from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Button
from textual import events

from apps.tui.widgets import HeaderBar, Sidebar, MainContent

from apps.tui.screens.home import HomeScreen
from apps.tui.screens.cursos import CursosScreen
from apps.tui.screens.eventos import EventosScreen
from apps.tui.screens.proyectos import ProyectosScreen
from apps.tui.screens.usuarios import UsuariosScreen
from apps.tui.screens.categorias import CategoriasScreen


class MainScreen(Screen):

    BINDINGS = [
        ("escape", "go_back", "Volver"),
    ]

    def compose(self) -> ComposeResult:
        yield HeaderBar()
        with Horizontal():
            yield Sidebar(id="sidebar")
            yield MainContent(id="main")

    def on_button_pressed(self, event: Button.Pressed):
        destino = {
            "btn_home": "home",
            "btn_cursos": "cursos",
            "btn_eventos": "eventos",
            "btn_proyectos": "proyectos",
            "btn_usuarios": "usuarios",
            "btn_categorias": "categorias",
        }

        btn = event.button.id

        if btn in destino:
            self.app.push_screen(destino[btn])
        elif btn == "btn_back":
            self.app.pop_screen()

    def action_go_back(self):
        if len(self.app.screen_stack) > 1:
            self.app.pop_screen()
        else:
            self.app.exit("Gracias por usar el sistema 👋")


class MyApp(App):

    CSS_PATH = "styles.css"
    TITLE = "Sociedad Científica COM — TUI"

    SCREENS = {
        "home": HomeScreen,
        "cursos": CursosScreen,
        "eventos": EventosScreen,
        "proyectos": ProyectosScreen,
        "usuarios": UsuariosScreen,
        "categorias": CategoriasScreen,
    }

    def on_mount(self):

        self.push_screen(MainScreen())


if __name__ == "__main__":
    MyApp().run()
