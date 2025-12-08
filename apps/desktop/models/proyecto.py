"""
Modelo de Proyecto
"""

class Proyecto:
    def __init__(self, id=None, titulo="", descripcion="", estado="activo", 
                 responsable="", fecha_creacion=None, usuario_id=None,
                 usuario_nombre="", usuario_apellido=""):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = estado
        self.responsable = responsable
        self.fecha_creacion = fecha_creacion
        self.usuario_id = usuario_id
        self.usuario_nombre = usuario_nombre
        self.usuario_apellido = usuario_apellido
    
    def to_tuple(self):
        """Convierte el objeto a tupla para inserción en BD"""
        return (
            self.titulo,
            self.descripcion,
            self.estado,
            self.responsable,
            self.usuario_id
        )
    
    @staticmethod
    def from_tuple(data):
        """Crea un objeto Proyecto desde una tupla de BD"""
        if data and len(data) >= 7:
            return Proyecto(
                id=data[0],
                titulo=data[1],
                descripcion=data[2],
                estado=data[3],
                responsable=data[4],
                fecha_creacion=data[5],
                usuario_id=data[6],
                usuario_nombre=data[7] if len(data) > 7 else "",
                usuario_apellido=data[8] if len(data) > 8 else ""
            )
        return None
    
    def esta_activo(self):
        """Verifica si el proyecto está activo"""
        return self.estado.lower() == "activo"
    
    def nombre_creador(self):
        """Retorna el nombre completo del creador"""
        if self.usuario_nombre and self.usuario_apellido:
            return f"{self.usuario_nombre} {self.usuario_apellido}"
        return "N/A"
    
    def __str__(self):
        return f"Proyecto({self.id}, {self.titulo}, {self.estado}, {self.responsable})"
    
    def __repr__(self):
        return self.__str__()