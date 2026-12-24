puertos = [21, 22, 80, 443, 8080]

for puerto in puertos:
    print("Revisando el puerto", puerto)

print("Total:", len(puertos))
puertos.append(3306)
print("Último:", puertos[-1])
