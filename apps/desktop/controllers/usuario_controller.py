"""
Controlador de Usuarios
Maneja la lógica de negocio relacionada con usuarios
"""
from db.conexion import DAO
from models.usuario import Usuario

class UsuarioController:
    def __init__(self):
        self.dao = DAO()
    
    def registrar(self, nombre, apellido, email, password):
        """
        Registra un nuevo usuario
        Retorna: (success: bool, message: str)
        """
        # Validaciones
        if not all([nombre, apellido, email, password]):
            return (False, "Todos los campos son obligatorios")
        
        if len(nombre) < 2:
            return (False, "El nombre debe tener al menos 2 caracteres")
        
        if len(apellido) < 2:
            return (False, "El apellido debe tener al menos 2 caracteres")
        
        if "@" not in email or "." not in email:
            return (False, "El email no es válido")
        
        if len(password) < 6:
            return (False, "La contraseña debe tener al menos 6 caracteres")
        
        # Crear usuario
        usuario = Usuario(
            nombre=nombre.strip().title(),
            apellido=apellido.strip().title(),
            email=email.strip().lower(),
            password=password
        )
        
        # Registrar en BD
        exito = self.dao.registrarUsuario(usuario.to_tuple())
        
        if exito:
            return (True, f"Usuario {usuario.nombre_completo()} registrado exitosamente")
        else:
            return (False, "Error al registrar usuario en la base de datos")
    
    def listar_todos(self):
        """
        Lista todos los usuarios
        Retorna: lista de objetos Usuario
        """
        datos = self.dao.listarUsuarios()
        usuarios = [Usuario.from_tuple(data) for data in datos]
        return [u for u in usuarios if u is not None]
    
    def eliminar(self, id_usuario):
        """
        Elimina un usuario por ID
        Retorna: (success: bool, message: str)
        """
        if not id_usuario:
            return (False, "ID de usuario no válido")
        
        exito = self.dao.eliminarUsuario(id_usuario)
        
        if exito:
            return (True, "Usuario eliminado exitosamente")
        else:
            return (False, "Error al eliminar usuario")
    
    def buscar_por_email(self, email):
        """
        Busca un usuario por email
        Retorna: objeto Usuario o None
        """
        usuarios = self.listar_todos()
        for usuario in usuarios:
            if usuario.email.lower() == email.lower():
                return usuario
        return None
    
    def obtener_por_id(self, id_usuario):
        """
        Obtiene un usuario específico por ID
        Retorna: objeto Usuario o None
        """
        usuarios = self.listar_todos()
        for usuario in usuarios:
            if usuario.id == id_usuario:
                return usuario
        return None