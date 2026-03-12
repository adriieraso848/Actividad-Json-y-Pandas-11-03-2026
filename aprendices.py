import pandas as pd

# URL del JSON
url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/SENA.matriculados.json"

# Leer datos
df = pd.read_json(url)

#Filtro aprendices de ANALISIS Y DESARROLLO DE SOFTWARE
adso = df[df["PROGRAMA"].str.contains("ANALISIS Y DESARROLLO DE SOFTWARE", case=False)]

# Exportar JSON de ADSO
adso.to_json("ADSO.json", orient="records", indent=4)

print("Archivo ADSO.json creado")

#Filtro ficha 3312932
ficha = adso[adso["FICHA"] == 3312932]

# Exportar JSON de la ficha
ficha.to_json("Ficha3312932.json", orient="records", indent=4)

print("Archivo Ficha3312932.json creado")

#Filtro código programa 228118 y estado En tránsito
filtro = df[
    (df["CODIGO_PROGRAMA"] == 228118) &
    (df["ESTADO_APRENDIZ"].str.contains("TRANSITO", case=False))
]

print("\nAprendices con código 228118 en tránsito:")
print(filtro[["NOMBRE","PRIMER_APELLIDO","FICHA","ESTADO_APRENDIZ"]])

print("\nCantidad:", len(filtro))