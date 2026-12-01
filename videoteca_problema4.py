"""
Fase 5 - Evaluación Final POA
Fundamentos de Programación - 213022 - UNAD
Problema 4: Videoteca digital
Autor: Edwin Orlando Alpala Tapia
Programa: Ingeniería en Telecomunicaciones
"""

# Matriz: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
videoteca = [
    ["Avengers: Endgame", 2019, 9.0, "Acción"],
    ["Spider-Man: No Way Home", 2021, 8.7, "Acción"],
    ["Encanto", 2021, 8.5, "Animación"],
    ["Coco", 2017, 9.2, "Animación"],
    ["El Paseo 6", 2021, 5.5, "Comedia"],
    ["Dune: Parte Dos", 2024, 9.1, "Ciencia Ficción"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Barbie", 2023, 8.0, "Comedia"],
]

def contar_titulos_populares_actuales(matriz, umbral_calificacion, anio_limite):
    """
    Cuenta los títulos que cumplen SIMULTÁNEAMENTE:
    - Calificación >= umbral_calificacion
    - Año >= anio_limite
    Retorna (cantidad, lista_de_titulos_que_cumplen)
    """
    contador = 0
    cumplen = []
    for fila in matriz:
        titulo = fila[0]
        anio = fila[1]
        calificacion = fila[2]
        # Género en fila[3] no se usa para el filtro, pero hace parte de la matriz
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            cumplen.append(fila)
    return contador, cumplen

def mostrar_catalogo(matriz):
    print("=" * 65)
    print("VIDEOTECA DIGITAL - CATÁLOGO")
    print("=" * 65)
    print(f"{'Título':<28} {'Año':<6} {'Calif.':<7} {'Género'}")
    print("-" * 65)
    for fila in matriz:
        print(f"{fila[0]:<28} {fila[1]:<6} {fila[2]:<7} {fila[3]}")
    print("-" * 65)

def main():
    mostrar_catalogo(videoteca)

    # Parámetros definidos según la lógica de negocio
    umbral_calificacion = 8.0
    anio_limite = 2020

    print(f"\nCriterios de búsqueda:")
    print(f" - Calificación >= {umbral_calificacion}")
    print(f" - Año de lanzamiento >= {anio_limite}")

    total, cumplen = contar_titulos_populares_actuales(
        videoteca, umbral_calificacion, anio_limite
    )

    print("\nTítulos que cumplen AMBOS criterios:")
    if cumplen:
        for fila in cumplen:
            print(f" - {fila[0]} ({fila[1]}) - Calif: {fila[2]} - {fila[3]}")
    else:
        print(" - Ningún título cumple los criterios.")

    print(f"\n>>> Número total de títulos que cumplen: {total}")

if __name__ == "__main__":
    main()
