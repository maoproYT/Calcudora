from Mensajes import Pantalla

pantallita = Pantalla()
Respuesta = 0

pantallita.mensaje_de_bienvenidida()
pantallita.mensaje_funciones()
Respuesta = int(input("digita la opción que piensas utilizar:")) 
while Respuesta <1 or Respuesta >4:
    print(f"Se nota que eres down, como vas a escribir {Respuesta}")
    pantallita.mensaje_funciones()

pantallita.salida()

pantallita.perdir_numeros()
pantallita.resultados()




