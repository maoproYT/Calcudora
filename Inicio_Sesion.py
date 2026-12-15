from Mensajes import Pantalla

pantallita = Pantalla()


pantallita.mensaje_de_bienvenidida()

while True:
    pantallita.mensaje_funciones()
    try:
        Respuesta = int(input("Digita la opción que piensas utilizar: "))
    except ValueError:
        print("Eso no es un número, intenta de nuevo.")
        continue

    if Respuesta < 1 or Respuesta > 5:
        print("Opción no válida, elige entre 1 y 5.")
        continue

    if Respuesta == 5:
        print("Se cerrará la aplicación en breve...")
        break
    
    pantallita.respuesta = Respuesta
    pantallita.salida(Respuesta)

    numero1,numero2 = pantallita.perdir_numeros()

    pantallita.resultados(numero1,numero2)




