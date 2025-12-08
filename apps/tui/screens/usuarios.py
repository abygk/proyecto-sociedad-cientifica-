from textual.screen import Screen
from textual.widgets import Static, Input, Button, DataTable
from textual.containers import Vertical, Container
from apps.cli.BD.conexion import DAO
import asyncio

dao = DAO()


class UsuariosScreen(Screen):

    BINDINGS = [("escape", "go_back", "Volver")]

    def action_go_back(self):
        self.app.pop_screen()

    def compose(self):
        yield Vertical(
            Static("👥 Gestión de Usuarios", id="title"),

            Vertical(
                Button("📋 Listar", id="listar", classes="menu-btn"),
                Button("➕ Registrar", id="registrar", classes="menu-btn"),
                Button("🗑️ Eliminar", id="eliminar", classes="menu-btn"),
                id="menu",
            ),

            Container(id="content"),
        )

    # ======================================================================
    # BOTONES
    # ======================================================================
    async def on_button_pressed(self, event):

        btn = event.button.id

        if btn == "listar":
            await self.listar()

        elif btn == "registrar":
            await self.form_registrar()

        elif btn == "eliminar":
            await self.form_eliminar()

        elif btn == "guardar_usuario":
            await self.guardar_usuario()

        elif btn == "do_eliminar":
            await self.eliminar_usuario()

    # ======================================================================
    # LISTAR USUARIOS
    # ======================================================================
    async def listar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        tabla = DataTable(zebra_stripes=True)
        tabla.add_columns("ID", "Nombre", "Apellido", "Email", "Pass", "Fecha Registro")

        rows = await asyncio.to_thread(dao.listarUsuarios)

        for r in rows:
            tabla.add_row(*[str(x) for x in r])

        cont.mount(tabla)

    # ======================================================================
    # FORMULARIO REGISTRO
    # ======================================================================
    async def form_registrar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("➕ Registrar Usuario", classes="form-title"))

        campos = [
            ("Nombre", "nombre"),
            ("Apellido", "apellido"),
            ("Email", "email"),
            ("Password", "password"),
            ("Fecha YYYY-MM-DD", "fecha_registro")
        ]

        for label, idd in campos:
            cont.mount(Input(placeholder=label, id=idd, classes="input"))

        cont.mount(Button("Guardar", id="guardar_usuario", classes="confirm-btn"))

    # ======================================================================
    # GUARDAR USUARIO (CORREGIDO)
    # ======================================================================
    async def guardar_usuario(self):
        nombre = self.query_one("#nombre", Input).value
        apellido = self.query_one("#apellido", Input).value
        email = self.query_one("#email", Input).value
        password = self.query_one("#password", Input).value
        fecha = self.query_one("#fecha_registro", Input).value


        if not email or "@" not in email:
            self.app.bell()
            return
        if len(password) < 4:
            self.app.bell()
            return

        usuario = {
            "nombre": nombre,
            "apellido": apellido,
            "email": email,
            "password": password,
            "fecha_registro": fecha,
        }

        await asyncio.to_thread(dao.registrarUsuario, usuario)

        await self.listar()

    # ======================================================================
    # FORMULARIO ELIMINAR
    # ======================================================================
    async def form_eliminar(self):
        cont = self.query_one("#content", Container)
        cont.remove_children()

        cont.mount(Static("🗑️ Eliminar Usuario", classes="form-title"))
        cont.mount(Input(placeholder="ID del usuario", id="id_eliminar"))
        cont.mount(Button("Eliminar", id="do_eliminar", classes="delete-btn"))

    # ======================================================================
    # ELIMINAR USUARIO
    # ======================================================================
    async def eliminar_usuario(self):
        idd = self.query_one("#id_eliminar", Input).value

        if not idd.isdigit():
            self.app.bell()
            return

        await asyncio.to_thread(dao.eliminarUsuario, idd)

        await self.listar()
