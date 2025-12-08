"""
Controlador de Categorías
Maneja la lógica de negocio relacionada con categorías
"""
from db.conexion import DAO
from models.categoria import Categoria

class CategoriaController:
    def __init__(self):
        self.dao = DAO()
    
    def registrar(self, nombre):
        """
        Registra una nueva categoría
        Retorna: (success: bool, message: str)
        """
        # Validaciones
        if not nombre or not nombre.strip():
            return (False, "El nombre de la categoría es obligatorio")
        
        if len(nombre.strip()) < 3:
            return (False, "El nombre debe tener al menos 3 caracteres")
        
        # Verificar si ya existe
        categorias = self.listar_todos()
        for cat in categorias:
            if cat.nombre.lower() == nombre.strip().lower():
                return (False, f"La categoría '{nombre}' ya existe")
        
        # Registrar en BD
        exito = self.dao.registrarCategoria(nombre.strip().title())
        
        if exito:
            return (True, f"Categoría '{nombre}' registrada exitosamente")
        else:
            return (False, "Error al registrar categoría en la base de datos")
    
    def listar_todos(self):
        """
        Lista todas las categorías
        Retorna: lista de objetos Categoria
        """
        datos = self.dao.listarCategorias()
        categorias = [Categoria.from_tuple(data) for data in datos]
        return [c for c in categorias if c is not None]
    
    def eliminar(self, id_categoria):
        """
        Elimina una categoría por ID
        Retorna: (success: bool, message: str)
        """
        if not id_categoria:
            return (False, "ID de categoría no válido")
        
        exito = self.dao.eliminarCategoria(id_categoria)
        
        if exito:
            return (True, "Categoría eliminada exitosamente")
        else:
            return (False, "Error al eliminar categoría. Puede estar en uso por cursos")
    
    def obtener_por_id(self, id_categoria):
        """
        Obtiene una categoría específica por ID
        Retorna: objeto Categoria o None
        """
        categorias = self.listar_todos()
        for cat in categorias:
            if cat.id == id_categoria:
                return cat
        return None
    
    def obtener_nombres_ids(self):
        """
        Obtiene un diccionario de {id: nombre} para usar en dropdowns
        Retorna: dict
        """
        categorias = self.listar_todos()
        return {cat.id: cat.nombre for cat in categorias}