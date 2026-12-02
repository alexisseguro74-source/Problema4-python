# Fase 5 - Evaluación Final POA
# Fundamentos de Programación (213022) - UNAD
# Problema 4: Videoteca digital
# Autor: Fran Alexis Gonzalez Seguro

# Posición de cada dato dentro de una fila de la matriz
TITULO = 0
ANIO = 1
CALIFICACION = 2
GENERO = 3


# Función: cuenta los títulos que cumplen AMBOS criterios
def contar_titulos(catalogo, calificacion_minima, anio_minimo):
    contador = 0
    for fila in catalogo:
        calificacion_ok = fila[CALIFICACION] >= calificacion_minima
        anio_ok = fila[ANIO] >= anio_minimo
        if calificacion_ok and anio_ok:
            contador = contador + 1
    return contador


# Matriz del catálogo: [Título, Año, Calificación (1 a 10), Género]
catalogo = [
    ["Dune: Parte Dos", 2024, 9.0, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama histórico"],
    ["Parasite", 2019, 9.0, "Suspenso"],
    ["Top Gun: Maverick", 2022, 8.0, "Acción"],
    ["Interstellar", 2014, 9.0, "Ciencia ficción"],
    ["Spider-Man: A través del Spider-Verso", 2023, 9.0, "Animación"],
    ["Morbius", 2022, 5.0, "Acción"],
    ["Avatar: El camino del agua", 2022, 7.5, "Aventura"],
]

# Criterios definidos
CALIFICACION_MINIMA = 8.0
ANIO_MINIMO = 2020

# Mostrar el catálogo
print("=== CATÁLOGO DE LA VIDEOTECA DIGITAL ===")
for fila in catalogo:
    print(fila[TITULO], "|", fila[ANIO], "| Calificación:", fila[CALIFICACION])

# Llamar a la función y mostrar el resultado
total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_MINIMO)

print()
print("Criterios: calificación >=", CALIFICACION_MINIMA, "y año >=", ANIO_MINIMO)
print("Total de títulos que cumplen ambos criterios:", total)
