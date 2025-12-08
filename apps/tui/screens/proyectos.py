from textual.screen import Screen
from textual.widgets import Static, Input, Button, DataTable
from textual.containers import Vertical, Container
from apps.cli.BD.conexion import DAO
import asyncio

dao = DAO()


class ProyectosScreen(Screen):

    BINDINGS = [("escape", "go_back", "Volver")]

    def action_go_back(self):
        self.app.pop_screen()

    def compose(self):
        yield Vertical(
            Static("📁 Gestión de Proyectos", id="title"),

            Vertical(
                Button("📋 Listar", id="listar", classes="menu-btn"),
                Button("➕ Registrar", id="registrar", classes="menu-btn"),
                Button("🗑️ Eliminar", id="eliminar", classes="menu-btn"),
                id="menu",
            ),

            Container(id="content"),
        )

    # =====================================================================
    # EVENTOS
    # =====================================================================
    async def on_button_pressed(self, event):

        btn = event.button.id

        if btn == "listar":
            await self.listar()

        elif btn == "registrar":
            await self.form_registrar()

        elif btn == "eliminar":
            await self.form_eliminar()

        elif btn == "guardar_proyecto":
            await self.guardar_proyecto()

        elif btn == "do_eliminar":
            await self.eliminar_proyecto()

    # =====================================================================
    # LISTAR
    # =====================================================================
    async def listar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        tabla = DataTable(zebra_stripes=True)

        # COLUMNAS REALES DEL SELECT (7)
        tabla.add_columns(
            "ID",
            "Nombre",
            "Descripción",
            "Estado",
            "Encargado",
            "Fecha creación",
            "Duración (meses)",
        )

        rows = await asyncio.to_thread(dao.listarProyectos)

        if not rows:
            cont.mount(Static("❌ No se pudo conectar a la base de datos.", classes="error"))
            return

        for r in rows:
            tabla.add_row(
                str(r[0]),
                str(r[1]),
                str(r[2]),
                str(r[3]),
                str(r[4]),
                str(r[5]),
                str(r[6]),
            )

        cont.mount(tabla)

    # =====================================================================
    # FORM REGISTRAR
    # =====================================================================
    async def form_registrar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("➕ Registrar Proyecto", classes="form-title"))

        campos = [
            ("Nombre del Proyecto", "nombre"),
            ("Descripción", "descripcion"),
            ("Encargado", "encargado"),
            ("Estado (Activo / En progreso / Terminado)", "estado"),
        ]

        for label, idd in campos:
            cont.mount(Input(placeholder=label, id=idd, classes="input"))

        cont.mount(Button("Guardar", id="guardar_proyecto", classes="confirm-btn"))

    async def guardar_proyecto(self):
        nombre = self.query_one("#nombre", Input).value.strip()
        desc = self.query_one("#descripcion", Input).value.strip()
        encargado = self.query_one("#encargado", Input).value.strip()
        estado = self.query_one("#estado", Input).value.strip()

        if not nombre:
            self.app.bell()
            return

        await asyncio.to_thread(
            dao.registrarProyecto,
            nombre,
            desc,
            encargado,
            estado,
        )

        await self.listar()

    # =====================================================================
    # FORM ELIMINAR
    # =====================================================================
    async def form_eliminar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("🗑️ Eliminar Proyecto", classes="form-title"))
        cont.mount(Input(placeholder="ID del proyecto", id="id_eliminar"))
        cont.mount(Button("Eliminar", id="do_eliminar", classes="delete-btn"))

    async def eliminar_proyecto(self):
        id_texto = self.query_one("#id_eliminar", Input).value.strip()

        if not id_texto.isdigit():
            self.app.bell()
            return

        id_num = int(id_texto)

        await asyncio.to_thread(dao.eliminarProyecto, id_num)

        await self.listar()
