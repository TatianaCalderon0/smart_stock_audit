from datos_inventario import INVENTARIO
from funciones_stock import auditar_inventario


def mostrar_pedidos(pedidos):
    """Imprime en pantalla la lista de artículos que requieren reposición."""
    print("=" * 50)
    print("   AUDITORÍA DE INVENTARIO - PEDIDOS A REALIZAR")
    print("=" * 50)

    if not pedidos:
        print("\nNo hay artículos que requieran reposición.")
        return

    print(f"\n{'Artículo':<30} {'Cantidad a pedir':>18}")
    print("-" * 50)

    for nombre, cantidad in pedidos:
        print(f"{nombre:<30} {cantidad:>18}")

    print("-" * 50)
    print(f"Total de artículos a reponer: {len(pedidos)}")


def main():
    """Ejecuta la auditoría sobre el inventario y muestra los resultados."""
    pedidos = auditar_inventario(INVENTARIO)
    mostrar_pedidos(pedidos)


if __name__ == "__main__":
    main()
