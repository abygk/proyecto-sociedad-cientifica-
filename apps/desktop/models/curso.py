"""
Modelo de Curso
"""

class Curso:
    def __init__(self, id=None, titulo="", descripcion="", categoria_id=None, 
                 fecha_inicio=None, fecha_fin=None, instructor="", categoria_nombre=""):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.categoria_id = categoria_id
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.instructor = instructor
        self.categoria_nombre = categoria_nombre
    
    def to_tuple(self):
        """Convierte el objeto a tupla para inserción en BD"""
        return (
            self.titulo,
            self.descripcion,
            self.categoria_id,
            self.fecha_inicio,
            self.fecha_fin,
            self.instructor
        )
    
    @staticmethod
    def from_tuple(data):
        """Crea un objeto Curso desde una tupla de BD"""
        if data and len(data) >= 7:
            return Curso(
                id=data[0],
                titulo=data[1],
                descripcion=data[2],
                categoria_id=data[3],
                fecha_inicio=data[4],
                fecha_fin=data[5],
                instructor=data[6],
                categoria_nombre=data[7] if len(data) > 7 else ""
            )
        return None
    
    def duracion_dias(self):
        """Calcula la duración del curso en días"""
        if self.fecha_inicio and self.fecha_fin:
            try:
                delta = self.fecha_fin - self.fecha_inicio
                return delta.days
            except:
                return 0
        return 0
    
    def __str__(self):
        return f"Curso({self.id}, {self.titulo}, {self.instructor})"
    
    def __repr__(self):
        return self.__str__()