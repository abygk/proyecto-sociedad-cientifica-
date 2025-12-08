from textual.screen import Screen
from textual.widgets import Static, Input, Button, DataTable
from textual.containers import Vertical, Container
from apps.cli.BD.conexion import DAO
import asyncio

dao = DAO()


class CursosScreen(Screen):

    BINDINGS = [("escape", "go_back", "Volver")]

    def action_go_back(self):
        self.app.pop_screen()

    def compose(self):
        yield Vertical(
            Static("📘 Gestión de Cursos", id="title"),

            Vertical(
                Button("📋 Listar", id="listar", classes="menu-btn"),
                Button("➕ Registrar", id="registrar", classes="menu-btn"),
                Button("🗑️ Eliminar", id="eliminar", classes="menu-btn"),
                id="menu",
            ),

            Container(id="content"),
        )

    # =====================================================================
    # EVENTOS DE BOTONES
    # =====================================================================
    async def on_button_pressed(self, event):

        btn = event.button.id

        if btn == "listar":
            await self.listar()

        elif btn == "registrar":
            await self.form_registrar()

        elif btn == "eliminar":
            await self.form_eliminar()

        elif btn == "guardar_curso":
            await self.guardar_curso()

        elif btn == "do_eliminar":
            await self.eliminar_curso()

    # =====================================================================
    # LISTAR
    # =====================================================================
    async def listar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        tabla = DataTable(zebra_stripes=True)
        tabla.add_columns("ID", "Título", "Descripción", "Cat", "Inicio", "Fin", "Inst")

        rows = await asyncio.to_thread(dao.listarCursos)

        for r in rows:
            tabla.add_row(*[str(x) for x in r])

        cont.mount(tabla)

    # =====================================================================
    # FORMULARIO REGISTRAR
    # =====================================================================
    async def form_registrar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("➕ Registrar Curso", classes="form-title"))

        campos = [
            ("Título", "titulo"),
            ("Descripción", "descripcion"),
            ("Categoría ID", "categoria_id"),
            ("Fecha inicio YYYY-MM-DD", "inicio"),
            ("Fecha fin YYYY-MM-DD", "fin"),
            ("Instructor", "inst"),
        ]

        for label, idd in campos:
            cont.mount(Input(placeholder=label, id=idd, classes="input"))

        cont.mount(Button("Guardar", id="guardar_curso", classes="confirm-btn"))

    async def guardar_curso(self):
        # Leer inputs
        titulo = self.query_one("#titulo", Input).value
        desc = self.query_one("#descripcion", Input).value
        cat = self.query_one("#categoria_id", Input).value
        inicio = self.query_one("#inicio", Input).value
        fin = self.query_one("#fin", Input).value
        inst = self.query_one("#inst", Input).value

        # Validaciones mínimas
        if not titulo.strip():
            self.app.bell()
            return
        if not cat.isdigit():
            self.app.bell()
            return

        # Llamar al DAO
        await asyncio.to_thread(
            dao.registrarCurso,
            titulo,
            desc,
            cat,
            inicio,
            fin,
            inst,
        )

        # Mostrar lista actualizada
        await self.listar()

    # =====================================================================
    # FORMULARIO ELIMINAR
    # =====================================================================
    async def form_eliminar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("🗑️ Eliminar Curso", classes="form-title"))
        cont.mount(Input(placeholder="ID del curso", id="id_eliminar"))
        cont.mount(Button("Eliminar", id="do_eliminar", classes="delete-btn"))

    async def eliminar_curso(self):
        id = self.query_one("#id_eliminar", Input).value

        if not id.isdigit():
            self.app.bell()
            return

        await asyncio.to_thread(dao.eliminarCurso, id)

        await self.listar()
