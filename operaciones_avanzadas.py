import math

class OperacionesAvanzadas:
    def potencia(self, base, exponente):
        """Calcula la potencia de un número"""
        return math.pow(base, exponente)
    
    def raiz_cuadrada(self, numero):
        """Calcula la raíz cuadrada de un número"""
        if numero < 0:
            raise ValueError("No se puede calcular la raíz cuadrada de un número negativo")
        return math.sqrt(numero)
    
    def factorial(self, numero):
        """Calcula el factorial de un número"""
        # Aceptar floats que representen enteros (e.g., 5.0) pero rechazar no enteros
        if isinstance(numero, float):
            if not numero.is_integer():
                raise ValueError("El factorial solo está definido para enteros no negativos")
            numero = int(numero)

        if numero < 0:
            raise ValueError("No existe factorial de números negativos")
        if numero == 0 or numero == 1:
            return 1
        if numero > 100:
            # Limitar el cálculo por seguridad y rendimiento
            raise ValueError("Número demasiado grande para factorial")

        resultado = 1
        for i in range(2, int(numero) + 1):
            resultado *= i
        return resultado
    
    def seno(self, angulo_grados):
        """Calcula el seno de un ángulo en grados"""
        return math.sin(math.radians(angulo_grados))
    
    def coseno(self, angulo_grados):
        """Calcula el coseno de un ángulo en grados"""
        return math.cos(math.radians(angulo_grados))
    
    def tangente(self, angulo_grados):
        """Calcula la tangente de un ángulo en grados"""
        return math.tan(math.radians(angulo_grados))
    
    def logaritmo(self, numero, base=10):
        """Calcula el logaritmo de un número"""
        if numero <= 0:
            raise ValueError("El logaritmo solo está definido para números positivos")
        if base <= 0 or base == 1:
            raise ValueError("La base del logaritmo debe ser positiva y diferente de 1")
        return math.log(numero, base)