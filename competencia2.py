class Alumno:
    def __init__(self, nombre, edad): self.nombre, self.edad = nombre, edad

class Colegio:
    def __init__(self, nombre, ciudad): self.nombre, self.ciudad = nombre, ciudad
    def __str__(self): return f"{self.nombre} - ({self.ciudad})"

class Equipo:
    def __init__(self, nombre, colegio):
        self.nombre, self.colegio, self.alumnos = nombre, colegio, []

    def agregar_alumno(self, alumno): self.alumnos.append(alumno)

    def resumen(self):
        print(f"Equipo: {self.nombre}\nColegio: {self.colegio}\nAlumnos:")
        print("\n".join(f" - {a.nombre}" for a in self.alumnos))


if __name__ == "__main__":
    equipos = [
        ("Equipo de Matemática", "San José", "Ana", 14),
        ("Equipo de Física", "Prescott", "Bruno", 15),
        ("Equipo de Química", "Max Hule", "Carla", 16),
    ]

    for nombre_eq, col, alum, edad in equipos:
        e = Equipo(nombre_eq, Colegio(col, "Arequipa"))
        e.agregar_alumno(Alumno(alum, edad))
        e.resumen()
