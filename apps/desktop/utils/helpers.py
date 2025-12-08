"""
Funciones auxiliares para la aplicación desktop
"""
from datetime import datetime, date

def formatear_fecha(fecha_obj, formato="%d/%m/%Y"):
    """
    Formatea un objeto date a string
    """
    if not fecha_obj:
        return "N/A"
    
    if isinstance(fecha_obj, str):
        try:
            fecha_obj = datetime.strptime(fecha_obj, "%Y-%m-%d").date()
        except:
            return fecha_obj
    
    return fecha_obj.strftime(formato)

def fecha_a_string_db(fecha_obj):
    """
    Convierte un objeto date al formato de BD (YYYY-MM-DD)
    """
    if not fecha_obj:
        return None
    
    if isinstance(fecha_obj, str):
        return fecha_obj
    
    return fecha_obj.strftime("%Y-%m-%d")

def calcular_dias_diferencia(fecha1, fecha2):
    """
    Calcula la diferencia en días entre dos fechas
    """
    try:
        if isinstance(fecha1, str):
            fecha1 = datetime.strptime(fecha1, "%Y-%m-%d").date()
        if isinstance(fecha2, str):
            fecha2 = datetime.strptime(fecha2, "%Y-%m-%d").date()
        
        diferencia = (fecha2 - fecha1).days
        return diferencia
    except:
        return 0

def truncar_texto(texto, max_length=50):
    """
    Trunca un texto si es muy largo
    """
    if not texto:
        return ""
    
    if len(texto) <= max_length:
        return texto
    
    return texto[:max_length - 3] + "..."

def obtener_fecha_actual():
    """
    Retorna la fecha actual en formato YYYY-MM-DD
    """
    return date.today().strftime("%Y-%m-%d")

def es_fecha_pasada(fecha_str):
    """
    Verifica si una fecha ya pasó
    """
    try:
        if isinstance(fecha_str, str):
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
        else:
            fecha = fecha_str
        
        return fecha < date.today()
    except:
        return False

def es_fecha_proxima(fecha_str, dias=7):
    """
    Verifica si una fecha está próxima (en los próximos N días)
    """
    try:
        from datetime import timedelta
        
        if isinstance(fecha_str, str):
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
        else:
            fecha = fecha_str
        
        hoy = date.today()
        limite = hoy + timedelta(days=dias)
        
        return hoy <= fecha <= limite
    except:
        return False

def formato_lista_para_combobox(lista_objetos, attr_id='id', attr_nombre='nombre'):
    """
    Formatea una lista de objetos para usar en un Combobox de Tkinter
    Retorna: (lista_display, dict_mapeo)
    """
    lista_display = []
    dict_mapeo = {}
    
    for obj in lista_objetos:
        id_val = getattr(obj, attr_id, None)
        nombre_val = getattr(obj, attr_nombre, "Sin nombre")
        
        display = f"{id_val} - {nombre_val}"
        lista_display.append(display)
        dict_mapeo[display] = id_val
    
    return lista_display, dict_mapeo

def centrar_ventana(ventana, ancho=None, alto=None):
    """
    Centra una ventana de Tkinter en la pantalla
    """
    ventana.update_idletasks()
    
    if ancho and alto:
        ventana.geometry(f"{ancho}x{alto}")
    
    ancho_ventana = ventana.winfo_width()
    alto_ventana = ventana.winfo_height()
    ancho_pantalla = ventana.winfo_screenwidth()
    alto_pantalla = ventana.winfo_screenheight()
    
    x = (ancho_pantalla // 2) - (ancho_ventana // 2)
    y = (alto_pantalla // 2) - (alto_ventana // 2)
    
    ventana.geometry(f"+{x}+{y}")