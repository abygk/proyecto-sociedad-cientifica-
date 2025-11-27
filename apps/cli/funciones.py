# ==============================
# LISTAR
# ==============================

def listarCursos(cursos):
    print("\n=== Cursos ===\n")
    for c in cursos:
        print(f"ID: {c[0]} | Título: {c[1]} | Inicio: {c[4]} | Fin: {c[5]} | Instructor: {c[6]}")
    print()

def listarCategorias(cat):
    print("\n=== Categorías ===\n")
    for c in cat:
        print(f"ID: {c[0]} | Nombre: {c[1]}")
    print()

def listarEventos(eventos):
    print("\n=== Eventos ===\n")
    for e in eventos:
        print(f"ID: {e[0]} | Nombre: {e[1]} | Fecha: {e[3]} | Lugar: {e[4]}")
    print()

def listarUsuarios(users):
    print("\n=== Usuarios ===\n")
    for u in users:
        print(f"ID: {u[0]} | {u[1]} {u[2]} | Email: {u[3]}")
    print()

# ==============================
# REGISTROS
# ==============================

def pedirDatosRegistroCurso():
    titulo = input("Título: ")
    desc = input("Descripción: ")
    cat = input("ID Categoría: ")
    f_ini = input("Fecha inicio (YYYY-MM-DD): ")
    f_fin = input("Fecha fin (YYYY-MM-DD): ")
    instructor = input("Instructor: ")

    return (titulo, desc, cat, f_ini, f_fin, instructor)

def pedirDatosRegistroEvento():
    nombre = input("Nombre evento: ")
    desc = input("Descripción: ")
    fecha = input("Fecha (YYYY-MM-DD): ")
    lugar = input("Lugar: ")

    return (nombre, desc, fecha, lugar)

def pedirDatosRegistroUsuario():
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    email = input("Email: ")
    password = input("Password: ")

    return (nombre, apellido, email, password)

#=================================
#              PROYECTOS
#=================================
def listarProyectos(lista):
    print("\n=== Proyectos ===\n")
    for p in lista:
        print(
            f"ID: {p[0]} | Título: {p[1]} | Estado: {p[3]} | Responsable: {p[4]} | Usuario ID: {p[6]}"
        )
    print()

def pedirDatosRegistroProyecto():
    titulo = input("Título del proyecto: ")
    descripcion = input("Descripción: ")
    estado = input("Estado (activo / inactivo): ")
    responsable = input("Responsable: ")
    usuario_id = input("ID de usuario creador: ")

    return (titulo, descripcion, estado, responsable, usuario_id)
