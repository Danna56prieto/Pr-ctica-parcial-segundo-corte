
peliculas = [
    ("Anabelle", 12000),
    ("Cars", 10000),
    ("Diario de una pasion", 11000)
]

def mostrar_peliculas():
    for i, peli in enumerate(peliculas, 1):
        print(f"{i}. {peli[0]} - ${peli[1]}")

def comprar():
    try:
        mostrar_peliculas()
        opcion = int(input("Seleccione película: ")) - 1
        cantidad = int(input("Cantidad de boletas: "))

        nombre, precio = peliculas[opcion]
        total = precio * cantidad

        print(f"\nPelícula: {nombre}")
        print(f"Total a pagar: ${total}")

    except (ValueError, IndexError):
        print("Error: entrada inválida")


comprar()

  