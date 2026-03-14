import matplotlib.pyplot as plt 
import pandas as pd

notasEstudiantes = pd.read_excel("notas_estudiantes.xlsx")
nombres = ['Jorge','Ana','Luis'] 
edad = [31,28,25]

#Estadisticas descriptivas
promedio = notasEstudiantes['Matematicas'].mean()
print(promedio)
print("Estadisticas descriptivas generales")
print(notasEstudiantes.describe())

x = notasEstudiantes['Nombre']
y = notasEstudiantes['Matematicas']
plt.bar(x,y)
plt.xlabel("Nombres")
plt.ylabel("Nota")
plt.title("Notas de matematicas de estudiantes")
plt.show()

plt.bar(nombres,edad)
plt.xlabel("Nombres")
plt.ylabel("Edad")
plt.title("Edades de personas registradas")
plt.show()

plt.plot(nombres,edad)
plt.xlabel("Nombres")
plt.ylabel("Edad")
plt.title("Edades de personas registradas")
plt.show()

plt.scatter(nombres,edad)
plt.xlabel("Nombres")
plt.ylabel("Edad")
plt.title("Edades de personas registradas")
plt.show()
