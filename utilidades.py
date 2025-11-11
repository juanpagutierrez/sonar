def validar_numero(valor):
    """
    Valida y convierte un string a número (int o float)
    
    Args:
        valor (str): El valor a convertir
        
    Returns:
        int or float: El número convertido
        
    Raises:
        ValueError: Si el valor no es un número válido
    """
    if valor is None:
        raise ValueError("Valor vacío")

    # Normalizar entrada: quitar espacios y aceptar coma como separador decimal
    texto = str(valor).strip().replace(',', '.')
    if texto == '':
        raise ValueError("Valor vacío")

    try:
        numero = float(texto)
        # Si es entero, devolver como int
        if numero.is_integer():
            return int(numero)
        return numero
    except ValueError:
        raise ValueError(f"'{valor}' no es un número válido")


def validar_entero(valor):
    """Valida que el valor sea un entero (acepta strings numericos). Devuelve int."""
    numero = validar_numero(valor)
    if isinstance(numero, float) and not numero.is_integer():
        raise ValueError("Se requiere un número entero")
    return int(numero)

def es_entero(numero):
    """Verifica si un número es entero"""
    return isinstance(numero, int) or (isinstance(numero, float) and numero.is_integer())

def redondear_resultado(resultado, decimales=6):
    """
    Redondea un resultado a un número específico de decimales
    
    Args:
        resultado: El número a redondear
        decimales (int): Número de decimales a mantener
        
    Returns:
        Número redondeado
    """
    if isinstance(resultado, int):
        return resultado
    if isinstance(resultado, float):
        return round(resultado, decimales)
    return resultado

def formatear_numero_grande(numero):
    """
    Formatea números grandes para mejor legibilidad
    
    Args:
        numero: El número a formatear
        
    Returns:
        str: Número formateado como string
    """
    if abs(numero) >= 1e6:
        return f"{numero:.2e}"
    elif abs(numero) < 0.001 and numero != 0:
        return f"{numero:.2e}"
    else:
        return str(redondear_resultado(numero))

def calcular_porcentaje(valor, porcentaje):
    """
    Calcula un porcentaje de un valor
    
    Args:
        valor: El valor base
        porcentaje: El porcentaje a calcular
        
    Returns:
        El resultado del cálculo
    """
    return (valor * porcentaje) / 100