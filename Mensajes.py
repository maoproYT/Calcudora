class Pantalla():
    def __init__(self):
        #simplificar mensajes
        self.opciones = ["Sumar","Restar","Multiplicar","Dividir","Salir"]
    def mensaje_de_bienvenidida(self):
        print("Bienvenido a la calculadora final")

    def mensaje_funciones(self):
        #para evitar escribirlos y dar las opciones en una tupla directamente
        print("Estas son las opciones que tienes/n")
        for i, opciones in enumerate(self.opciones):
            print(f" {i+1}. {opciones}")

    def salida(self, respuesta):
        #mensaje de pereza
        print(f"escogiste la opción  {respuesta}")
        
        