"""Escáner de puertos TCP para las VMs del laboratorio.

Uso exclusivo contra máquinas virtuales propias.

TODO: v1 con el módulo socket (28 dic).
TODO: v2 con argparse y timeout (29 dic).
"""
import socket
import time

SERVICIOS = {21: "FTP", 22: "SSH", 80: "HTTP", 443: "HTTPS", 8000: "HTTP-alt", 8080: "HTTP-proxy"}


def puerto_abierto(ip, puerto):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        resultado = s.connect_ex((ip, puerto))
    except OSError:
        return(False)
    finally:    
        s.close()
    return resultado == 0

puertos=list(range(1,1025)) + [8000, 8080]
abiertos=0
inicio = time.time()

for p in puertos:
    if puerto_abierto("127.0.0.1", p):
        abiertos += 1
        servicio = SERVICIOS.get(p, "desconocido")
        print(f"{p}/tcp abierto ({servicio})")

print(f"Escaneo terminado: {abiertos} abiertos de {len(puertos)} en {time.time() - inicio:.2f} s")

