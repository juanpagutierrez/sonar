class OperacionesBasicas:
    def sumar(self, a, b):
        """Suma dos números"""
        return a + b
    
    def restar(self, a, b):
        """Resta dos números"""
        return a - b
    
    def multiplicar(self, a, b):
        """Multiplica dos números"""
        return a * b
    
    def dividir(self, a, b):
        """Divide dos números con validación de división por cero"""
        if b == 0:
            raise ZeroDivisionError("No se puede dividir entre cero")
        return a / b
    
    def modulo(self, a, b):
        """Calcula el módulo de dos números"""
        if b == 0:
            raise ZeroDivisionError("No se puede calcular módulo con divisor cero")
        return a % b