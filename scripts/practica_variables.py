ip = "10.0.2.4"          # str: texto
puerto = 22              # int: número entero
abierto = True           # bool: verdadero o falso
latencia = 0.0024        # float: número decimal

print("IP:", ip)
print("Puerto:", puerto, "| tipo:", type(puerto))
print(f"El puerto {puerto} de {ip} está abierto: {abierto}")
