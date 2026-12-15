from Funciones import Operando
operacion =  Operando()
class Pantalla():
    def __init__(self):
        #simplificar mensajes
        self.opciones = ["Sumar","Restar","Multiplicar","Dividir","Salir"]
        self.respuesta = 0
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
        numero1 = int(input("digita el primer número que piensas utilizar:"))
        numero2 = int(input("digita el segundo número que piensas usar:"))
        return numero1, numero2

    def resultados(self,numero1,numero2):
        while self.respuesta <1 or self.respuesta >4:
            if self.respuesta ==1:
                operacion.Sumando(numero1, numero2)
            elif self.respuesta ==2:
                operacion.Restando(numero1,numero2)
            elif self.respuesta ==3:
                operacion.Multiplicar(numero1,numero2)
            elif self.respuesta ==4:
                operacion.dividir(numero1,numero2)
            elif self.respuesta ==5:
                print("Se cerrará la aplicación en breve...")
                break   
            

    


        