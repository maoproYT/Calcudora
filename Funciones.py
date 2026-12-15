
class Operando():
    def Sumando(a,b):
        print(f"se realizará la suma de {a} + b")
        return a+b

    def Restando(a,b):
        print(f"se realizará la resta de {a} - {b}")
        return (abs(a-b))

    def Multiplicar(a,b):
        print(f"se realizará la multiplicacion de {a} * {b}")
        return a*b

    def dividir(a,b):
        if b == 0:
            print("No es posible dividir entre {b}, intenta algo diferente")
        else:
            a / b
         