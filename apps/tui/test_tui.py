from textual.app import App
from textual.widgets import Static

class DemoApp(App):
    def compose(self):
        yield Static("Si ves esto, Textual funciona", id="ok")

if __name__ == "__main__":
    DemoApp().run()
