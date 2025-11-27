from BD.conexion import DAO
import funciones

dao = DAO()

def menuPrincipal():
    while True:
        print("\n========= MENÚ GENERAL =========")
        print("1. Categorías")
        print("2. Cursos")
        print("3. Eventos")
        print("4. Usuarios")
        print("5. Proyectos")
        print("6. Inscripciones")
        print("7. Salir")
        print("================================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menuCategorias()
        elif opcion == "2":
            menuCursos()
        elif opcion == "3":
            menuEventos()
        elif opcion == "4":
            menuUsuarios()
        elif opcion == "5":
            menuProyectos()
        elif opcion == "6":
            print("Módulo de inscripciones (pendiente)")
        elif opcion == "7":
            print("Gracias por usar el sistema.")
            break
        else:
            print("Opción inválida.")


# ======================================================
# SUBMENÚS
# ======================================================

def menuCategorias():
    while True:
        print("\n=== CATEGORÍAS ===")
        print("1. Listar")
        print("2. Registrar")
        print("3. Eliminar")
        print("4. Volver")

        op = input("Seleccione: ")

        if op == "1":
            categorias = dao.listarCategorias()
            funciones.listarCategorias(categorias)

        elif op == "2":
            nombre = input("Ingrese nombre: ")
            dao.registrarCategoria(nombre)

        elif op == "3":
            categorias = dao.listarCategorias()
            funciones.listarCategorias(categorias)
            id = input("Ingrese ID a eliminar: ")
            dao.eliminarCategoria(id)

        elif op == "4":
            break


def menuCursos():
    while True:
        print("\n=== CURSOS ===")
        print("1. Listar")
        print("2. Registrar")
        print("3. Eliminar")
        print("4. Volver")

        op = input("Seleccione: ")

        if op == "1":
            cursos = dao.listarCursos()
            funciones.listarCursos(cursos)

        elif op == "2":
            curso = funciones.pedirDatosRegistroCurso()
            dao.registrarCurso(curso)

        elif op == "3":
            cursos = dao.listarCursos()
            funciones.listarCursos(cursos)
            id = input("Ingrese ID a eliminar: ")
            dao.eliminarCurso(id)

        elif op == "4":
            break


def menuEventos():
    while True:
        print("\n=== EVENTOS ===")
        print("1. Listar")
        print("2. Registrar")
        print("3. Eliminar")
        print("4. Volver")

        op = input("Seleccione: ")

        if op == "1":
            eventos = dao.listarEventos()
            funciones.listarEventos(eventos)

        elif op == "2":
            evento = funciones.pedirDatosRegistroEvento()
            dao.registrarEvento(evento)

        elif op == "3":
            eventos = dao.listarEventos()
            funciones.listarEventos(eventos)
            id = input("Ingrese ID a eliminar: ")
            dao.eliminarEvento(id)

        elif op == "4":
            break


def menuUsuarios():
    while True:
        print("\n=== USUARIOS ===")
        print("1. Listar")
        print("2. Registrar")
        print("3. Eliminar")
        print("4. Volver")

        op = input("Seleccione: ")

        if op == "1":
            usuarios = dao.listarUsuarios()
            funciones.listarUsuarios(usuarios)

        elif op == "2":
            usuario = funciones.pedirDatosRegistroUsuario()
            dao.registrarUsuario(usuario)

        elif op == "3":
            usuarios = dao.listarUsuarios()
            funciones.listarUsuarios(usuarios)
            id = input("Ingrese ID a eliminar: ")
            dao.eliminarUsuario(id)

        elif op == "4":
            break


def menuProyectos():
    while True:
        print("\n=== PROYECTOS ===")
        print("1. Listar")
        print("2. Registrar")
        print("3. Eliminar")
        print("4. Volver")

        op = input("Seleccione: ")

        if op == "1":
            proyectos = dao.listarProyectos()
            funciones.listarProyectos(proyectos)

        elif op == "2":
            proyecto = funciones.pedirDatosRegistroProyecto()
            dao.registrarProyecto(proyecto)

        elif op == "3":
            proyectos = dao.listarProyectos()
            funciones.listarProyectos(proyectos)
            id = input("ID a eliminar: ")
            dao.eliminarProyecto(id)

        elif op == "4":
            break
        else:
            print("Opción inválida.")



menuPrincipal()
