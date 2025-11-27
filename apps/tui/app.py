from textual.app import App
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Static

from apps.tui.widgets import HeaderBar, Sidebar, MainContent

# Importa tus pantallas
from apps.tui.screens.home import HomeScreen
from apps.tui.screens.cursos import CursosScreen
from apps.tui.screens.eventos import EventosScreen
from apps.tui.screens.proyectos import ProyectosScreen
from apps.tui.screens.usuarios import UsuariosScreen
from apps.tui.screens.categorias import CategoriasScreen


class MainScreen(Screen):

    def compose(self):
        yield HeaderBar()
        with Horizontal():
            yield Sidebar()
            yield MainContent()

    # Maneja clics del sidebar
    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id

        if btn == "btn_home":
            self.app.push_screen("home")
        elif btn == "btn_cursos":
            self.app.push_screen("cursos")
        elif btn == "btn_eventos":
            self.app.push_screen("eventos")
        elif btn == "btn_proyectos":
            self.app.push_screen("proyectos")
        elif btn == "btn_usuarios":
            self.app.push_screen("usuarios")
        elif btn == "btn_categorias":
            self.app.push_screen("categorias")


class MyApp(App):
    CSS_PATH = "styles.css"
    TITLE = "Proyecto Sociedad"

    SCREENS = {
        "home": HomeScreen(),
        "cursos": CursosScreen(),
        "eventos": EventosScreen(),
        "proyectos": ProyectosScreen(),
        "usuarios": UsuariosScreen(),
        "categorias": CategoriasScreen(),
    }

    def on_mount(self):
        self.push_screen(MainScreen())


if __name__ == "__main__":
    app = MyApp()
    app.run()
