# Clase Estudiante

class Estudiante:
    def __init__(self, nombre, carrera, calificacion):
        self.nombre = nombre
        self.carrera = carrera
        self.calificacion = calificacion

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Carrera:", self.carrera)
        print("Calificación:", self.calificacion)

    def verificar_aprobacion(self):
        if self.calificacion >= 7:
            print("Estado: APROBADO")
        else:
            print("Estado: REPROBADO")


# Crear objetos
estudiante1 = Estudiante("Ricardo Cando", "Ingenieria en Software", 9.2)
estudiante2 = Estudiante("Maria Lopez", "Administracion", 6.5)

# Mostrar información
print("===== ESTUDIANTE 1 =====")
estudiante1.mostrar_datos()
estudiante1.verificar_aprobacion()

print()

print("===== ESTUDIANTE 2 =====")
estudiante2.mostrar_datos()
estudiante2.verificar_aprobacion()