import json
import pandas as pd

archivo = "registros.json"

# Leer datos
with open(archivo, "r") as f:
    datos = json.load(f)

# Convertir a DataFrame
df = pd.DataFrame(datos)

# Agregar registro
nuevo = {
    "nombre": "Emma",
    "edad": 22,
    "ciudad": "Popayan"
}

datos.append(nuevo)

# Actualizar archivo
with open(archivo, "w") as f:
    json.dump(datos, f, indent=4)

# Reporte estadístico
print(df.describe())

# Exportar
df.to_csv("reporte.csv")
df.to_json("reporte.json", orient="records", indent=4)