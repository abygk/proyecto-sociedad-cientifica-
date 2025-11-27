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
                database='Sociedadcom'
            )
        except Error as ex:
            print(f"ERROR al conectar: {ex}")

    # ======================================================
    #  CATEGORÍAS
    # ======================================================
    def listarCategorias(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM categorias ORDER BY nombre ASC")
            return cursor.fetchall()
        except Error as ex:
            print(f"Error al listar categorías: {ex}")

    def registrarCategoria(self, nombre):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("INSERT INTO categorias (nombre) VALUES (%s)", (nombre,))
            self.conexion.commit()
            print("Categoría registrada.")
        except Error as ex:
            print(f"Error al registrar categoría: {ex}")

    def eliminarCategoria(self, id):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM categorias WHERE id = %s", (id,))
            self.conexion.commit()
            print("Categoría eliminada.")
        except Error as ex:
            print(f"Error al eliminar categoría: {ex}")

    # ======================================================
    #  CURSOS
    # ======================================================
    def listarCursos(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM cursos ORDER BY titulo ASC")
            return cursor.fetchall()
        except Error as ex:
            print(f"Error al listar cursos: {ex}")

    def registrarCurso(self, curso):
        try:
            cursor = self.conexion.cursor()
            sql = """INSERT INTO cursos 
            (titulo, descripcion, categoria_id, fecha_inicio, fecha_fin, instructor)
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, curso)
            self.conexion.commit()
            print("Curso Registrado!")
        except Error as ex:
            print(f"Error al registrar curso: {ex}")

    def eliminarCurso(self, id):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM cursos WHERE id = %s", (id,))
            self.conexion.commit()
            print("Curso eliminado.")
        except Error as ex:
            print(f"Error al eliminar curso: {ex}")

    # ======================================================
    #  EVENTOS
    # ======================================================
    def listarEventos(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM eventos ORDER BY fecha DESC")
            return cursor.fetchall()
        except Error as ex:
            print(f"Error al listar eventos: {ex}")

    def registrarEvento(self, data):
        try:
            cursor = self.conexion.cursor()
            sql = """INSERT INTO eventos (nombre, descripcion, fecha, lugar)
                     VALUES (%s, %s, %s, %s)"""
            cursor.execute(sql, data)
            self.conexion.commit()
            print("Evento registrado.")
        except Error as ex:
            print(f"Error al registrar evento: {ex}")

    def eliminarEvento(self, id):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM eventos WHERE id=%s", (id,))
            self.conexion.commit()
            print("Evento eliminado.")
        except Error as ex:
            print(f"Error al eliminar evento: {ex}")

    # ======================================================
    #  USUARIOS
    # ======================================================
    def listarUsuarios(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM usuarios ORDER BY fecha_registro DESC")
            return cursor.fetchall()
        except Error as ex:
            print(f"Error al listar usuarios: {ex}")

    def registrarUsuario(self, data):
        try:
            cursor = self.conexion.cursor()
            sql = """INSERT INTO usuarios 
            (nombre, apellido, email, password, fecha_registro)
            VALUES (%s, %s, %s, %s, NOW())"""
            cursor.execute(sql, data)
            self.conexion.commit()
            print("Usuario registrado.")
        except Error as ex:
            print(f"Error al registrar usuario: {ex}")

    def eliminarUsuario(self, id):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM usuarios WHERE id=%s", (id,))
            self.conexion.commit()
            print("Usuario eliminado.")
        except Error as ex:
            print(f"Error al eliminar usuario: {ex}")

    # ======================================================
    # PROYECTOS
    # ======================================================
    def listarProyectos(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM proyectos ORDER BY fecha_creacion DESC")
            return cursor.fetchall()
        except Error as ex:
            print(f"Error al listar proyectos: {ex}")

    def registrarProyecto(self, data):
        try:
            cursor = self.conexion.cursor()
            sql = """
                INSERT INTO proyectos 
                (titulo, descripcion, estado, responsable, fecha_creacion, usuario_id)
                VALUES (%s, %s, %s, %s, NOW(), %s)
            """
            cursor.execute(sql, data)
            self.conexion.commit()
            print("Proyecto registrado.")
        except Error as ex:
            print(f"Error al registrar proyecto: {ex}")

    def eliminarProyecto(self, id):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM proyectos WHERE id=%s", (id,))
            self.conexion.commit()
            print("Proyecto eliminado.")
        except Error as ex:
            print(f"Error al eliminar proyecto: {ex}")

