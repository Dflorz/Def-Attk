def nombre_servicio(puerto):
    servicios = {22: "SSH", 80: "HTTP", 443: "HTTPS"}
    return servicios.get(puerto, "desconocido")

def es_valido(puerto):
    return 1 <= puerto <= 65535

for p in [22, 80, 8080, 70000]:
    if es_valido(p):
        print(f"{p}: {nombre_servicio(p)}")
    else:
        print(f"{p}: puerto inválido")
