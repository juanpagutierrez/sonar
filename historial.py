import datetime
import json
import os

class Historial:
    def __init__(self, archivo_historial="historial_calculadora.json"):
        self.archivo_historial = archivo_historial
        self.operaciones = []
        self.cargar_historial()
    
    def agregar_operacion(self, operacion, resultado):
        """Agrega una operación al historial"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        registro = {
            "timestamp": timestamp,
            "operacion": operacion,
            "resultado": resultado
        }
        self.operaciones.append(registro)
        self.guardar_historial()
    
    def mostrar_historial(self):
        """Muestra el historial de operaciones"""
        if not self.operaciones:
            print("📝 El historial está vacío")
            return
        
        print("\n" + "="*50)
        print("📊 HISTORIAL DE OPERACIONES")
        print("="*50)
        
        for i, registro in enumerate(self.operaciones[-10:], 1):  # Últimas 10 operaciones
            print(f"{i}. [{registro['timestamp']}] {registro['operacion']} = {registro['resultado']}")
        
        print("="*50)
    
    def guardar_historial(self):
        """Guarda el historial en un archivo JSON"""
        try:
            # Escribir de forma atómica: escribir en fichero temporal y luego renombrar
            temp_file = f"{self.archivo_historial}.tmp"
            with open(temp_file, 'w', encoding='utf-8') as archivo:
                json.dump(self.operaciones, archivo, indent=2, ensure_ascii=False)
            # Reemplazar archivo existente
            try:
                os.replace(temp_file, self.archivo_historial)
            except Exception:
                # Fallback si replace falla en algunos entornos
                os.remove(self.archivo_historial) if os.path.exists(self.archivo_historial) else None
                os.rename(temp_file, self.archivo_historial)
        except Exception as e:
            print(f"⚠️  Error guardando historial: {e}")
    
    def cargar_historial(self):
        """Carga el historial desde un archivo JSON"""
        try:
            if os.path.exists(self.archivo_historial):
                with open(self.archivo_historial, 'r', encoding='utf-8') as archivo:
                    try:
                        self.operaciones = json.load(archivo)
                    except json.JSONDecodeError:
                        # Archivo corrupto o vacío -> reiniciar historial
                        print(f"⚠️  Historial corrupto, se reiniciará: {self.archivo_historial}")
                        self.operaciones = []
        except Exception as e:
            print(f"⚠️  Error cargando historial: {e}")
            self.operaciones = []
    
    def limpiar_historial(self):
        """Limpia todo el historial"""
        self.operaciones = []
        self.guardar_historial()
        print("🗑️  Historial limpiado correctamente")