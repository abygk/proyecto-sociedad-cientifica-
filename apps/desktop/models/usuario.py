"""
Modelo de Usuario
"""

class Usuario:
    def __init__(self, id=None, nombre="", apellido="", email="", password=""):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.password = password
    
    def to_tuple(self):
        """Convierte el objeto a tupla para inserción en BD"""
        return (self.nombre, self.apellido, self.email, self.password)
    
    @staticmethod
    def from_tuple(data):
        """Crea un objeto Usuario desde una tupla de BD"""
        if data and len(data) >= 5:
            return Usuario(
                id=data[0],
                nombre=data[1],
                apellido=data[2],
                email=data[3],
                password=data[4]
            )
        return None
    
    def nombre_completo(self):
        """Retorna el nombre completo"""
        return f"{self.nombre} {self.apellido}"
    
    def __str__(self):
        return f"Usuario({self.id}, {self.nombre_completo()}, {self.email})"
    
    def __repr__(self):
        return self.__str__()