# Problema 3 - Inventario
# Vincent Garzon - Unad

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Matriz: [Codigo, Nombre, Stock actual, Stock minimo]
inventario = [
    ["001", "Arroz Diana", 5, 12],
    ["002", "Chocoramo", 15, 10],
    ["003", "Pony Malta", 8, 8],
    ["004", "Cafe Sello Rojo", 3, 10],
    ["005", "Leche Alqueria", 4, 15]
]

print("Lista de reabastecimiento:")
print("--------------------------")

for producto in inventario:
    nombre = producto[1]
    actual = producto[2]
    minimo = producto[3]

    cantidad = calcular_pedido(actual, minimo)

    print(nombre, "- Pedir:", cantidad)