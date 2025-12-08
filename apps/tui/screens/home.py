from textual.screen import Screen
from textual.widgets import Static


ROBOT = r"""
Quiénes Somos

Somos un grupo de investigación perteneciente a la Sociedad Científica de la Carrera de Mecánica Electromecánica y 
Mecatrónica de la Facultad Nacional de Ingeniería Oruro.
Nuestra organización es sin fines de lucro, impulsada por estudiantes y entusiastas apasionados por la tecnología, 
la ingeniería y la innovación.

Nos dedicamos a desarrollar proyectos, organizar cursos, promover eventos académicos, y realizar investigaciones 
científicas y tecnológicas relacionadas con las áreas de mecánica, electromecánica y mecatrónica.
Creemos firmemente en la colaboración, el aprendizaje continuo y la creación de espacios donde la curiosidad y el 
conocimiento se conviertan en soluciones reales.

Somos un grupo abierto a todas las personas que compartan nuestro interés por la ingeniería y la mecatrónica, sin 
importar su nivel de experiencia; lo importante es la motivación por aprender, aportar y crecer juntos.
"""


class HomeScreen(Screen):

    BINDINGS = [("escape", "go_back", "Volver")]

    def compose(self):
        yield Static("🤖 BIENVENIDO AL SISTEMA", classes="title")
        yield Static("\n\n\n█▀▀ █░░ █░█ █▄▄   █▀█ █▀█ █░█ █▀█ █▀█   █▀▄▀█ █▀▀ █▀▀ ▄▀█ ▀█▀ █▀█ █▀█ █▄░█ █ █▀▀ ▄▀█\n█▄▄ █▄▄ █▄█ █▄█   █▄█ █▀▄ █▄█ █▀▄ █▄█   █░▀░█ ██▄ █▄▄ █▀█ ░█░ █▀▄ █▄█ █░▀█ █ █▄▄ █▀█")
        yield Static(ROBOT, id="robot")
        

    def action_go_back(self):
        self.app.pop_screen()
