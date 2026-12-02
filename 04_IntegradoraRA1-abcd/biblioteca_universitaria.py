from typing import Optional


class Material:
    """Clase base que representa un material de la biblioteca."""

    def __init__(self, codigo: str, titulo: str, anio: int) -> None:
        self.codigo = codigo
        self.titulo = titulo
        self.anio = anio
        self.disponible = True

    def descripcion(self) -> str:
        """Devuelve una descripción básica del material y su disponibilidad."""
        estado = "Disponible" if self.disponible else "Prestado"
        return (
            f"[{self.codigo}] {self.titulo} ({self.anio}) - Estado: {estado}"
        )

    def __str__(self) -> str:
        return self.descripcion()


class Libro(Material):
    """Subclase de Material que representa un libro impreso."""

    def __init__(
        self, codigo: str, titulo: str, anio: int, autor: str, isbn: str
    ) -> None:
        super().__init__(codigo, titulo, anio)
        self.autor = autor
        self.isbn = isbn

    def descripcion(self) -> str:
        """Extiende la descripción base añadiendo autor e ISBN."""
        base = super().descripcion()
        return f"{base} | Autor: {self.autor}, ISBN: {self.isbn}"


class Revista(Material):
    """Subclase de Material que representa una revista periódica."""

    def __init__(
        self,
        codigo: str,
        titulo: str,
        anio: int,
        numero: int,
        periodicidad: str,
    ) -> None:
        super().__init__(codigo, titulo, anio)
        self.numero = numero
        self.periodicidad = periodicidad

    def descripcion(self) -> str:
        """Extiende la descripción base añadiendo número y periodicidad."""
        base = super().descripcion()
        return (
            f"{base} | Nº {self.numero}, Periodicidad: {self.periodicidad}"
        )


class LibroDigital(Libro):
    """Subclase de Libro que representa un libro en formato digital."""

    def __init__(
        self,
        codigo: str,
        titulo: str,
        anio: int,
        autor: str,
        isbn: str,
        formato: str,
        tamano_mb: float,
    ) -> None:
        super().__init__(codigo, titulo, anio, autor, isbn)
        self.formato = formato
        self.tamano_mb = tamano_mb

    def descripcion(self) -> str:
        """Extiende la descripción de Libro incluyendo formato y tamaño."""
        base = super().descripcion()
        return (
            f"{base} | Formato: {self.formato}, Tamaño: {self.tamano_mb} MB"
        )


class Usuario:
    """Representa a un usuario de la biblioteca y sus préstamos activos."""

    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.materiales_prestados: list[Material] = []

    def tomar_prestado(self, material: Material) -> bool:
        """Registra un material como prestado si está disponible."""
        if not material.disponible:
            return False
        material.disponible = False
        self.materiales_prestados.append(material)
        return True

    def devolver_material(self, material: Material) -> bool:
        """Devuelve un material prestado si pertenece a este usuario."""
        if material not in self.materiales_prestados:
            return False
        material.disponible = True
        self.materiales_prestados.remove(material)
        return True

    def mostrar_prestamos(self) -> None:
        """Muestra por pantalla los materiales actualmente prestados."""
        print(f"--- Préstamos de {self.nombre} ---")
        if not self.materiales_prestados:
            print("No tiene materiales prestados.")
            return
        for material in self.materiales_prestados:
            print(f"  * {material.descripcion()}")


class Biblioteca:
    """Gestiona el catálogo de materiales y las operaciones de préstamo."""

    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.materiales: list[Material] = []

    def agregar_material(self, material: Material) -> None:
        """Añade un material existente al catálogo (agregación)."""
        self.materiales.append(material)

    def buscar_material(self, codigo: str) -> Optional[Material]:
        """Busca un material por su código exacto (insensible a mayúsculas)."""
        codigo_limpio = codigo.strip().lower()
        for material in self.materiales:
            if material.codigo.lower() == codigo_limpio:
                return material
        return None

    def buscar_por_titulo(self, texto: str) -> list[Material]:
        """Devuelve los materiales cuyo título contenga el texto indicado."""
        filtro = texto.lower()
        return [
            material
            for material in self.materiales
            if filtro in material.titulo.lower()
        ]

    def listar_materiales(self) -> None:
        """Muestra la descripción de todos los materiales de la biblioteca."""
        print(f"=== Catálogo de la biblioteca '{self.nombre}' ===")
        if not self.materiales:
            print("No hay materiales registrados.")
            return
        for material in self.materiales:
            print(f"  - {material.descripcion()}")

    def prestar(self, usuario: Usuario, codigo: str) -> bool:
        """Presta un material a un usuario localizándolo por su código."""
        material = self.buscar_material(codigo)
        if material is None:
            print(f"No se encontró ningún material con código '{codigo}'.")
            return False
        if not usuario.tomar_prestado(material):
            print(
                f"El material '{material.titulo}' ya está prestado "
                f"y no está disponible."
            )
            return False
        print(
            f"Préstamo realizado: '{material.titulo}' -> {usuario.nombre}."
        )
        return True

    def devolver(self, usuario: Usuario, codigo: str) -> bool:
        """Procesa la devolución de un material prestado a un usuario."""
        material = self.buscar_material(codigo)
        if material is None:
            print(f"No se encontró ningún material con código '{codigo}'.")
            return False
        if not usuario.devolver_material(material):
            print(
                f"{usuario.nombre} no tiene prestado el material "
                f"'{material.titulo}'."
            )
            return False
        print(
            f"Devolución registrada: '{material.titulo}' por "
            f"{usuario.nombre}."
        )
        return True


def main() -> None:
    """Programa principal de prueba del sistema."""
    biblioteca = Biblioteca("Biblioteca Central FP")

    # 1. Crear al menos 3 materiales (libro, revista y libro digital)
    libro = Libro(
        codigo="LIB-01",
        titulo="Clean Code",
        anio=2008,
        autor="Robert C. Martin",
        isbn="978-0132350884",
    )
    revista = Revista(
        codigo="REV-02",
        titulo="Investigación y Ciencia",
        anio=2025,
        numero=580,
        periodicidad="Mensual",
    )
    libro_digital = LibroDigital(
        codigo="DIG-03",
        titulo="Automate the Boring Stuff with Python",
        anio=2020,
        autor="Al Sweigart",
        isbn="978-1593279929",
        formato="EPUB",
        tamano_mb=14.5,
    )

    biblioteca.agregar_material(libro)
    biblioteca.agregar_material(revista)
    biblioteca.agregar_material(libro_digital)

    # 2. Crear 2 usuarios
    usuario1 = Usuario("Lucía")
    usuario2 = Usuario("Carlos")

    # 3. Realizar préstamos y devoluciones
    print("\n--- Préstamos iniciales ---")
    biblioteca.prestar(usuario1, "LIB-01")
    biblioteca.prestar(usuario2, "DIG-03")
    biblioteca.prestar(usuario1, "REV-02")

    print("\n--- Devoluciones ---")
    biblioteca.devolver(usuario1, "LIB-01")
    biblioteca.devolver(usuario2, "DIG-03")

    # 4. Búsqueda por título y estado final
    print("\n--- Búsqueda por título ('python') ---")
    resultados = biblioteca.buscar_por_titulo("python")
    for item in resultados:
        print(f"  Encontrada: {item.descripcion()}")

    print("\n--- Estado final ---")
    biblioteca.listar_materiales()
    usuario1.mostrar_prestamos()
    usuario2.mostrar_prestamos()


if __name__ == "__main__":
    main()