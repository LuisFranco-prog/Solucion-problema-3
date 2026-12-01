#Nombre del estudiante: Luis José Franco Colón 
#Grupo: 213022_96
#Programa: Ingeniería de sistemas 
#Código fuente: autoría propia

inventario = [
    [101, "Teclado", 4, 10],
    [102, "Mouse", 15, 8],
    [103, "Monitor", 2, 5],
    [104, "Audifonos", 7, 12],
    [105, "Cable USB", 20, 10]
]

def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


print("==============================================")
print("       INFORME DE REABASTECIMIENTO")
print("==============================================")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print(f"\nCodigo: {codigo}")
    print(f"Articulo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock minimo requerido: {stock_minimo}")

    if cantidad_pedir > 0:
        print(f"Cantidad a solicitar: {cantidad_pedir}")
    else:
        print("Cantidad a solicitar: 0 (Stock suficiente)")

print("\n==============================================")
print("       FIN DEL INFORME")
print("==============================================")