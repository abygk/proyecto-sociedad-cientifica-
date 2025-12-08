"""
Controlador de Cursos
Maneja la lógica de negocio relacionada con cursos
"""
from db.conexion import DAO
from models.curso import Curso
from datetime import datetime

class CursoController:
    def __init__(self):
        self.dao = DAO()
    
    def registrar(self, titulo, descripcion, categoria_id, fecha_inicio, fecha_fin, instructor):
        """
        Registra un nuevo curso
        Retorna: (success: bool, message: str)
        """
        # Validaciones
        if not all([titulo, descripcion, categoria_id, fecha_inicio, fecha_fin, instructor]):
            return (False, "Todos los campos son obligatorios")
        
        if len(titulo) < 3:
            return (False, "El título debe tener al menos 3 caracteres")
        
        if len(instructor) < 3:
            return (False, "El nombre del instructor debe tener al menos 3 caracteres")
        
        # Validar fechas
        try:
            f_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
            f_fin = datetime.strptime(fecha_fin, "%Y-%m-%d").date()
            
            if f_fin < f_inicio:
                return (False, "La fecha de fin no puede ser anterior a la fecha de inicio")
            
        except ValueError:
            return (False, "Formato de fecha inválido. Use YYYY-MM-DD")
        
        # Crear curso
        curso = Curso(
            titulo=titulo.strip(),
            descripcion=descripcion.strip(),
            categoria_id=categoria_id,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            instructor=instructor.strip()
        )
        
        # Registrar en BD
        exito = self.dao.registrarCurso(curso.to_tuple())
        
        if exito:
            return (True, f"Curso '{curso.titulo}' registrado exitosamente")
        else:
            return (False, "Error al registrar curso en la base de datos")
    
    def listar_todos(self):
        """
        Lista todos los cursos
        Retorna: lista de objetos Curso
        """
        datos = self.dao.listarCursos()
        cursos = [Curso.from_tuple(data) for data in datos]
        return [c for c in cursos if c is not None]
    
    def eliminar(self, id_curso):
        """
        Elimina un curso por ID
        Retorna: (success: bool, message: str)
        """
        if not id_curso:
            return (False, "ID de curso no válido")
        
        exito = self.dao.eliminarCurso(id_curso)
        
        if exito:
            return (True, "Curso eliminado exitosamente")
        else:
            return (False, "Error al eliminar curso")
    
    def buscar_por_instructor(self, instructor):
        """
        Busca cursos por instructor
        Retorna: lista de objetos Curso
        """
        cursos = self.listar_todos()
        return [c for c in cursos if instructor.lower() in c.instructor.lower()]
    
    def buscar_por_categoria(self, categoria_id):
        """
        Busca cursos por categoría
        Retorna: lista de objetos Curso
        """
        cursos = self.listar_todos()
        return [c for c in cursos if c.categoria_id == categoria_id]
    
    def obtener_activos(self):
        """
        Obtiene cursos activos (que no han terminado)
        Retorna: lista de objetos Curso
        """
        from datetime import date
        cursos = self.listar_todos()
        hoy = date.today()
        return [c for c in cursos if c.fecha_fin and c.fecha_fin >= hoy]