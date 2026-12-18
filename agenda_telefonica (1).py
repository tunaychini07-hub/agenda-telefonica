# GUÍA DE PRÁCTICAS N.º 01 - ESTRUCTURA DE DATOS
# Sistema: Agenda telefónica
# Lenguaje: Python 3

class Contacto:
    """Representa los datos de una persona registrada en la agenda."""

    def __init__(self, nombre, telefono, correo, categoria, edad,
                 favorito, codigo_categoria, frecuencia_mensual):
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__categoria = categoria
        self.__edad = edad
        self.__favorito = favorito
        self.__codigo_categoria = codigo_categoria
        self.__frecuencia_mensual = frecuencia_mensual

    # Métodos para consultar los atributos encapsulados
    def obtener_nombre(self):
        return self.__nombre

    def obtener_telefono(self):
        return self.__telefono

    def obtener_correo(self):
        return self.__correo

    def obtener_categoria(self):
        return self.__categoria

    def es_favorito(self):
        return self.__favorito

    def mostrar_datos(self):
        estado = "Sí" if self.__favorito else "No"
        print("-" * 48)
        print(f"Nombre: {self.__nombre}")
        print(f"Teléfono: {self.__telefono}")
        print(f"Correo: {self.__correo}")
        print(f"Categoría: {self.__categoria} ({self.__codigo_categoria})")
        print(f"Edad: {self.__edad} años")
        print(f"Contacto favorito: {estado}")
        print(f"Frecuencia mensual: {self.__frecuencia_mensual:.1f} veces")
        print("-" * 48)


class Agenda:
    """Administra el vector de contactos y genera la matriz de resumen."""

    def __init__(self):
        self.__contactos = []  # Vector: lista de objetos Contacto
        self.__categorias = ["Familia", "Trabajo", "Otro"]

    def __leer_texto(self, mensaje):
        while True:
            valor = input(mensaje).strip()
            if valor:
                return valor
            print("Error: este campo no puede quedar vacío.")

    def __leer_edad(self):
        while True:
            entrada = input("Edad: ").strip()
            try:
                edad = int(entrada)  # Conversión de texto a entero
                if edad > 0:
                    return edad
                print("La edad debe ser mayor que cero.")
            except ValueError:
                print("Entrada no válida. Escriba la edad usando números enteros.")

    def __leer_frecuencia(self):
        while True:
            entrada = input("¿Cuántas veces al mes se comunica con esta persona? ").strip()
            try:
                frecuencia = float(entrada.replace(",", "."))
                if frecuencia >= 0:
                    return frecuencia
                print("La frecuencia no puede ser negativa.")
            except ValueError:
                print("Entrada no válida. Escriba un número, por ejemplo 2 o 2.5.")

    def __leer_categoria(self):
        opciones = {"1": ("Familia", "F"), "2": ("Trabajo", "T"), "3": ("Otro", "O")}
        while True:
            print("Categoría: 1. Familia  |  2. Trabajo  |  3. Otro")
            opcion = input("Seleccione una categoría: ").strip()
            if opcion in opciones:
                return opciones[opcion]
            print("Opción no válida. Seleccione 1, 2 o 3.")

    def __leer_favorito(self):
        while True:
            respuesta = input("¿Es un contacto favorito? (s/n): ").strip().lower()
            if respuesta in ("s", "si", "sí"):
                return True
            if respuesta == "n":
                return False
            print("Respuesta no válida. Escriba s o n.")

    def registrar_contacto(self):
        print("\n--- REGISTRO DE CONTACTO ---")
        nombre = self.__leer_texto("Nombre completo: ")
        telefono = self.__leer_texto("Número telefónico: ")

        if not telefono.replace("+", "").replace("-", "").replace(" ", "").isdigit():
            print("Número no válido. Use números y, si corresponde, + o guiones.")
            return

        if any(c.obtener_telefono() == telefono for c in self.__contactos):
            print("Ya existe un contacto con ese número telefónico.")
            return

        correo = self.__leer_texto("Correo electrónico: ")
        if "@" not in correo or "." not in correo.split("@")[-1]:
            print("Correo no válido. El contacto no fue registrado.")
            return

        categoria, codigo = self.__leer_categoria()
        edad = self.__leer_edad()
        favorito = self.__leer_favorito()
        frecuencia = self.__leer_frecuencia()

        nuevo = Contacto(nombre, telefono, correo, categoria, edad,
                         favorito, codigo, frecuencia)
        self.__contactos.append(nuevo)
        print("Contacto registrado correctamente.")

    def visualizar_contactos(self):
        print("\n--- LISTA DE CONTACTOS ---")
        if not self.__contactos:
            print("Todavía no hay contactos registrados.")
            return

        for numero, contacto in enumerate(self.__contactos, start=1):
            print(f"\nContacto {numero}")
            contacto.mostrar_datos()

    def consultar_contacto(self):
        print("\n--- CONSULTAR CONTACTO ---")
        criterio = input("Ingrese el nombre o número telefónico: ").strip().lower()

        if not criterio:
            print("Debe escribir un nombre o número para consultar.")
            return

        encontrados = [
            contacto for contacto in self.__contactos
            if criterio in contacto.obtener_nombre().lower()
            or criterio in contacto.obtener_telefono().lower()
        ]

        if encontrados:
            print(f"Se encontraron {len(encontrados)} contacto(s):")
            for contacto in encontrados:
                contacto.mostrar_datos()
        else:
            print("No se encontraron contactos con ese criterio.")

    def mostrar_reporte(self):
        print("\n--- REPORTE DE RESUMEN ---")

        # Matriz de 3 filas (categorías) x 2 columnas (favorito / no favorito)
        matriz = [[0, 0] for _ in range(3)]

        for contacto in self.__contactos:
            categoria = contacto.obtener_categoria()
            fila = self.__categorias.index(categoria)
            columna = 0 if contacto.es_favorito() else 1
            matriz[fila][columna] += 1

        print(f"{'Categoría':<12}{'Favoritos':>12}{'No favoritos':>16}")
        print("-" * 40)

        total_favoritos = 0
        total_no_favoritos = 0

        for i, categoria in enumerate(self.__categorias):
            favoritos = matriz[i][0]
            no_favoritos = matriz[i][1]
            total_favoritos += favoritos
            total_no_favoritos += no_favoritos
            print(f"{categoria:<12}{favoritos:>12}{no_favoritos:>16}")

        print("-" * 40)
        print(f"{'Total':<12}{total_favoritos:>12}{total_no_favoritos:>16}")
        print(f"Total de contactos registrados: {len(self.__contactos)}")

    def ejecutar(self):
        while True:
            print("\n========== AGENDA TELEFÓNICA ==========")
            print("1. Registrar contacto")
            print("2. Visualizar contactos")
            print("3. Consultar por nombre o teléfono")
            print("4. Mostrar reporte de resumen")
            print("5. Salir")

            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self.registrar_contacto()
            elif opcion == "2":
                self.visualizar_contactos()
            elif opcion == "3":
                self.consultar_contacto()
            elif opcion == "4":
                self.mostrar_reporte()
            elif opcion == "5":
                print("Gracias por utilizar la agenda telefónica.")
                break
            else:
                print("Opción no válida. Seleccione un número del 1 al 5.")


if __name__ == "__main__":
    agenda = Agenda()
    agenda.ejecutar()
