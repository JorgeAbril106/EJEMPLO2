from ObjetoPersona import Persona

semana = ["Domingo","Lunes","Martes","Miercoles","Viernes"]

print(semana[0])
print(semana[0:3])
semana.append("Sabado")
print(semana)

#Ciclo for, me permite recorrer la lista elemento por elemento

for dia in semana:
    print("Hoy es dia: ",dia)

calificaciones = [2.5,3,4.5,1,2.8]

print(len(calificaciones))

promedio = 0

for nota in calificaciones:
    print(nota*0.2)
    promedio = promedio + (nota*0.2)

print("El promedio es: ",promedio)

listaNumeros = [3,7,9,23,12,52]

sumatoria=0
for numero in listaNumeros:
    sumatoria = sumatoria + numero

print(sumatoria)

listaPersonas = []
persona1 = Persona(1057,"Jorge",31)
persona2 = Persona(123,"Alejandra",30)
listaPersonas.append(persona1.to_json())
listaPersonas.append(persona2.to_json())
print(listaPersonas)