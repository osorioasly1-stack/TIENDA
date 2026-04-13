productos = [
    {"nombre": "Camisa", "precio": 50000},
    {"nombre": "Pantalon", "precio": 80000},
    {"nombre": "Zapatos", "precio": 120000}
]

def ver_productos():
    for i, p in enumerate(productos):
        print(i + 1, p["nombre"], "-", p["precio"])