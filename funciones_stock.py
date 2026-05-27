def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """
    Calcula cuántas unidades pedir según el stock actual y el mínimo requerido.
    Si el stock actual es menor al mínimo, devuelve la diferencia; si no, cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def auditar_inventario(inventario):
    """
    Recorre la matriz de inventario y arma la lista de pedidos
    con el nombre del artículo y la cantidad a solicitar.
    """
    pedidos = []

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedido(stock_actual, stock_minimo)

        if cantidad > 0:
            pedidos.append((nombre, cantidad))

    return pedidos
