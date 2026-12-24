servicios = {22: "SSH", 80: "HTTP", 443: "HTTPS"}

for puerto in [21, 22, 80, 443, 8080]:
    nombre = servicios.get(puerto, "desconocido")
    print(f"{puerto}: {nombre}")
