import mysql.connector
from mysql.connector import Error

class DAO:
    def __init__(self):
        try:
            self.conexion = mysql.connector.connect(
                host='localhost',
                port=3306,
                user='root',
                password='',
                database='sc'
            )
        except Error as ex:
            print(f"ERROR al conectar: {ex}")

    # -------------------------------------------
    # LISTAR CURSOS
    # -------------------------------------------
    def listarCursos(self):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()
                cursor.execute("SELECT * FROM cursos ORDER BY titulo ASC")
                resultados = cursor.fetchall()
                return resultados
            except Error as ex:
                print(f"Error al listar cursos: {ex}")

    # -------------------------------------------
    # REGISTRAR CURSO
    # -------------------------------------------
    def registrarCurso(self, curso):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                sql = """
                INSERT INTO cursos
                (titulo, descripcion, categoria_id, fecha_inicio, fecha_fin, instructor)
                VALUES (%s, %s, %s, %s, %s, %s)
                """

                cursor.execute(sql, (
                    curso[1],  # titulo
                    curso[2],  # descripcion
                    curso[3],  # categoria_id
                    curso[4],  # fecha_inicio
                    curso[5],  # fecha_fin
                    curso[6]   # instructor
                ))

                self.conexion.commit()
                print("Curso Registrado!!!\n")

            except Error as ex:
                print(f"Error al registrar curso: {ex}")

    # -------------------------------------------
    # ELIMINAR CURSO
    # -------------------------------------------
    def eliminarCurso(self, codigoCursoEliminar):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()
                sql = "DELETE FROM cursos WHERE id = %s"
                cursor.execute(sql, (codigoCursoEliminar,))
                self.conexion.commit()

                print("Curso eliminado!!!\n")

            except Error as ex:
                print("Error al eliminar curso: {0}".format(ex))
