"""
Fase 5 - Evaluación Final POA
Fundamentos de Programación - 213022 - UNAD
Problema 4: Videoteca digital
Autor: Edwin Orlando Alpala Tapia
"""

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
    contador = 0
    cumplen = []
    for fila in matriz:
        if fila[2] >= umbral_calificacion and fila[1] >= anio_limite:
            contador += 1
            cumplen.append(fila)
    return contador, cumplen

def main():
    total, cumplen = contar_titulos_populares_actuales(videoteca, 8.0, 2020)
    print("Títulos que cumplen:")
    for fila in cumplen:
        print(f" - {fila[0]} ({fila[1]}) - {fila[2]}")
    print(f"Número total: {total}")

if __name__ == "__main__":
    main()
