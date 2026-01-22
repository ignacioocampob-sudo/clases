class Equipo:
    def __init__(self, nombre, colegio):
        self.nombre = nombre
        self.colegio = colegio   # instancia de Colegio
        self.alumnos = []        # lista de Alumno

    def agregar_alumno(self, alumno):
        self.alumnos.append(alumno)

    def resumen(self):
        print(f"Equipo: {self.nombre}")
        print(f"Colegio: {self.colegio}")
        print("Alumnos:")
        for a in self.alumnos:
            print(f" - {a.nombre}")

class Alumno:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad  = edad 


class Colegio:
    def __init__(self, nombre, ciudad):
        self.nombre = nombre
        self.ciudad =  ciudad
        
    def __str__(self):
        return f"{self.nombre} - ({self.ciudad})"


if __name__ == "__main__":
    colegio1 = Colegio("San José", "Arequipa")
    colegio2 = Colegio("Prescott", "Arequipa")
    colegio3 = Colegio("Max Hule", "Arequipa")
    
    equipo1 = Equipo("Equipo de Matemática", colegio1)
    equipo2 = Equipo("Equipo de Física", colegio2)
    equipo3 = Equipo("Equipo de Química", colegio3)

    equipo1.agregar_alumno(Alumno("Ana", 14))
    equipo2.agregar_alumno(Alumno("Bruno", 15))
    equipo3.agregar_alumno(Alumno("Carla", 16))

    equipo1.resumen()
    equipo2.resumen()
    equipo3.resumen()

    