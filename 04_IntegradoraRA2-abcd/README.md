# Práctica integradora RA2 Programación orientada a objetos. Óscar García Muñoz.

## 1. Explicación del modelo
El proyecto modela un sistema de gestión de una biblioteca universitaria aplicando los principios de reutilización, jerarquía y colaboración entre objetos en Python:
* **Jerarquía de materiales:** representada por la clase base `Material` y las clases derivadas `Libro`, `Revista` y `LibroDigital`, cada una con sus propios atributos de instancia y su método `descripcion()` adaptado.
* **Gestión y préstamos:** encapsulados en las clases `Biblioteca` y `Usuario`, que coordinan la búsqueda, disponibilidad, préstamo y devolución de materiales mediante métodos que colaboran entre sí.
* **Estado e identidad:** cada instancia de material o usuario mantiene su propio estado (`disponible`, `materiales_prestados`) independiente del resto de objetos en memoria.

## 2. Reutilización mediante herencia y uso de `super()` (Criterios a y b)
* **Especialización ("es-un"):** `Libro` y `Revista` son tipos concretos de `Material`, y `LibroDigital` es una especialización de `Libro`. Esto permite reutilizar los atributos comunes (`codigo`, `titulo`, `anio`, `disponible`) sin duplicar código en cada clase.
* **Sobrescritura parcial con `super()`:** En lugar de reemplazar por completo los constructores (`__init__`) o el método `descripcion()`, cada subclase invoca a `super()` para delegar la lógica de la clase padre y añadir únicamente sus datos específicos (`autor`, `isbn`, `numero`, `periodicidad`, `formato`, `tamano_mb`).
* **Orden de resolución de métodos (MRO):** En una jerarquía multinivel como `LibroDigital`, Python resuelve las llamadas siguiendo el MRO (`LibroDigital -> Libro -> Material -> object`), garantizando que cada nivel de la cadena se inicialice y se describa en orden.

## 3. Diferencia entre herencia y agregación (Criterios b y c)
* **Herencia (relación "es-un"):** Se aplica entre `Material`, `Libro`, `Revista` y `LibroDigital` porque existe una jerarquía natural de especialización y polimorfismo al llamar a `descripcion()`.
* **Agregación (relación "tiene-un"):** Se aplica en `Biblioteca` (colección `self.materiales`) y `Usuario` (colección `self.materiales_prestados`). Una biblioteca no *es* un libro, sino que *contiene* materiales creados externamente; del mismo modo, los materiales siguen existiendo aunque se eliminen o devuelvan de la lista de un usuario.

## 4. Importancia de `self` en métodos que colaboran (Criterio d)
* **Aislamiento de instancias:** Todo atributo definido con `self.` dentro de `__init__` pertenece exclusivamente a esa instancia concreta, evitando que distintos materiales o usuarios compartan el mismo estado por error (como ocurriría con atributos de clase).
* **Llamadas internas entre métodos:** Dentro de la clase `Biblioteca`, métodos como `prestar()` y `devolver()` utilizan `self.buscar_material(codigo)` para localizar el objeto sobre su propia colección antes de delegar el cambio de estado en el objeto `Usuario`.

## 5. Ejemplo de ejecución
Al ejecutar `biblioteca_universitaria.py`, se obtiene una salida equivalente a:

```text
--- Préstamos iniciales ---
Préstamo realizado: 'Clean Code' -> Lucía.
Préstamo realizado: 'Automate the Boring Stuff with Python' -> Carlos.
Préstamo realizado: 'Investigación y Ciencia' -> Lucía.

--- Devoluciones ---
Devolución registrada: 'Clean Code' por Lucía.
Devolución registrada: 'Automate the Boring Stuff with Python' por Carlos.

--- Búsqueda por título ('python') ---
  Encontrada: [DIG-03] Automate the Boring Stuff with Python (2020) - Estado: Disponible | Autor: Al Sweigart, ISBN: 978-1593279929 | Formato: EPUB, Tamaño: 14.5 MB

--- Estado final ---
=== Catálogo de la biblioteca 'Biblioteca Central FP' ===
  - [LIB-01] Clean Code (2008) - Estado: Disponible | Autor: Robert C. Martin, ISBN: 978-0132350884
  - [REV-02] Investigación y Ciencia (2025) - Estado: Prestado | Nº 580, Periodicidad: Mensual
  - [DIG-03] Automate the Boring Stuff with Python (2020) - Estado: Disponible | Autor: Al Sweigart, ISBN: 978-1593279929 | Formato: EPUB, Tamaño: 14.5 MB
--- Préstamos de Lucía ---
  * [REV-02] Investigación y Ciencia (2025) - Estado: Prestado | Nº 580, Periodicidad: Mensual
--- Préstamos de Carlos ---
No tiene materiales prestados.