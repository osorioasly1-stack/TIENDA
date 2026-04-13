pedido = []

def agregar_pedido(producto, cantidad):
    pedido.append({
        "producto": producto["nombre"],
        "precio": producto["precio"],
        "cantidad": cantidad
    })

def ver_pedido():
    total = 0
    for p in pedido:
        subtotal = p["precio"] * p["cantidad"]
        total += subtotal
        print(p["producto"], p["cantidad"], subtotal)
    print("Total:", total)