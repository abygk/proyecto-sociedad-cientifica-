"""
Controlador de Proyectos
Maneja la lógica de negocio relacionada con proyectos
"""
from db.conexion import DAO
from models.proyecto import Proyecto

class ProyectoController:
    def __init__(self):
        self.dao = DAO()
    
    def registrar(self, titulo, descripcion, estado, responsable, usuario_id):
        """
        Registra un nuevo proyecto
        Retorna: (success: bool, message: str)
        """
        # Validaciones
        if not all([titulo, descripcion, estado, responsable, usuario_id]):
            return (False, "Todos los campos son obligatorios")
        
        if len(titulo) < 3:
            return (False, "El título debe tener al menos 3 caracteres")
        
        if len(responsable) < 3:
            return (False, "El nombre del responsable debe tener al menos 3 caracteres")
        
        # Validar estado
        estados_validos = ["activo", "inactivo", "completado", "en pausa"]
        if estado.lower() not in estados_validos:
            return (False, f"Estado debe ser uno de: {', '.join(estados_validos)}")
        
        # Crear proyecto
        proyecto = Proyecto(
            titulo=titulo.strip(),
            descripcion=descripcion.strip(),
            estado=estado.strip().lower(),
            responsable=responsable.strip(),
            usuario_id=usuario_id
        )
        
        # Registrar en BD
        exito = self.dao.registrarProyecto(proyecto.to_tuple())
        
        if exito:
            return (True, f"Proyecto '{proyecto.titulo}' registrado exitosamente")
        else:
            return (False, "Error al registrar proyecto en la base de datos")
    
    def listar_todos(self):
        """
        Lista todos los proyectos
        Retorna: lista de objetos Proyecto
        """
        datos = self.dao.listarProyectos()
        proyectos = [Proyecto.from_tuple(data) for data in datos]
        return [p for p in proyectos if p is not None]
    
    def eliminar(self, id_proyecto):
        """
        Elimina un proyecto por ID
        Retorna: (success: bool, message: str)
        """
        if not id_proyecto:
            return (False, "ID de proyecto no válido")
        
        exito = self.dao.eliminarProyecto(id_proyecto)
        
        if exito:
            return (True, "Proyecto eliminado exitosamente")
        else:
            return (False, "Error al eliminar proyecto")
    
    def obtener_activos(self):
        """
        Obtiene proyectos activos
        Retorna: lista de objetos Proyecto
        """
        proyectos = self.listar_todos()
        return [p for p in proyectos if p.estado.lower() == "activo"]
    
    def obtener_por_usuario(self, usuario_id):
        """
        Obtiene proyectos de un usuario específico
        Retorna: lista de objetos Proyecto
        """
        proyectos = self.listar_todos()
        return [p for p in proyectos if p.usuario_id == usuario_id]
    
    def cambiar_estado(self, id_proyecto, nuevo_estado):
        """
        Cambia el estado de un proyecto (requiere implementar en DAO)
        Retorna: (success: bool, message: str)
        """
        estados_validos = ["activo", "inactivo", "completado", "en pausa"]
        if nuevo_estado.lower() not in estados_validos:
            return (False, f"Estado debe ser uno de: {', '.join(estados_validos)}")
        
        # Aquí necesitarías implementar un método actualizarEstadoProyecto en el DAO
        return (False, "Funcionalidad no implementada aún")
    
    def buscar_por_responsable(self, responsable):
        """
        Busca proyectos por responsable
        Retorna: lista de objetos Proyecto
        """
        proyectos = self.listar_todos()
        return [p for p in proyectos if responsable.lower() in p.responsable.lower()]