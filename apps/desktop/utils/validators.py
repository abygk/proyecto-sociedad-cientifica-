"""
Utilidades de validación para la aplicación desktop
"""
import re
from datetime import datetime

def validar_email(email):
    """
    Valida un email
    Retorna: (es_valido: bool, mensaje: str)
    """
    if not email:
        return (False, "El email es obligatorio")
    
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if re.match(patron, email):
        return (True, "Email válido")
    else:
        return (False, "Formato de email inválido")

def validar_password(password):
    """
    Valida una contraseña
    Retorna: (es_valido: bool, mensaje: str)
    """
    if not password:
        return (False, "La contraseña es obligatoria")
    
    if len(password) < 6:
        return (False, "La contraseña debe tener al menos 6 caracteres")
    
    if len(password) > 50:
        return (False, "La contraseña no puede tener más de 50 caracteres")
    
    return (True, "Contraseña válida")

def validar_fecha(fecha_str, formato="%Y-%m-%d"):
    """
    Valida una fecha en formato string
    Retorna: (es_valido: bool, mensaje: str, fecha_obj: date o None)
    """
    if not fecha_str:
        return (False, "La fecha es obligatoria", None)
    
    try:
        fecha_obj = datetime.strptime(fecha_str, formato).date()
        return (True, "Fecha válida", fecha_obj)
    except ValueError:
        return (False, f"Formato de fecha inválido. Use {formato}", None)

def validar_rango_fechas(fecha_inicio_str, fecha_fin_str):
    """
    Valida un rango de fechas
    Retorna: (es_valido: bool, mensaje: str)
    """
    valido_inicio, msg_inicio, fecha_inicio = validar_fecha(fecha_inicio_str)
    if not valido_inicio:
        return (False, f"Fecha inicio: {msg_inicio}")
    
    valido_fin, msg_fin, fecha_fin = validar_fecha(fecha_fin_str)
    if not valido_fin:
        return (False, f"Fecha fin: {msg_fin}")
    
    if fecha_fin < fecha_inicio:
        return (False, "La fecha de fin no puede ser anterior a la fecha de inicio")
    
    return (True, "Rango de fechas válido")

def validar_texto_requerido(texto, nombre_campo, min_length=2, max_length=255):
    """
    Valida un campo de texto requerido
    Retorna: (es_valido: bool, mensaje: str)
    """
    if not texto or not texto.strip():
        return (False, f"{nombre_campo} es obligatorio")
    
    texto_limpio = texto.strip()
    
    if len(texto_limpio) < min_length:
        return (False, f"{nombre_campo} debe tener al menos {min_length} caracteres")
    
    if len(texto_limpio) > max_length:
        return (False, f"{nombre_campo} no puede tener más de {max_length} caracteres")
    
    return (True, f"{nombre_campo} válido")

def validar_numero_positivo(numero, nombre_campo):
    """
    Valida que un número sea positivo
    Retorna: (es_valido: bool, mensaje: str)
    """
    try:
        num = int(numero)
        if num <= 0:
            return (False, f"{nombre_campo} debe ser un número positivo")
        return (True, f"{nombre_campo} válido")
    except (ValueError, TypeError):
        return (False, f"{nombre_campo} debe ser un número válido")

def limpiar_texto(texto):
    """
    Limpia y normaliza un texto
    Retorna: str
    """
    if not texto:
        return ""
    return texto.strip()

def capitalizar_nombre(nombre):
    """
    Capitaliza correctamente un nombre (primera letra mayúscula)
    Retorna: str
    """
    if not nombre:
        return ""
    return nombre.strip().title()