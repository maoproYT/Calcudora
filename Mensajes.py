class Pantalla():
    def __init__(self):
        self.opciones = ["Sumar","Restar","Multiplicar","Dividir","Salir"]
    def mensaje_de_bienvenidida(self):
        print("Bienvenido a la calculadora final")

    def mensaje_funciones(self):
        print("Estas son las opciones que tienes/n")
        for i, opciones in enumerate(self.opciones):
            print(f" {i+1}. {opciones}")
        
        