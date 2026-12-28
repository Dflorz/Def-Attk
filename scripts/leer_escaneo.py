with open("escaneo_ejemplo.txt") as archivo:
    for linea in archivo:
        ip, puerto, estado = linea.split()
        print(f"{ip} → puerto {puerto}: {estado}")
def puertos_abiertos(ruta):
    with open(ruta) as archivo:
        abiertos=[]
        for linea in archivo:
            ip, puerto, estado = linea.split() 
            if estado == "open":
                abiertos.append(linea)
    return(abiertos)
resultado=puertos_abiertos("escaneo_ejemplo.txt")
print(resultado)
with open("abiertos.txt", "w") as salida: 
    for linea in resultado: 
        salida.write(linea)









