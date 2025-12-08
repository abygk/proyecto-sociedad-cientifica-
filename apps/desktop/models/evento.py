"""
Modelo de Evento
"""

class Evento:
    def __init__(self, id=None, nombre="", descripcion="", fecha=None, lugar=""):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.fecha = fecha
        self.lugar = lugar
    
    def to_tuple(self):
        """Convierte el objeto a tupla para inserción en BD"""
        return (self.nombre, self.descripcion, self.fecha, self.lugar)
    
    @staticmethod
    def from_tuple(data):
        """Crea un objeto Evento desde una tupla de BD"""
        if data and len(data) >= 5:
            return Evento(
                id=data[0],
                nombre=data[1],
                descripcion=data[2],
                fecha=data[3],
                lugar=data[4]
            )
        return None
    
    def es_pasado(self):
        """Verifica si el evento ya pasó"""
        if self.fecha:
            from datetime import date
            return self.fecha < date.today()
        return False
    
    def es_proximo(self):
        """Verifica si el evento es próximo (dentro de 7 días)"""
        if self.fecha:
            from datetime import date, timedelta
            hoy = date.today()
            proximo = hoy + timedelta(days=7)
            return hoy <= self.fecha <= proximo
        return False
    
    def __str__(self):
        return f"Evento({self.id}, {self.nombre}, {self.fecha}, {self.lugar})"
    
    def __repr__(self):
        return self.__str__()