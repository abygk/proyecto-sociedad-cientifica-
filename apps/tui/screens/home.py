from textual.screen import Screen
from textual.containers import Container
from apps.tui.widgets import TitleBox, RobotBox

class HomeScreen(Screen):

    def compose(self):
        yield Container(
            TitleBox("🤖 Bienvenido al Sistema de la Sociedad Científica ✨"),
            RobotBox()
        )
