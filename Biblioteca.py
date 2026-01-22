class Libro:
    def __init__(self, numero, titulo, genero, año, autor):
        self.numero = numero
        self.titulo = titulo
        self.genero = genero
        self.año = año
        self.autor = autor
        self.prestado = False
    
    def mostrar_info(self):
        estado = "Prestado" if self.prestado else "Disponible"
        print(f"\n{'='*50}")
        print(f"Libro #{self.numero}")
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Género: {self.genero}")
        print(f"Año de publicación: {self.año}")
        print(f"Estado: {estado}")
        print(f"{'='*50}")
    
    def prestar(self):
        if not self.prestado:
            self.prestado = True
            print(f"\n¡Libro '{self.titulo}' prestado exitosamente!")
        else:
            print(f"\nLo siento, el libro '{self.titulo}' ya está prestado.")
    
    def devolver(self):
        if self.prestado:
            self.prestado = False
            print(f"\n¡Libro '{self.titulo}' devuelto exitosamente!")
        else:
            print(f"\nEste libro no estaba prestado.")


class Biblioteca:
    def __init__(self):
        self.libros = []
        self.inicializar_libros()
        self.usuario_correcto = "Pablito123"
        self.contraseña_correcta = "123456"
        self.sesion_activa = False
    
    def inicializar_libros(self):
        datos_libros = [
            (1, "Don Quijote de la Mancha", "Novela", "1605 / 1615", "Miguel de Cervantes"),
            (2, "La Biblia", "Religioso", "Siglo XIII a. C. – I d. C.", "Varios autores"),
            (3, "El Principito", "Novela / Fábula", "1943", "Antoine de Saint-Exupéry"),
            (4, "Cien años de soledad", "Realismo mágico", "1967", "Gabriel García Márquez"),
            (5, "Harry Potter y la piedra filosofal", "Fantasía", "1997", "J. K. Rowling"),
            (6, "El señor de los anillos", "Fantasía épica", "1954", "J. R. R. Tolkien"),
            (7, "Orgullo y prejuicio", "Novela romántica", "1813", "Jane Austen"),
            (8, "1984", "Ciencia ficción / Distopía", "1949", "George Orwell"),
            (9, "Crimen y castigo", "Novela psicológica", "1866", "Fiódor Dostoievski"),
            (10, "Los miserables", "Novela histórica", "1862", "Victor Hugo"),
            (11, "La Odisea", "Epopeya", "Siglo VIII a. C.", "Homero"),
            (12, "La Ilíada", "Epopeya", "Siglo VIII a. C.", "Homero"),
            (13, "El código Da Vinci", "Thriller", "2003", "Dan Brown"),
            (14, "Alicia en el país de las maravillas", "Fantasía", "1865", "Lewis Carroll"),
            (15, "El diario de Ana Frank", "Autobiografía", "1947", "Ana Frank"),
            (16, "Matar a un ruiseñor", "Novela social", "1960", "Harper Lee"),
            (17, "Frankenstein", "Terror / Ciencia ficción", "1818", "Mary Shelley"),
            (18, "Drácula", "Terror gótico", "1897", "Bram Stoker"),
            (19, "El alquimista", "Novela filosófica", "1988", "Paulo Coelho"),
            (20, "Rayuela", "Novela", "1963", "Julio Cortázar")
        ]
        
        for datos in datos_libros:
            libro = Libro(*datos)
            self.libros.append(libro)
    
    def verificar_socio(self):
        print("\n" + "="*50)
        print("SISTEMA DE VERIFICACIÓN DE SOCIOS")
        print("="*50)
        
        intentos = 3
        while intentos > 0:
            usuario = input("\nIngrese su usuario: ")
            contraseña = input("Ingrese su contraseña: ")
            
            if usuario == self.usuario_correcto and contraseña == self.contraseña_correcta:
                print("\n¡Acceso concedido! Bienvenido a la biblioteca.")
                self.sesion_activa = True
                return True
            else:
                intentos -= 1
                if intentos > 0:
                    print(f"\nUsuario o contraseña incorrectos. Te quedan {intentos} intentos.")
                else:
                    print("\n¡Acceso denegado! Has agotado tus intentos.")
                    return False
        return False
    
    def mostrar_catalogo(self):
        print("\n" + "="*50)
        print("CATÁLOGO DE LIBROS")
        print("="*50)
        for libro in self.libros:
            estado = "📕 Prestado" if libro.prestado else "📗 Disponible"
            print(f"{libro.numero}. {libro.titulo} - {estado}")
    
    def menu_principal(self):
        while True:
            print("\n" + "="*50)
            print("MENÚ PRINCIPAL")
            print("="*50)
            print("1. Ver catálogo de libros")
            print("2. Ver información de un libro")
            print("3. Prestar un libro")
            print("4. Devolver un libro")
            print("5. Salir")
            
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                self.mostrar_catalogo()
            elif opcion == "2":
                self.ver_informacion_libro()
            elif opcion == "3":
                self.prestar_libro()
            elif opcion == "4":
                self.devolver_libro()
            elif opcion == "5":
                print("\n¡Hasta luego! Gracias por usar la biblioteca.")
                break
            else:
                print("\nOpción no válida. Por favor, intente de nuevo.")
    
    def ver_informacion_libro(self):
        try:
            numero = int(input("\nIngrese el número del libro (1-20): "))
            if 1 <= numero <= 20:
                self.libros[numero - 1].mostrar_info()
            else:
                print("\nNúmero de libro no válido. Debe ser entre 1 y 20.")
        except ValueError:
            print("\nPor favor, ingrese un número válido.")
    
    def prestar_libro(self):
        try:
            numero = int(input("\nIngrese el número del libro que desea prestar (1-20): "))
            if 1 <= numero <= 20:
                self.libros[numero - 1].prestar()
            else:
                print("\nNúmero de libro no válido. Debe ser entre 1 y 20.")
        except ValueError:
            print("\nPor favor, ingrese un número válido.")
    
    def devolver_libro(self):
        try:
            numero = int(input("\nIngrese el número del libro que desea devolver (1-20): "))
            if 1 <= numero <= 20:
                self.libros[numero - 1].devolver()
            else:
                print("\nNúmero de libro no válido. Debe ser entre 1 y 20.")
        except ValueError:
            print("\nPor favor, ingrese un número válido.")
    
    def iniciar(self):
        print("\n" + "="*50)
        print("BIENVENIDO A LA BIBLIOTECA")
        print("="*50)
        
        if self.verificar_socio():
            self.menu_principal()
        else:
            print("\nNo tiene acceso a la biblioteca.")


# Iniciar el sistema
if __name__ == "__main__":
    biblioteca = Biblioteca()
    biblioteca.iniciar()