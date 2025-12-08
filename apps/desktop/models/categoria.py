"""
Modelo de Categoría
"""

class Categoria:
    def __init__(self, id=None, nombre=""):
        self.id = id
        self.nombre = nombre
    
    def to_tuple(self):
        """Convierte el objeto a tupla para inserción en BD"""
        return (self.nombre,)
    
    @staticmethod
    def from_tuple(data):
        """Crea un objeto Categoria desde una tupla de BD"""
        if data and len(data) >= 2:
            return Categoria(
                id=data[0],
                nombre=data[1]
            )
        return None
    
    def __str__(self):
        return f"Categoria({self.id}, {self.nombre})"
    
    def __repr__(self):
        return self.__str__()