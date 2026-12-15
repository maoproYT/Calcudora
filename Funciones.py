
class Operando():
    #Aquí ocurre el funcionamiento básico de cada operación
    def Sumando(self,a,b):
        print(f"se realizará la suma de {a} + b")
        return a+b

    def Restando(self,a,b):
        print(f"se realizará la resta de {a} - {b}")
        return (abs(a-b))

    def Multiplicar(self,a,b):
        print(f"se realizará la multiplicacion de {a} * {b}")
        return a*b

    def dividir(self,a,b):
        #evitar  incoherencias dividiendo en 0
        if b == 0:
            print("No es posible dividir entre {b}, intenta algo diferente")
            return None
        return a / b
         