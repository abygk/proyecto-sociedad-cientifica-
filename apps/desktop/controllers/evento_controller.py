"""
Controlador de Eventos
Maneja la lógica de negocio relacionada con eventos
"""
from db.conexion import DAO
from models.evento import Evento
from datetime import datetime

class EventoController:
    def __init__(self):
        self.dao = DAO()
    
    def registrar(self, nombre, descripcion, fecha, lugar):
        """
        Registra un nuevo evento
        Retorna: (success: bool, message: str)
        """
        # Validaciones
        if not all([nombre, descripcion, fecha, lugar]):
            return (False, "Todos los campos son obligatorios")
        
        if len(nombre) < 3:
            return (False, "El nombre debe tener al menos 3 caracteres")
        
        if len(lugar) < 3:
            return (False, "El lugar debe tener al menos 3 caracteres")
        
        # Validar fecha
        try:
            fecha_obj = datetime.strptime(fecha, "%Y-%m-%d").date()
        except ValueError:
            return (False, "Formato de fecha inválido. Use YYYY-MM-DD")
        
        # Crear evento
        evento = Evento(
            nombre=nombre.strip(),
            descripcion=descripcion.strip(),
            fecha=fecha,
            lugar=lugar.strip()
        )
        
        # Registrar en BD
        exito = self.dao.registrarEvento(evento.to_tuple())
        
        if exito:
            return (True, f"Evento '{evento.nombre}' registrado exitosamente")
        else:
            return (False, "Error al registrar evento en la base de datos")
    
    def listar_todos(self):
        """
        Lista todos los eventos
        Retorna: lista de objetos Evento
        """
        datos = self.dao.listarEventos()
        eventos = [Evento.from_tuple(data) for data in datos]
        return [e for e in eventos if e is not None]
    
    def eliminar(self, id_evento):
        """
        Elimina un evento por ID
        Retorna: (success: bool, message: str)
        """
        if not id_evento:
            return (False, "ID de evento no válido")
        
        exito = self.dao.eliminarEvento(id_evento)
        
        if exito:
            return (True, "Evento eliminado exitosamente")
        else:
            return (False, "Error al eliminar evento")
    
    def obtener_proximos(self):
        """
        Obtiene eventos próximos (en los próximos 30 días)
        Retorna: lista de objetos Evento
        """
        from datetime import date, timedelta
        eventos = self.listar_todos()
        hoy = date.today()
        limite = hoy + timedelta(days=30)
        return [e for e in eventos if e.fecha and hoy <= e.fecha <= limite]
    
    def obtener_pasados(self):
        """
        Obtiene eventos pasados
        Retorna: lista de objetos Evento
        """
        from datetime import date
        eventos = self.listar_todos()
        hoy = date.today()
        return [e for e in eventos if e.fecha and e.fecha < hoy]
    
    def buscar_por_lugar(self, lugar):
        """
        Busca eventos por lugar
        Retorna: lista de objetos Evento
        """
        eventos = self.listar_todos()
        return [e for e in eventos if lugar.lower() in e.lugar.lower()]