from BD.conexion import DAO
import funciones

def menuPrincipal():
    continuar = True
    while (continuar):
        opcionCorrecta =False
        while (not opcionCorrecta):
            print("============MENU PRINCIPAL==============")
            print("1.- listar cursos")
            print("2.- Registar cursos")
            print("3.- Actualizar cursos")
            print("4.- Eliminar cursos")
            print("5.- Salir")
            print("========================================")
            
            opcion = int(input("Seleccione una opcion: "))

            if opcion < 1 or opcion > 5:
                print("Opción incorrecta, ingrese nuevamente.... ")
            elif opcion == 5:
                continuar = False
                print("Gracias por usar el sistema!")
                break
            else:
                opcionCorrecta= True
                ejecutarOpcion(opcion)

def ejecutarOpcion(opcion):
    dao = DAO() 
    if opcion==1:
        try:
            cursos = dao.listarCursos()
            if len(cursos)>0:
                funciones.listarCursos(cursos)
            else:
                print("No se encontro cursos...")
        except:
            print("Ocurrio un error...")
    elif opcion ==2:
        curso = funciones.pedirDatosRegistro()
        try:
            dao.registrarCurso(curso)
        except:
            print("Ocurrio un error...")
    elif opcion ==3:
        print ("Actualizacion")
    elif opcion ==4:
        try:
            cursos=dao.listarCursos()
            if len(cursos)>0:
                codigoEliminar= funciones.pedirDatosEliminacion(cursos)
                if not (codigoEliminar ==""):
                    dao.eliminarCurso(codigoEliminar)
                else:
                    print("Codigo de curso no encontrado...")
            else:
                print("Codigo de curso no encontrado...") 
   
        except:
            print("Ocurrio un error...")
    else:
        print ("Opcion invalida...")

menuPrincipal()
