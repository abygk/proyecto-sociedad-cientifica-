from textual.screen import Screen
from textual.widgets import Static, Input, Button, DataTable
from textual.containers import Vertical, Container
from apps.cli.BD.conexion import DAO
import asyncio

dao = DAO()


class CursosScreen(Screen):

    def compose(self):
        yield Vertical(
            Static("📘 Gestión de Cursos", id="title"),
            Button("📋 Listar", id="listar"),
            Button("➕ Registrar", id="registrar"),
            Button("🗑️ Eliminar", id="eliminar"),
            Container(id="content"),
        )

    async def on_button_pressed(self, event):

        if event.button.id == "listar":
            await self.listar()

        elif event.button.id == "registrar":
            await self.form_registrar()

        elif event.button.id == "eliminar":
            await self.form_eliminar()

    async def listar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        tabla = DataTable()
        tabla.add_columns("ID", "Título", "Descripción", "Cat", "Inicio", "Fin", "Inst")

        rows = await asyncio.to_thread(dao.listarCursos)

        for r in rows:
            tabla.add_row(*[str(x) for x in r])

        cont.mount(tabla)

    async def form_registrar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        campos = [
            ("Título", "titulo"),
            ("Descripción", "descripcion"),
            ("Categoría ID", "categoria_id"),
            ("Fecha inicio YYYY-MM-DD", "inicio"),
            ("Fecha fin YYYY-MM-DD", "fin"),
            ("Instructor", "inst"),
        ]

        cont.mount(Static("Registrar Curso"))

        for label, idd in campos:
            cont.mount(Input(placeholder=label, id=idd))

        cont.mount(Button("Guardar", id="guardar_curso"))

    async def form_eliminar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("Eliminar Curso"))
        cont.mount(Input(placeholder="ID", id="id_eliminar"))
        cont.mount(Button("Eliminar", id="do_eliminar"))
