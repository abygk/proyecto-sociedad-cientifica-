"""
Módulo de utilidades para la aplicación desktop
"""
from .validators import (
    validar_email,
    validar_password,
    validar_fecha,
    validar_rango_fechas,
    validar_texto_requerido,
    validar_numero_positivo,
    limpiar_texto,
    capitalizar_nombre
)

from .helpers import (
    formatear_fecha,
    fecha_a_string_db,
    calcular_dias_diferencia,
    truncar_texto,
    obtener_fecha_actual,
    es_fecha_pasada,
    es_fecha_proxima,
    formato_lista_para_combobox,
    centrar_ventana
)

__all__ = [
    # Validators
    'validar_email',
    'validar_password',
    'validar_fecha',
    'validar_rango_fechas',
    'validar_texto_requerido',
    'validar_numero_positivo',
    'limpiar_texto',
    'capitalizar_nombre',
    # Helpers
    'formatear_fecha',
    'fecha_a_string_db',
    'calcular_dias_diferencia',
    'truncar_texto',
    'obtener_fecha_actual',
    'es_fecha_pasada',
    'es_fecha_proxima',
    'formato_lista_para_combobox',
    'centrar_ventana'
]