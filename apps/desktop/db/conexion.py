import mysql.connector
from mysql.connector import Error

class DAO:
    def __init__(self):
        """Inicializa la conexión a la base de datos"""
        try:
            self.conexion = mysql.connector.connect(
                host='localhost',
                port=3306,
                user='root',
                password='',
                database='Sociedadcom'  # ← TU BASE DE DATOS
            )
            if self.conexion.is_connected():
                print("✓ Conexión exitosa a la base de datos")
        except Error as ex:
            print(f"ERROR al conectar: {ex}")
            self.conexion = None
    
    # ==================== CATEGORÍAS ====================
    
    def listarCategorias(self):
        """Listar todas las categorías"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM categorias ORDER BY nombre ASC")
            resultado = cursor.fetchall()
            cursor.close()
            return resultado if resultado else []
        except Error as ex:
            print(f"Error al listar categorías: {ex}")
            return []
    
    def registrarCategoria(self, nombre):
        """Registrar una nueva categoría"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("INSERT INTO categorias (nombre) VALUES (%s)", (nombre,))
            self.conexion.commit()
            cursor.close()
            print("Categoría registrada.")
            return True
        except Error as ex:
            print(f"Error al registrar categoría: {ex}")
            return False
    
    def eliminarCategoria(self, id):
        """Eliminar categoría por ID"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM categorias WHERE id = %s", (id,))
            self.conexion.commit()
            cursor.close()
            print("Categoría eliminada.")
            return True
        except Error as ex:
            print(f"Error al eliminar categoría: {ex}")
            return False
    
    # ==================== CURSOS ====================
    
    def listarCursos(self):
        """Listar todos los cursos con información de categoría"""
        try:
            cursor = self.conexion.cursor()
            query = """
                SELECT c.id, c.titulo, c.descripcion, c.categoria_id, 
                       c.fecha_inicio, c.fecha_fin, c.instructor,
                       cat.nombre as categoria_nombre
                FROM cursos c
                LEFT JOIN categorias cat ON c.categoria_id = cat.id
                ORDER BY c.titulo ASC
            """
            cursor.execute(query)
            resultado = cursor.fetchall()
            cursor.close()
            return resultado if resultado else []
        except Error as ex:
            print(f"Error al listar cursos: {ex}")
            return []
    
    def registrarCurso(self, curso):
        """Registrar un nuevo curso"""
        try:
            cursor = self.conexion.cursor()
            sql = """INSERT INTO cursos 
            (titulo, descripcion, categoria_id, fecha_inicio, fecha_fin, instructor)
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, curso)
            self.conexion.commit()
            cursor.close()
            print("Curso Registrado!")
            return True
        except Error as ex:
            print(f"Error al registrar curso: {ex}")
            return False
    
    def eliminarCurso(self, id):
        """Eliminar curso por ID"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM cursos WHERE id = %s", (id,))
            self.conexion.commit()
            cursor.close()
            print("Curso eliminado.")
            return True
        except Error as ex:
            print(f"Error al eliminar curso: {ex}")
            return False
    
    # ==================== EVENTOS ====================
    
    def listarEventos(self):
        """Listar todos los eventos"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM eventos ORDER BY fecha DESC")
            resultado = cursor.fetchall()
            cursor.close()
            return resultado if resultado else []
        except Error as ex:
            print(f"Error al listar eventos: {ex}")
            return []
    
    def registrarEvento(self, data):
        """Registrar un nuevo evento"""
        try:
            cursor = self.conexion.cursor()
            sql = """INSERT INTO eventos (nombre, descripcion, fecha, lugar)
                     VALUES (%s, %s, %s, %s)"""
            cursor.execute(sql, data)
            self.conexion.commit()
            cursor.close()
            print("Evento registrado.")
            return True
        except Error as ex:
            print(f"Error al registrar evento: {ex}")
            return False
    
    def eliminarEvento(self, id):
        """Eliminar evento por ID"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM eventos WHERE id=%s", (id,))
            self.conexion.commit()
            cursor.close()
            print("Evento eliminado.")
            return True
        except Error as ex:
            print(f"Error al eliminar evento: {ex}")
            return False
    
    # ==================== USUARIOS ====================
    
    def listarUsuarios(self):
        """Listar todos los usuarios"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM usuarios ORDER BY fecha_registro DESC")
            resultado = cursor.fetchall()
            cursor.close()
            return resultado if resultado else []
        except Error as ex:
            print(f"Error al listar usuarios: {ex}")
            return []
    
    def registrarUsuario(self, data):
        """Registrar un nuevo usuario"""
        try:
            cursor = self.conexion.cursor()
            sql = """INSERT INTO usuarios 
            (nombre, apellido, email, password, fecha_registro)
            VALUES (%s, %s, %s, %s, NOW())"""
            cursor.execute(sql, data)
            self.conexion.commit()
            cursor.close()
            print("Usuario registrado.")
            return True
        except Error as ex:
            print(f"Error al registrar usuario: {ex}")
            return False
    
    def eliminarUsuario(self, id):
        """Eliminar usuario por ID"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM usuarios WHERE id=%s", (id,))
            self.conexion.commit()
            cursor.close()
            print("Usuario eliminado.")
            return True
        except Error as ex:
            print(f"Error al eliminar usuario: {ex}")
            return False
    
    # ==================== PROYECTOS ====================
    
    def listarProyectos(self):
        """Listar todos los proyectos con información del usuario"""
        try:
            cursor = self.conexion.cursor()
            query = """
                SELECT p.id, p.titulo, p.descripcion, p.estado, 
                       p.responsable, p.fecha_creacion, p.usuario_id,
                       u.nombre, u.apellido
                FROM proyectos p
                LEFT JOIN usuarios u ON p.usuario_id = u.id
                ORDER BY p.fecha_creacion DESC
            """
            cursor.execute(query)
            resultado = cursor.fetchall()
            cursor.close()
            return resultado if resultado else []
        except Error as ex:
            print(f"Error al listar proyectos: {ex}")
            return []
    
    def registrarProyecto(self, data):
        """Registrar un nuevo proyecto"""
        try:
            cursor = self.conexion.cursor()
            sql = """
                INSERT INTO proyectos 
                (titulo, descripcion, estado, responsable, fecha_creacion, usuario_id)
                VALUES (%s, %s, %s, %s, NOW(), %s)
            """
            cursor.execute(sql, data)
            self.conexion.commit()
            cursor.close()
            print("Proyecto registrado.")
            return True
        except Error as ex:
            print(f"Error al registrar proyecto: {ex}")
            return False
    
    def eliminarProyecto(self, id):
        """Eliminar proyecto por ID"""
        try:
            cursor = self.conexion.cursor()
            cursor.execute("DELETE FROM proyectos WHERE id=%s", (id,))
            self.conexion.commit()
            cursor.close()
            print("Proyecto eliminado.")
            return True
        except Error as ex:
            print(f"Error al eliminar proyecto: {ex}")
            return False