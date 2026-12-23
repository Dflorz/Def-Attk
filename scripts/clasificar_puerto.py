puerto = int(input("Número de puerto: "))
estado = str(input("Estado de puerto: ")).lower()

if puerto < 0 or puerto > 65535:
    print("Puerto inválido: debe estar entre 0 y 65535")
elif puerto == 22:
    print("22: SSH")
elif puerto == 80:
    print("80: HTTP")
elif puerto == 443:
    print("443: HTTPS")
elif puerto < 1024:
    print(f"{puerto}: puerto bien conocido (0-1023), suele requerir privilegios")
else:
    print(f"{puerto}: puerto registrado o dinámico")
if estado=="open":
    print("Hay un servicio escuchando")
elif estado=="closed":
    print("El equipo responde,pero no hay servicio")
elif estado=="filtered":
    print("Un firewall descarta los paquetes")
else: 
    print("Estado no reconocido")
