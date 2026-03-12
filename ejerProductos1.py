import json 

with open("productos.json", "r") as archivo:
    productos = json.load(archivo)

totalInventario = 0
bajoStock = []

for i in productos:
    valorTotal = i["precio"] * i["cantidad"]
    print(f"{i['producto']} = {valorTotal}")

    totalInventario += valorTotal

    if i["cantidad"] < 5:
        bajoStock.append(i)

print("Total inventario:", totalInventario)

# Exportar productos con bajo stock
with open("bajo_stock.json", "w") as archivo:
    json.dump(bajoStock, archivo, indent=4)