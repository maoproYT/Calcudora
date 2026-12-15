from Mensajes import Pantalla

pantallita = Pantalla()
Respuesta = 0

pantallita.mensaje_de_bienvenidida()
pantallita.mensaje_funciones()
Respuesta = int(input("digita la opción que piensas utilizar:")) 
while Respuesta <1 or Respuesta >5:
    print(f"Se nota que eres down, como vas a escribir {Respuesta}")
    pantallita.mensaje_funciones()
    Respuesta = int(input("digita la opción que piensas utilizar:")) 

pantallita.salida(Respuesta)

numero1,numero2 = pantallita.perdir_numeros()

pantallita.resultados(numero1,numero2)




