peliculas = {
    1: ("HTTYD", 14000),
    2: ("Oppenheimer", 17000),
    3: ("Rapido y Furioso XI", 15000),
    4: ("El Conjuro 4", 13000)
}

compras = []

def mostrar_peliculas():
    for codigo, datos in peliculas.items():
        print(codigo, "-", datos[0], "- $", datos[1])

def comprar():
    try:
        mostrar_peliculas()
        opcion = int(input("Seleccione película: "))
        cantidad = int(input("Cantidad de boletas: "))

        if opcion not in peliculas or cantidad <= 0:
            raise ValueError("Datos inválidos")

        nombre, precio = peliculas[opcion]
        total = precio * cantidad

        compras.append({
            "pelicula": nombre,
            "cantidad": cantidad,
            "total": total
        })

        print("Compra realizada")
        print("Película:", nombre)
        print("Total:", total)

    except ValueError as e:
        print("Error:", e)

def historial():
    for compra in compras:
        print(compra)

while True:
    print("\n1. Comprar")
    print("2. Historial")
    print("3. Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        comprar()
    elif opcion == "2":
        historial()
    elif opcion == "3":
        break
    else:
        print("Opción inválida")