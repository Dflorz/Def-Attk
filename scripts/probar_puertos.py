import socket
def puerto_abierto(ip, puerto):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    resultado = s.connect_ex((ip, puerto))
    s.close()
    if resultado == 0:
        return(True)
    else: 
        return(False)
for p in [22, 80, 8000, 8080]:
    if puerto_abierto("127.0.0.1",p):
        print(f"{p} abierto")

