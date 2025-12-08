from textual.screen import Screen
from textual.widgets import Static, Input, Button, DataTable
from textual.containers import Vertical, Container
from apps.cli.BD.conexion import DAO
import asyncio

dao = DAO()


class CategoriasScreen(Screen):

    BINDINGS = [("escape", "go_back", "Volver")]

    def action_go_back(self):
        self.app.pop_screen()

    def compose(self):
        yield Vertical(
            Static("📂 Gestión de Categorías", id="title"),

            Vertical(
                Button("📋 Listar", id="listar", classes="menu-btn"),
                Button("➕ Registrar", id="registrar", classes="menu-btn"),
                Button("🗑️ Eliminar", id="eliminar", classes="menu-btn"),
                id="menu",
            ),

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
        elif btn == "guardar":
            await self.guardar_categoria()
        elif btn == "do_eliminar":
            await self.eliminar_categoria()

    # ============================
    # LISTAR
    # ============================
    async def listar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        tabla = DataTable(zebra_stripes=True)
        tabla.add_columns("ID", "Nombre")

        rows = await asyncio.to_thread(dao.listarCategorias)

        for r in rows:
            tabla.add_row(str(r[0]), r[1])

        cont.mount(tabla)

    # ============================
    # FORMULARIO REGISTRAR
    # ============================
    async def form_registrar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("➕ Nueva Categoría", classes="form-title"))
        cont.mount(Input(placeholder="Nombre", id="nombre"))
        cont.mount(Button("Guardar", id="guardar", classes="confirm-btn"))

    async def guardar_categoria(self):
        nombre = self.query_one("#nombre", Input).value

        if not nombre.strip():
            self.app.bell()
            return

        await asyncio.to_thread(dao.registrarCategoria, nombre)

        await self.listar()

    # ============================
    # FORMULARIO ELIMINAR
    # ============================
    async def form_eliminar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("🗑️ Eliminar Categoría", classes="form-title"))
        cont.mount(Input(placeholder="ID a eliminar", id="id_eliminar"))
        cont.mount(Button("Eliminar", id="do_eliminar", classes="delete-btn"))

    async def eliminar_categoria(self):
        id = self.query_one("#id_eliminar", Input).value

        if not id.isdigit():
            self.app.bell()
            return

        await asyncio.to_thread(dao.eliminarCategoria, id)

        await self.listar()
