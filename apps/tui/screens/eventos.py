from textual.screen import Screen
from textual.widgets import Static, Input, Button, DataTable
from textual.containers import Vertical, Container
from apps.cli.BD.conexion import DAO
import asyncio

dao = DAO()


class EventosScreen(Screen):

    BINDINGS = [("escape", "go_back", "Volver")]

    def action_go_back(self):
        self.app.pop_screen()

    def compose(self):
        yield Vertical(
            Static("📅 Gestión de Eventos", id="title"),

            Vertical(
                Button("📋 Listar", id="listar", classes="menu-btn"),
                Button("➕ Registrar", id="registrar", classes="menu-btn"),
                Button("🗑️ Eliminar", id="eliminar", classes="menu-btn"),
                id="menu",
            ),

            Container(id="content"),
        )

    # ==========================================================================
    # EVENTOS DE BOTONES
    # ==========================================================================
    async def on_button_pressed(self, event):

        btn = event.button.id

        if btn == "listar":
            await self.listar()

        elif btn == "registrar":
            await self.form_registrar()

        elif btn == "eliminar":
            await self.form_eliminar()

        elif btn == "guardar_evento":
            await self.guardar_evento()

        elif btn == "do_eliminar":
            await self.eliminar_evento()

    # ==========================================================================
    # LISTAR EVENTOS
    # ==========================================================================
    async def listar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        tabla = DataTable(zebra_stripes=True)
        tabla.add_columns("ID", "Nombre", "Descripción", "Fecha", "Lugar")

        rows = await asyncio.to_thread(dao.listarEventos)

        for r in rows:
            tabla.add_row(*[str(x) for x in r])

        cont.mount(tabla)

    # ==========================================================================
    # FORMULARIO REGISTRO
    # ==========================================================================
    async def form_registrar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("➕ Registrar Evento", classes="form-title"))

        campos = [
            ("Nombre", "nombre"),
            ("Descripción", "descripcion"),
            ("Fecha YYYY-MM-DD", "fecha"),
            ("Lugar", "lugar"),
        ]

        for label, idd in campos:
            cont.mount(Input(placeholder=label, id=idd, classes="input"))

        cont.mount(Button("Guardar", id="guardar_evento", classes="confirm-btn"))

    async def guardar_evento(self):
        # Obtener valores
        nombre = self.query_one("#nombre", Input).value
        desc = self.query_one("#descripcion", Input).value
        fecha = self.query_one("#fecha", Input).value
        lugar = self.query_one("#lugar", Input).value

        # Validaciones mínimas
        if not nombre.strip():
            self.app.bell()
            return
        if len(fecha) < 8:
            self.app.bell()
            return

        # Guardar evento por DAO
        await asyncio.to_thread(
            dao.registrarEvento,
            nombre,
            desc,
            fecha,
            lugar,
        )

        # Refrescar lista
        await self.listar()

    # ==========================================================================
    # FORMULARIO ELIMINAR
    # ==========================================================================
    async def form_eliminar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("🗑️ Eliminar Evento", classes="form-title"))
        cont.mount(Input(placeholder="ID del evento", id="id_eliminar"))
        cont.mount(Button("Eliminar", id="do_eliminar", classes="delete-btn"))

    async def eliminar_evento(self):
        id = self.query_one("#id_eliminar", Input).value

        if not id.isdigit():
            self.app.bell()
            return

        await asyncio.to_thread(dao.eliminarEvento, id)

        await self.listar()
