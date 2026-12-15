from Mensajes import Pantalla

pantallita = Pantalla()


pantallita.mensaje_de_bienvenidida()

while True:
    pantallita.mensaje_funciones()
    try:
        Respuesta = int(input("Digita la opción que escoges: "))
    except ValueError:
        print("Eso no es un número, eres como bobo.")
        continue

    if Respuesta < 1 or Respuesta > 6:
        print("Opción no válida, elige entre 1 y 6.")
        continue

    if Respuesta ==5:
        pantallita.mostrar_historial()
        continue

    if Respuesta == 6:
        print("Se cerrará la aplicación en breve...")
        break
    
    pantallita.respuesta = Respuesta
    pantallita.salida(Respuesta)

    numero1,numero2 = pantallita.perdir_numeros()

    pantallita.resultados(numero1,numero2)





