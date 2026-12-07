
# PROGRAMA: PROMOCIONES DE UN RESTAURANTE
# Problema 2 - Fase 5

# Matriz de productos:
# [Nombre, Categoria, Precio base]

menu = [
    ["Hamburguesa", "Comidas rápidas", 20000],
    ["Perro caliente", "Comidas rápidas", 12000],
    ["Pizza personal", "Comidas rápidas", 18000],
    ["Ensalada César", "Ensaladas", 16000],
    ["Limonada", "Bebidas", 8000],
    ["Malteada", "Bebidas", 17000]
]

# Parametros de la promocion
CATEGORIA_OBJETIVO = "Comidas rápidas"
UMBRAL = 15000
DESCUENTO = 0.15


# Funcion para calcular el precio final
def calcular_precio_final(producto):

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Funcion principal para mostrar el menu
def mostrar_promociones():

    print("==========================================")
    print("       PROMOCIONES DEL RESTAURANTE")
    print("==========================================")
    print("Descuento: 15%")
    print("Categoria: Comidas rapidas")
    print("Precio minimo requerido: $15.000")
    print("------------------------------------------")

    for producto in menu:

        nombre = producto[0]
        precio_base = producto[2]

        precio_final = calcular_precio_final(producto)

        print("Producto:", nombre)
        print("Precio base: $", format(precio_base, ","))
        print("Precio final: $", format(precio_final, ","))
        
        if precio_final < precio_base:
            print("Promocion aplicada: SI")
        else:
            print("Promocion aplicada: NO")

        print("------------------------------------------")


# Ejecucion del programa
mostrar_promociones()
