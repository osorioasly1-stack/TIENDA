import productos
import pedidos

while True:
    print("\n--- TIENDA ---")
    print("1. Ver productos")
    print("2. Agregar al pedido")
    print("3. Ver mi pedido")
    print("4. Ver historial")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        productos.ver_productos()

    elif opcion == "2":
        productos.ver_productos()
        i = int(input("Seleccione producto: ")) - 1
        cantidad = int(input("Cantidad: "))
        pedidos.agregar_pedido(productos.productos[i], cantidad)

    elif opcion == "3":
        pedidos.ver_pedido()

    elif opcion == "4":
        try:
            with open("historial.txt", "r") as f:
                print(f.read())
        except:
            print("No hay historial")

    elif opcion == "5":
        break