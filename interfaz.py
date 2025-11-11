from utilidades import validar_numero, redondear_resultado


class InterfazCalculadora:
    def mostrar_menu(self):
        """Muestra el menú principal de la calculadora"""
        print("\n" + "🎯 MENÚ PRINCIPAL")
        print("─" * 40)
        print("📊 HISTORIAL")
        print("   1. Ver historial de operaciones")
        print("\n🔢 OPERACIONES BÁSICAS")
        print("   2. Suma (+)")
        print("   3. Resta (-)")
        print("   4. Multiplicación (×)")
        print("   5. División (÷)")
        print("\n🚀 OPERACIONES AVANZADAS")
        print("   6. Cuadrado (x²)")
        print("   7. Raíz cuadrada (√)")
        print("   8. Factorial (x!)")
        print("   9. Potencia (x^y)")
        print("  10. Seno (sen x)")
        print("\n  0. Salir")
        print("─" * 40)

    def mostrar_banner_operacion(self, nombre_operacion):
        """Muestra un banner para una operación específica"""
        print(f"\n✨ {nombre_operacion.upper()} ✨")
        print("─" * (len(nombre_operacion) + 6))

    def formatear_resultado(self, operacion, resultado):
        """Formatea el resultado para mostrarlo de manera elegante y legible"""
        try:
            if isinstance(resultado, (int, float)):
                resultado = redondear_resultado(resultado)
        except Exception:
            # En caso de cualquier problema al formatear, usar el valor crudo
            pass
        return f"🎉 {operacion} = {resultado}"

    def mostrar_error(self, mensaje):
        """Muestra mensajes de error de forma estandarizada"""
        print(f"❌ ERROR: {mensaje}")

    def mostrar_exito(self, mensaje):
        """Muestra mensajes de éxito"""
        print(f"✅ {mensaje}")

    def obtener_numero(self, prompt="Ingresa el número: ", allow_float=True):
        """Solicita al usuario un número con validación. Repetirá hasta recibir un número válido.

        Args:
            prompt (str): Texto mostrado al usuario.
            allow_float (bool): Si False, exige que el número sea entero.

        Returns:
            int|float: El número validado.
        """
        while True:
            try:
                entrada = input(prompt)
                numero = validar_numero(entrada)
                # Si no se permiten floats, requerir entero
                if not allow_float and isinstance(numero, float) and not numero.is_integer():
                    raise ValueError("Se espera un número entero")
                # Devolver int si es entero
                if isinstance(numero, float) and numero.is_integer():
                    return int(numero)
                return numero
            except ValueError as e:
                self.mostrar_error(e)