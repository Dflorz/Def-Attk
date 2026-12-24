resultados = {22: "open", 80: "open", 8080: "filtered", 21: "closed"}

print("Puertos abiertos:")
for puerto, estado in resultado.items():
     if estado == "open":
         print(puerto)
conteo={}
for puerto, estado in resultados resultados.items():
    conteo[estado]=conteo.get(estado,0)+1

print()
print("Resumen:")
for estado, cantidad in conteo.items():
     print(f"{estado}: {cantidad}")

