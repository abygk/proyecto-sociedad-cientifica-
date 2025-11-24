def listarCursos(cursos):
    print("\nCursos: \n")
    contador = 1
    for cur in cursos:
        datos = (
            "{0}. id: {1} | Título: {2} | f_inicio: {3} | "
            "f_fin: {4} | instructor: {5}"
        )
        print(datos.format(
            contador,      # {0}
            cur[0],        # {1} id
            cur[1],        # {2} titulo
            cur[4],        # {3} fecha_inicio
            cur[5],        # {4} fecha_fin
            cur[6]         # {5} instructor
        ))
        contador += 1
    print(" ")

def pedirDatosRegistro():
    titulo = input("Ingrese titulo: ")
    descripcion = input("Ingrese descripcion: ")
    categoria_id = int(input("Ingrese categoria_id: "))
    fecha_inicio = input("Ingrese fecha de inicio del curso (YYYY-MM-DD): ")
    fecha_fin = input("Ingrese fecha de finalizacion del curso (YYYY-MM-DD): ")
    instructor = input("Ingrese instructor o instituto: ")
    
    curso = (None, titulo, descripcion, categoria_id, fecha_inicio, fecha_fin, instructor)
    return curso

def pedirDatosEliminacion(cursor):
    listarCursos(cursos)
    codigoEliminar = input ("Ingrese el codigo del curso a eliminar: ")
    for cur in cursos:
        if cur[0] == codigoEliminar:
            existeCodigo = True
            break

    if not existeCodigo:
        codigoEliminar = ""

    return codigoEliminar

        
