from datetime import date 

#COMO GUARDAR DATOS 
#SE DEBE CREAR UNA LISTA DE DATOS
#POR EJEMPLO UNA LISTA DE PERSONAS
personas = [] #ESTO ES UNA LISTA VACIA
fechaHoy = date.today()
usuario = "Usuario sin nombre"

while True:
    print("Menu de opciones")
    print("1. Ingresa tu nombre")
    print("2. Suma dos numeros")
    print("3. Quieres saber la fecha de hoy?")
    print("4. Salir")
    print("5. Ingrese una persona")
    opcion = int(input("Elija una opción"))
    if opcion == 1:
        usuario = input("Ingresa tu nombre: ")
        print("Hola ",usuario," bienvenido")
    elif opcion == 2:
        numero1 = float(input("Ingrese el primer numero"))
        numero2 = float(input("Ingrese el segundo numero"))
        resultado = numero1 + numero2
        print(usuario," el resultado es ",resultado)
    elif opcion == 3:
        print(usuario," La fecha es: ",fechaHoy)
    elif opcion == 5:
        personaNueva = input("Ingresa nombre de la persona")
        #LA FUNCION APPEND ES PARA AGREGAR 
        personas.append(personaNueva)
        print(personas)
    elif opcion == 4:
        break
    else:
        print("Oye elige una opcion valida")