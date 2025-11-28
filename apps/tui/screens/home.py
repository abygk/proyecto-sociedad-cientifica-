from textual.app import Screen
from textual.widgets import Static
from textual.containers import ScrollableContainer


ASCII_ART = r"""






                                ░█████╗░██╗░░░░░██╗░░░██╗██████╗░  ░█████╗░██████╗░██╗░░░██╗██████╗░░█████╗░
                                ██╔══██╗██║░░░░░██║░░░██║██╔══██╗  ██╔══██╗██╔══██╗██║░░░██║██╔══██╗██╔══██╗
                                ██║░░╚═╝██║░░░░░██║░░░██║██████╦╝  ██║░░██║██████╔╝██║░░░██║██████╔╝██║░░██║
                                ██║░░██╗██║░░░░░██║░░░██║██╔══██╗  ██║░░██║██╔══██╗██║░░░██║██╔══██╗██║░░██║
                                ╚█████╔╝███████╗╚██████╔╝██████╦╝  ╚█████╔╝██║░░██║╚██████╔╝██║░░██║╚█████╔╝
                                ░╚════╝░╚══════╝░╚═════╝░╚═════╝░  ░╚════╝░╚═╝░░╚═╝░╚═════╝░╚═╝░░╚═╝░╚════╝░

                                ███╗░░░███╗███████╗░█████╗░░█████╗░████████╗██████╗░░█████╗░███╗░░██╗██╗░█████╗░░█████╗░
                                ████╗░████║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗██╔══██╗████╗░██║██║██╔══██╗██╔══██╗
                                ██╔████╔██║█████╗░░██║░░╚═╝███████║░░░██║░░░██████╔╝██║░░██║██╔██╗██║██║██║░░╚═╝███████║
                                ██║╚██╔╝██║██╔══╝░░██║░░██╗██╔══██║░░░██║░░░██╔══██╗██║░░██║██║╚████║██║██║░░██╗██╔══██║
                                ██║░╚═╝░██║███████╗╚█████╔╝██║░░██║░░░██║░░░██║░░██║╚█████╔╝██║░╚███║██║╚█████╔╝██║░░██║
                                ╚═╝░░░░░╚═╝╚══════╝░╚════╝░╚═╝░░╚═╝░░░╚═╝░░░╚═╝░░╚═╝░╚════╝░╚═╝░░╚══╝╚═╝░╚════╝░╚═╝░░╚═╝
"""

INFO_TEXT = """
Somos un grupo de investigación de la Sociedad Científica de la Carrera de Mecánica Electromecánica y Mecatrónica de la Facultad Nacional de Ingeniería – Oruro.
Trabajamos sin fines de lucro y nos dedicamos a desarrollar proyectos, realizar investigaciones, y organizar cursos y eventos relacionados con nuestra área.
Somos un espacio abierto a quienes compartan el interés por la ingeniería y la mecatrónica, promoviendo el aprendizaje, la innovación y el trabajo colaborativo.
"""


class HomeScreen(Screen):

    def compose(self):
        contenido = f"{ASCII_ART}\n\n{INFO_TEXT}"

        yield ScrollableContainer(
            Static(contenido, id="home_text"),
            id="home_scroll"
        )
