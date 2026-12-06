# PROGRAMA: SISTEMA DE PROMOCIONES DE UN RESTAURANTE
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA

# 1. Definir los parametros de la promocion
categoria_objetivo = "Bebidas"
umbral = 10000
descuento = 0.15

# 2. Crear la matriz de productos
# Formato: [Nombre, Categoria, Precio base]

productos = [
    ["Agua mineral", "Bebidas", 5000],
    ["Jugo natural", "Bebidas", 12000],
    ["Cafe especial", "Bebidas", 9000],
    ["Hamburguesa", "Platos fuertes", 28000],
    ["Torta de chocolate", "Postres", 14000],
    ["Ensalada Cesar", "Ensaladas", 18000]
]

# 3. Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        valor_descuento = precio_base * descuento
        precio_final = precio_base - valor_descuento
    else:
        precio_final = precio_base

    return precio_final


# 4. Mostrar el encabezado del informe
print("=" * 65)
print("       SISTEMA DE PROMOCIONES DEL RESTAURANTE")
print("=" * 65)
print("Categoria con promocion:", categoria_objetivo)
print("Umbral de precio: $10.000")
print("Descuento aplicado: 15 %")
print("-" * 65)

# 5. Recorrer la matriz y calcular los precios
for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    # 6. Mostrar los resultados
    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio base: $", format(precio_base, ",.0f").replace(",", "."))
    print("Precio final: $", format(precio_final, ",.0f").replace(",", "."))

    if precio_final < precio_base:
        print("Promocion: Descuento aplicado")
    else:
        print("Promocion: Sin descuento")

    print("-" * 65)

# 7. Finalizar el programa
print("PROCESO FINALIZADO")
print("=" * 65)

