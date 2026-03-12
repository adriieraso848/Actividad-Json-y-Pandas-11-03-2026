import pandas as pd

df = pd.read_json("ventas.json")

# Total por vendedor
totalVendedor = df.groupby("vendedor")["ventas"].sum()
print(totalVendedor)

# Promedio mensual
promedio = df["ventas"].mean()
print("Promedio mensual:", promedio)

# Vendedor con mayores ventas
mayor = totalVendedor.idxmax()
print("Vendedor con mayores ventas:", mayor)

# Ranking
ranking = totalVendedor.sort_values(ascending=False)

ranking.to_json("ranking_ventas.json")