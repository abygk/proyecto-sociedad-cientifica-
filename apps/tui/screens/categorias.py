from textual.screen import Screen
from textual.widgets import Static, Input, Button, DataTable
from textual.containers import Vertical, Container
from apps.cli.BD.conexion import DAO
import asyncio

dao = DAO()


class CategoriasScreen(Screen):

    def compose(self):
        yield Vertical(
            Static("📂 Gestión de Categorías", id="title"),
            Button("📋 Listar", id="listar"),
            Button("➕ Registrar", id="registrar"),
            Button("🗑️ Eliminar", id="eliminar"),
            Container(id="content"),
        )

    async def on_button_pressed(self, event):
        btn = event.button.id

        if btn == "listar":
            await self.listar()
        elif btn == "registrar":
            await self.form_registrar()
        elif btn == "eliminar":
            await self.form_eliminar()

    async def listar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        tabla = DataTable()
        tabla.add_columns("ID", "Nombre")

        rows = await asyncio.to_thread(dao.listarCategorias)

        for r in rows:
            tabla.add_row(str(r[0]), r[1])

        cont.mount(tabla)

    async def form_registrar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("Nueva Categoría"))
        cont.mount(Input(placeholder="Nombre", id="nombre"))
        cont.mount(Button("Guardar", id="guardar"))

    async def form_eliminar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("Eliminar Categoría"))
        cont.mount(Input(placeholder="ID", id="id_eliminar"))
        cont.mount(Button("Eliminar", id="do_eliminar"))
