from Funciones import Operando
operacion =  Operando()
class Pantalla():
    def __init__(self):
        #simplificar mensajes
        self.opciones = ["Sumar",
                         "Restar",
                         "Multiplicar",
                         "Dividir",
                         "Mostrar historial",
                         "Salir"
                         ]
        self.respuesta = 0
        self.historial = []
    def mensaje_de_bienvenidida(self):
        print("Bienvenido a la calculadora final")

    def mensaje_funciones(self):
        #para evitar escribirlos y dar las opciones en una tupla directamente
        print("Estas son las opciones que tienes\n")
        for i, opciones in enumerate(self.opciones):
            print(f" {i+1}. {opciones}")

    def salida(self, respuesta):
        #mensaje de pereza
        print(f"escogiste la opción  {respuesta}")

    def perdir_numeros(self):
        while True:
            try:
                numero1 = float(input("Digita el primer número: "))
                numero2 = float(input("Digita el segundo número: "))
                return numero1, numero2
            except ValueError:
                print("Debes escribir números válidos, intenta de nuevo.")


    def resultados(self,numero1,numero2):

        if self.respuesta == 1:
            print(operacion.Sumando(numero1, numero2))
            resultado = operacion.Sumando(numero1, numero2)
            self.historial.append(f"{numero1} + {numero2} = {resultado}")
            print(resultado)

        elif self.respuesta == 2:
            print(operacion.Restando(numero1, numero2))
            resultado = operacion.Restando(numero1, numero2)
            self.historial.append(f"{numero1} - {numero2} = {resultado}")
            print(resultado)


        elif self.respuesta == 3:
            print(operacion.Multiplicar(numero1, numero2))
            resultado = operacion.Multiplicar(numero1, numero2)
            self.historial.append(f"{numero1} * {numero2} = {resultado}")
            print(resultado)

        elif self.respuesta == 4:
            print(operacion.dividir(numero1, numero2))
            resultado = operacion.dividir(numero1, numero2)
            self.historial.append(f"{numero1} / {numero2} = {resultado}")
            print(resultado)


    def mostrar_historial(self):
        if not self.historial:
            print("El historial esta vacio")
            return self.historial
        for i, entrada in enumerate(self.historial):
            print(f"{i+1}. {entrada}")

        
                
            

    


        