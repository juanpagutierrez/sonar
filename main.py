from operaciones_basicas import OperacionesBasicas
from operaciones_avanzadas import OperacionesAvanzadas
from historial import Historial
from interfaz import InterfazCalculadora

def main():
    print("🚀 SUPER CALCULADORA AVANZADA 🚀")
    print("=" * 40)
    
    # Inicializar componentes
    calculadora_basica = OperacionesBasicas()
    calculadora_avanzada = OperacionesAvanzadas()
    historial = Historial()
    interfaz = InterfazCalculadora()
    
    while True:
        interfaz.mostrar_menu()
        opcion = input("\nSelecciona una opción: ")
        
        if opcion == '0':
            print("¡Gracias por usar la Super Calculadora!")
            break
        elif opcion == '1':
            historial.mostrar_historial()
        elif opcion in ['2', '3', '4', '5']:
            realizar_operacion_basica(opcion, calculadora_basica, historial, interfaz)
        elif opcion in ['6', '7', '8', '9', '10']:
            realizar_operacion_avanzada(opcion, calculadora_avanzada, historial, interfaz)
        else:
            print("❌ Opción no válida. Intenta de nuevo.")

def realizar_operacion_basica(opcion, calculadora, historial, interfaz):
    try:
        num1 = interfaz.obtener_numero("Ingresa el primer número: ", allow_float=True)
        num2 = interfaz.obtener_numero("Ingresa el segundo número: ", allow_float=True)
        
        resultado = None
        operacion = ""
        
        if opcion == '2':
            resultado = calculadora.sumar(num1, num2)
            operacion = f"{num1} + {num2}"
        elif opcion == '3':
            resultado = calculadora.restar(num1, num2)
            operacion = f"{num1} - {num2}"
        elif opcion == '4':
            resultado = calculadora.multiplicar(num1, num2)
            operacion = f"{num1} × {num2}"
        elif opcion == '5':
            resultado = calculadora.dividir(num1, num2)
            operacion = f"{num1} ÷ {num2}"
        
        if resultado is not None:
            interfaz.mostrar_exito(interfaz.formatear_resultado(operacion, resultado))
            historial.agregar_operacion(operacion, resultado)
            
    except (ValueError, ZeroDivisionError) as e:
        interfaz.mostrar_error(e)

def realizar_operacion_avanzada(opcion, calculadora, historial, interfaz):
    try:
        resultado = None
        operacion = ""
        
        if opcion == '6':
            num = interfaz.obtener_numero("Ingresa el número: ", allow_float=True)
            resultado = calculadora.potencia(num, 2)
            operacion = f"{num}²"
        elif opcion == '7':
            num = interfaz.obtener_numero("Ingresa el número: ", allow_float=True)
            resultado = calculadora.raiz_cuadrada(num)
            operacion = f"√{num}"
        elif opcion == '8':
            num = interfaz.obtener_numero("Ingresa el número: ", allow_float=False)
            resultado = calculadora.factorial(num)
            operacion = f"{num}!"
        elif opcion == '9':
            base = interfaz.obtener_numero("Ingresa la base: ", allow_float=True)
            exponente = interfaz.obtener_numero("Ingresa el exponente: ", allow_float=True)
            resultado = calculadora.potencia(base, exponente)
            operacion = f"{base}^{exponente}"
        elif opcion == '10':
            angulo = interfaz.obtener_numero("Ingresa el ángulo en grados: ", allow_float=True)
            resultado = calculadora.seno(angulo)
            operacion = f"sen({angulo}°)"
        
        if resultado is not None:
            interfaz.mostrar_exito(interfaz.formatear_resultado(operacion, resultado))
            historial.agregar_operacion(operacion, resultado)
            
    except (ValueError, ArithmeticError) as e:
        interfaz.mostrar_error(e)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSalida por teclado. ¡Hasta luego!")

if __name__ == "__main__":
    main()