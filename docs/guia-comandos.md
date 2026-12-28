# Guía de comandos

Comandos usados en el laboratorio, sacados de las notas de sesión (`docs/notas/`). Solo entra aquí lo que se ha usado en una nota; la columna **Nota** indica dónde aparece por primera vez.

## Contenido

1. [Git](#1-git)
2. [Navegación y archivos](#2-navegación-y-archivos)
3. [Permisos y usuarios](#3-permisos-y-usuarios)
4. [Redirecciones](#4-redirecciones)
5. [Pipes](#5-pipes)
6. [Procesos](#6-procesos)
7. [grep: buscar](#7-grep-buscar)
8. [awk: tomar columnas](#8-awk-tomar-columnas)
9. [sed: transformar texto](#9-sed-transformar-texto)
10. [Ordenar y contar](#10-ordenar-y-contar)
11. [Scripting en Bash](#11-scripting-en-bash)
12. [Combinaciones usadas](#12-combinaciones-usadas)
13. [PowerShell (anfitrión Windows)](#13-powershell-anfitrión-windows)
14. [Redes](#14-redes)
15. [Verificar descargas (GPG)](#15-verificar-descargas-gpg)
16. [Wireshark: filtros de visualización](#16-wireshark-filtros-de-visualización)
17. [Servicios y escaneo (Nmap)](#17-servicios-y-escaneo-nmap)
18. [SSH y servidor web](#18-ssh-y-servidor-web)
19. [Firewall de Ubuntu (ufw)](#19-firewall-de-ubuntu-ufw)
20. [Llaves SSH](#20-llaves-ssh)
21. [Registros (logs)](#21-registros-logs)
22. [Python](#22-python)

---

## 1. Git

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `git clone` | Descarga una copia del repositorio. | `git clone https://github.com/Dflorz/Def-Attk.git` | [3 dic](notas/2026-12-03.md) |
| `git status` | Muestra qué archivos cambiaron y cuáles están preparados para el commit. | `git status` | [18 dic](notas/2026-12-18.md#1-comandos-relevantes) |
| `git add ARCHIVO` | Prepara ese archivo para el próximo commit. | `git add docs/notas/2026-12-18.md` | [18 dic](notas/2026-12-18.md#1-comandos-relevantes) |
| `git commit -m "mensaje"` | Guarda los cambios preparados con un mensaje descriptivo. | `git commit -m "Nota 18 dic: añadir comandos"` | [18 dic](notas/2026-12-18.md#1-comandos-relevantes) |
| `git push` | Sube los commits al repositorio de GitHub. | `git push` | [18 dic](notas/2026-12-18.md#1-comandos-relevantes) |

## 2. Navegación y archivos

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `cd` | Cambia de carpeta. | `cd Def-Attk` | [3 dic](notas/2026-12-03.md) |
| `ls -la` | Lista el contenido con detalles, incluidos los ocultos. | `ls -la` | [3 dic](notas/2026-12-03.md) |
| `ls -l` | Lista con detalles (permisos, dueño, tamaño, fecha). | `ls -l notas/credenciales-prueba.txt` | [3 dic](notas/2026-12-03.md) |
| `ls -ld` / `ls -l -d` | Muestra los detalles de la carpeta en sí, no de su contenido. | `ls -ld scripts` | [3 dic](notas/2026-12-03.md) |
| `ls -R` | Lista de forma recursiva todas las subcarpetas. | `ls -R` | [3 dic](notas/2026-12-03.md) |
| `ls` | Lista el contenido de una carpeta. | `ls /etc` | [4 dic](notas/2026-12-04.md) |
| `mkdir -p` | Crea carpetas, incluidas las intermedias. | `mkdir -p docs diagramas scripts notas` | [3 dic](notas/2026-12-03.md) |
| `echo` | Escribe texto (en pantalla o, con redirección, en un archivo). | `echo "# Notas de sesión" > notas/README.md` | [3 dic](notas/2026-12-03.md) |
| `cat` | Muestra el contenido de un archivo. | `cat prueba.txt` | [4 dic](notas/2026-12-04.md) |
| `tail -n` | Muestra las últimas n líneas. | `tail -2 salida.txt` | [4 dic](notas/2026-12-04.md) |
| `rm -r` | Borra una carpeta y su contenido (no hay papelera). | `rm -r /tmp/prueba-permisos` | [3 dic](notas/2026-12-03.md) |
| `head -n` | Muestra las primeras n líneas. | `head -5` | [4 dic](notas/2026-12-04.md) |
| `wc -l` | Cuenta líneas. | `wc -l auth.log` | [4 dic](notas/2026-12-04.md) |
| `&&` | Ejecuta el segundo comando solo si el primero funcionó. | `mkdir -p ~/lab/practica && cd ~/lab/practica` | [4 dic](notas/2026-12-04.md) |
| `find CARPETA -name "PATRÓN" -not -path "RUTA"` | Busca archivos por nombre en una carpeta y sus subcarpetas, sin contar los de la ruta excluida. | `find . -name "*.pcapng" -not -path "./.git/*"` | [19 dic](notas/2026-12-19.md#21-comandos-de-búsqueda) |

## 3. Permisos y usuarios

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `chmod 600` | `rw-------`: el usuario lee y escribe; grupo y otros, nada. Para datos sensibles. | `chmod 600 notas/credenciales-prueba.txt` | [3 dic](notas/2026-12-03.md) |
| `chmod 755` | `rwxr-xr-x`: el usuario todo; grupo y otros, leer y ejecutar. | `chmod 755 scripts` | [3 dic](notas/2026-12-03.md) |
| `chmod 750` | `rwxr-x---`: el usuario todo; grupo leer y ejecutar; otros, nada. | `chmod 750 notas` | [3 dic](notas/2026-12-03.md) |
| `sudo` | Ejecuta un comando como administrador (root). | `sudo mkdir -p /tmp/prueba-permisos/notas` | [3 dic](notas/2026-12-03.md) |
| `sudo adduser` | Crea un usuario nuevo con su carpeta y contraseña. | `sudo adduser practica` | [3 dic](notas/2026-12-03.md) |
| `sudo -u` | Ejecuta un comando como otro usuario (sirve para probar permisos). | `sudo -u practica ls /home/kali/Def-Attk/notas` | [3 dic](notas/2026-12-03.md) |
| `id` | Muestra el UID, el GID y los grupos de un usuario. | `id practica` | [3 dic](notas/2026-12-03.md) |
| `sudo deluser --remove-home` | Borra un usuario y su carpeta personal. | `sudo deluser --remove-home practica` | [3 dic](notas/2026-12-03.md) |
| `chown -R` | Cambia el dueño y el grupo de una carpeta y todo su contenido. | `sudo chown -R kali:kali /tmp/prueba-permisos` | [3 dic](notas/2026-12-03.md) |
| `touch` | Crea un archivo vacío. | `sudo -u practica touch /home/kali/Def-Attk/notas/prueba.txt` | [3 dic](notas/2026-12-03.md) |

Valores octales: `r` = 4, `w` = 2, `x` = 1. Cada dígito es la suma para usuario, grupo y otros (`7` = `rwx`, `5` = `r-x`, `6` = `rw-`, `0` = `---`).

## 4. Redirecciones

| Operador | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `>` | Crea o **reemplaza** un archivo con la salida. | `echo "# Scripts del laboratorio" > scripts/README.md` | [3 dic](notas/2026-12-03.md) |
| `: > archivo` | Vacía un archivo (o lo crea vacío). | `: > auth.log` | [4 dic](notas/2026-12-04.md) |
| `>>` | **Agrega** la salida al final del archivo. | `echo "mundo" >> prueba.txt` | [4 dic](notas/2026-12-04.md) |
| `2>` | Manda solo los errores a un archivo. | `ls /root 2> errores.txt` | [4 dic](notas/2026-12-04.md) |
| `> archivo 2>&1` | Manda la salida normal y los errores al mismo archivo. | `ls /etc /noexiste > salida.txt 2>&1` | [4 dic](notas/2026-12-04.md) |

## 5. Pipes

| Operador | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `\|` | Pasa la salida de un comando como entrada del siguiente. | `ls -l /etc \| wc -l` | [4 dic](notas/2026-12-04.md) |
| `tee` | Guarda la salida en un archivo y además la pasa al siguiente comando. | `ls /etc \| tee lista.txt \| wc -l` | [4 dic](notas/2026-12-04.md) |

## 6. Procesos

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `ps aux` | Lista todos los procesos del sistema. Con `\| grep` también sale la línea del propio grep. | `ps aux \| grep bash` | [4 dic](notas/2026-12-04.md) |
| `pgrep -a` | Busca procesos por nombre y muestra su comando, sin el ruido de `grep`. | `pgrep -a bash` | [4 dic](notas/2026-12-04.md) |

## 7. grep: buscar

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `grep` | Muestra las líneas que contienen un texto. | `grep "Failed" auth.log` | [4 dic](notas/2026-12-04.md) |
| `grep -c` | Solo cuenta cuántas líneas coinciden. | `grep -c "Failed" auth.log` | [4 dic](notas/2026-12-04.md) |
| `grep -i` | Busca sin distinguir mayúsculas. | `grep -i "failed" auth.log` | [4 dic](notas/2026-12-04.md) |
| `grep -v` | Muestra lo que **no** contiene el texto. | `grep -v "Failed" auth.log` | [4 dic](notas/2026-12-04.md) |
| `grep -n` | Muestra el número de línea. | `grep -n "Accepted" auth.log` | [4 dic](notas/2026-12-04.md) |
| `grep -E` | Usa expresiones regulares extendidas (p. ej. varias palabras con `\|`). | `grep -E "Failed\|Accepted" auth.log` | [4 dic](notas/2026-12-04.md) |
| `grep -rnE "PATRÓN" --exclude-dir=CARPETA .` | Busca un patrón en todo el repositorio, con archivo y número de línea, sin entrar en la carpeta indicada. | `grep -rnE "192\.168\.[0-9]+\.[0-9]+" --exclude-dir=.git .` | [19 dic](notas/2026-12-19.md#21-comandos-de-búsqueda) |
| `grep -rl "TEXTO" CARPETA` | Busca en todos los archivos de una carpeta y muestra solo los nombres de los que contienen el texto. | `grep -rl "BEGIN OPENSSH PRIVATE KEY" --exclude-dir=.git .` | [19 dic](notas/2026-12-19.md#21-comandos-de-búsqueda) |

## 8. awk: tomar columnas

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `awk '{print $N}'` | Imprime la columna N de cada línea. | `awk '{print $11}' auth.log` | [4 dic](notas/2026-12-04.md) |
| `awk '/patrón/ {print ...}'` | Imprime columnas solo de las líneas que coinciden con el patrón. | `awk '/Accepted/ {print $1, $2, $3, $9, $11}' auth.log` | [4 dic](notas/2026-12-04.md) |

## 9. sed: transformar texto

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `sed -n 'X,Yp'` | Muestra solo las líneas X a Y. | `sed -n '1,3p' auth.log` | [4 dic](notas/2026-12-04.md) |
| `sed 's/a/b/'` | Reemplaza la primera ocurrencia de cada línea. | `sed 's/Failed/FALLO/' auth.log` | [4 dic](notas/2026-12-04.md) |
| `sed -E 's/a/b/g'` | Reemplaza todas las ocurrencias, con expresiones regulares extendidas. | `sed -E 's/10\.10\.10\./x.x.x./g' auth.log` | [4 dic](notas/2026-12-04.md) |

## 10. Ordenar y contar

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `sort` | Ordena las líneas alfabéticamente. | `sort` | [4 dic](notas/2026-12-04.md) |
| `uniq -c` | Junta líneas repetidas seguidas y cuenta cuántas hay (va después de `sort`). | `sort \| uniq -c` | [4 dic](notas/2026-12-04.md) |
| `sort -rn` | Ordena por número, de mayor a menor. | `uniq -c \| sort -rn` | [4 dic](notas/2026-12-04.md) |

## 11. Scripting en Bash

| Elemento | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `for ... do ... done` | Repite comandos para cada valor de una lista. | `for i in $(seq 1 30); do ... done` | [4 dic](notas/2026-12-04.md) |
| `seq` | Genera una secuencia de números. | `seq 1 30` | [4 dic](notas/2026-12-04.md) |
| `$(...)` | Sustituye por la salida de un comando. | `$(seq 1 30)` | [4 dic](notas/2026-12-04.md) |
| `$((...))` | Hace una operación aritmética. | `$((40000+i))` | [4 dic](notas/2026-12-04.md) |
| `$RANDOM` | Número aleatorio; con `%` se limita el rango. | `$((RANDOM % 3 + 10))` | [4 dic](notas/2026-12-04.md) |
| `printf` | Da formato a un texto o número. | `printf %02d $i` | [4 dic](notas/2026-12-04.md) |
| `printf "...\n" > ARCHIVO` | Crea un archivo de varias líneas; cada `\n` es un salto de línea. | `printf "10.10.20.10 22 open\n10.10.20.10 80 open\n" > escaneo_ejemplo.txt` | [23 dic](notas/2026-12-23.md#2-archivos) |

## 12. Combinaciones usadas

### Top 5 de IP con intentos fallidos ([4 dic](notas/2026-12-04.md))

```bash
grep "Failed" auth.log | awk '{print $11}' | sort | uniq -c | sort -rn | head -5  # top 5 de IP con más intentos fallidos
```

| Paso | Qué hace | Ejemplo de lo que sale |
|---|---|---|
| `grep "Failed" auth.log` | Deja solo las líneas de intentos fallidos. | `Dec  4 10:00:07 ubuntu sshd[1007]: Failed password for root from 10.10.10.11 port 40007 ssh2` |
| `awk '{print $11}'` | Toma la columna 11 de cada línea, que es la IP. | `10.10.10.11` |
| `sort` | Ordena las IP para que las repetidas queden juntas. | `10.10.10.10` … `10.10.10.12` |
| `uniq -c` | Junta las repetidas y antepone cuántas veces aparece cada una. | `13 10.10.10.11` |
| `sort -rn` | Ordena por ese número, de mayor a menor. | la IP con más fallos primero |
| `head -5` | Se queda con las 5 primeras. | el top 5 |

> La columna 11 solo es la IP en este formato de log. En una línea `Failed password for invalid user admin from ...` la IP pasa a la columna 13.

### Top 5 de IP sin depender de la columna ([16 dic](notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog))

```bash
sudo grep "Failed password" /var/log/auth.log | awk '{for(i=1;i<=NF;i++) if($i=="from") print $(i+1)}' | sort | uniq -c | sort -rn | head -5  # top 5 de IP con intentos fallidos en el auth.log real
```

| Paso | Qué hace |
|---|---|
| `for(i=1;i<=NF;i++)` | Recorre todas las palabras de la línea (`NF` = número de palabras). |
| `if($i=="from") print $(i+1)` | Cuando encuentra la palabra `from`, imprime la siguiente, que es la IP. Así sirve también para las líneas `invalid user`, donde la IP cambia de columna. |

### Reporte anonimizado ([4 dic](notas/2026-12-04.md))

```bash
grep "Failed" auth.log | awk '{print $11}' | sort | uniq -c | sort -rn | head -5 > reporte-top5.txt  # guarda el top 5 en un archivo
sed -E 's/10\.10\.10\./x.x.x./g' reporte-top5.txt > reporte-anonimo.txt  # crea una copia del reporte con las IP ocultas
cat reporte-anonimo.txt  # muestra el reporte anonimizado
```

### Generar un `auth.log` de práctica ([4 dic](notas/2026-12-04.md))

```bash
mkdir -p ~/lab/practica && cd ~/lab/practica  # crea la carpeta de práctica y, si funcionó, entra en ella
: > auth.log    # vacía el archivo para que el bucle empiece de cero
for i in $(seq 1 30); do  # repite el bloque 30 veces (i = 1 a 30)
  ip="10.10.10.$((RANDOM % 3 + 10))"  # elige al azar una IP entre .10 y .12
  echo "Dec  4 10:00:$(printf %02d $i) ubuntu sshd[$((1000+i))]: Failed password for root from $ip port $((40000+i)) ssh2" >> auth.log  # agrega una línea de intento fallido al log
done  # fin del bucle
echo "Dec  4 11:00:00 ubuntu sshd[2000]: Accepted password for kali from 10.10.10.10 port 50000 ssh2" >> auth.log  # agrega un acceso aceptado al final
wc -l auth.log  # cuenta las líneas del log (deben ser 31)
```

> Genera 30 intentos fallidos y 1 acceso `Accepted` (31 líneas). La línea `Accepted` es la que usan `grep -n "Accepted"` y `awk '/Accepted/ …'`.

## 13. PowerShell (anfitrión Windows)

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `Get-ChildItem -Recurse -Filter` | Busca archivos y carpetas por nombre, entrando en subcarpetas (como `find`). | `Get-ChildItem -Path $HOME -Recurse -Filter "kali*"` | [2 dic](notas/2026-12-02.md) |
| `-ErrorAction SilentlyContinue` | Oculta los errores (p. ej. carpetas sin permiso) y sigue (como `2>/dev/null`). | `... -ErrorAction SilentlyContinue` | [2 dic](notas/2026-12-02.md) |
| `\| Select-Object` | Se queda solo con las columnas indicadas (como `awk '{print ...}'`). | `... \| Select-Object FullName, Length` | [2 dic](notas/2026-12-02.md) |
| `Get-FileHash -Algorithm SHA256` | Calcula el hash de un archivo para verificar su integridad. | `Get-FileHash .\kali-linux-2026.3-virtualbox-amd64.7z -Algorithm SHA256` | [2 dic](notas/2026-12-02.md) |

## 14. Redes

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `ip a` | Muestra las interfaces de red, su MAC y sus direcciones IP. | `ip a` | [5 dic](notas/2026-12-05.md) |
| `ip route` | Muestra la tabla de rutas y el gateway por defecto. | `ip route` | [5 dic](notas/2026-12-05.md) |
| `cat /etc/resolv.conf` | Muestra los servidores DNS que usa el equipo. | `cat /etc/resolv.conf` | [5 dic](notas/2026-12-05.md) |
| `ping -c N` | Comprueba la conectividad con un equipo enviando N paquetes ICMP. | `ping -c 4 kali.org` | [5 dic](notas/2026-12-05.md) |
| `ss -tuln` | Lista los puertos TCP y UDP que están escuchando, en números. | `ss -tuln` | [5 dic](notas/2026-12-05.md) |
| `ss -tn` | Lista las conexiones TCP activas. | `ss -tn` | [5 dic](notas/2026-12-05.md) |
| `sudo ss -tulnp` | Como `ss -tuln`, pero muestra qué proceso abre cada puerto (`-p` necesita `sudo`). | `sudo ss -tulnp` | [5 dic](notas/2026-12-05.md) |
| `nslookup` | Pregunta a un servidor DNS la IP de un nombre. | `nslookup kali.org` | [5 dic](notas/2026-12-05.md) |
| `dig` | Consulta DNS con la respuesta completa (cabecera, secciones, tiempo). | `dig kali.org` | [5 dic](notas/2026-12-05.md) |
| `dig +short` | Consulta DNS mostrando solo la respuesta. | `dig +short kali.org` | [5 dic](notas/2026-12-05.md) |
| `dig TIPO` | Consulta un tipo de registro concreto (A, AAAA, MX, CNAME…). | `dig MX kali.org` | [5 dic](notas/2026-12-05.md) |
| `traceroute` | Muestra los saltos (routers) hasta un destino. | `traceroute kali.org` | [5 dic](notas/2026-12-05.md) |
| `sudo apt install` | Instala un paquete. | `sudo apt install traceroute` | [5 dic](notas/2026-12-05.md) |
| `sudo apt install -y` | Instala un paquete sin preguntar confirmación. | `sudo apt install ipcalc -y` | [7 dic](notas/2026-12-07.md) |
| `ipcalc` | Calcula red, máscara, broadcast, rango de hosts y número de hosts de una IP con prefijo, para comprobar un cálculo de subnetting. | `ipcalc 10.10.20.77/26` | [7 dic](notas/2026-12-07.md) |
| `curl -I` | Pide solo las cabeceras de una página (petición `HEAD`); sirve para generar tráfico HTTP o HTTPS corto y fácil de seguir en Wireshark. | `curl -I http://example.com` | [10 dic](notas/2026-12-10.md#23-el-handshake-de-tcp) |

## 15. Verificar descargas (GPG)

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `wget -q -O - URL \| gpg --import` | Descarga una llave pública y la importa al llavero de GPG sin guardarla en disco. | `wget -q -O - https://archive.kali.org/archive-key.asc \| gpg --import` | [2 dic](notas/2026-12-02.md#firma-gpg-del-archivo-de-hashes) |
| `gpg --fingerprint` | Muestra la huella de una llave para compararla con la oficial. | `gpg --fingerprint 827C8569F2518CC677FECA1AED65462EC8D5E4C5` | [2 dic](notas/2026-12-02.md#firma-gpg-del-archivo-de-hashes) |
| `wget -q URL{a,b}` | Descarga varios archivos a la vez usando llaves `{}` de Bash. | `wget -q https://cdimage.kali.org/kali-2026.3/SHA256SUMS{.gpg,}` | [2 dic](notas/2026-12-02.md#firma-gpg-del-archivo-de-hashes) |
| `gpg --verify FIRMA ARCHIVO` | Comprueba que un archivo está firmado por la llave importada (`Good signature`). | `gpg --verify SHA256SUMS.gpg SHA256SUMS` | [2 dic](notas/2026-12-02.md#firma-gpg-del-archivo-de-hashes) |
| `grep -i HASH SHA256SUMS` | Comprueba que el hash calculado aparece en el archivo de hashes firmado. | `grep -i 84863c4f... SHA256SUMS` | [2 dic](notas/2026-12-02.md#firma-gpg-del-archivo-de-hashes) |
| `gpg --keyid-format long --verify FIRMA ARCHIVO` | Igual que `gpg --verify`, pero muestra el ID largo de la llave; sin la llave importada dice `Can't check signature: No public key` y muestra qué llave buscar. | `gpg --keyid-format long --verify SHA256SUMS.gpg SHA256SUMS` | [vms.md](vms.md#verificación-de-la-firma-gpg-1) |
| `gpg --keyserver SERVIDOR --recv-keys ID` | Importa una llave pública desde un servidor de llaves usando su ID o huella. | `gpg --keyserver hkp://keyserver.ubuntu.com --recv-keys 0x843938DF228D22F7B3742BC0D94AA3F0EFE21092` | [vms.md](vms.md#verificación-de-la-firma-gpg-1) |
| `sha256sum -c SHA256SUMS 2>&1 \| grep OK` | Calcula el hash de los archivos listados en `SHA256SUMS` que estén en la carpeta y deja solo los que coinciden (`archivo: OK`); `2>&1` junta los errores de los que no están para que `grep` los descarte. | `sha256sum -c SHA256SUMS 2>&1 \| grep OK` | [vms.md](vms.md#verificación-de-la-firma-gpg-1) |

## 16. Wireshark: filtros de visualización

Se escriben en la barra de filtro de Wireshark (no en la terminal). Solo ocultan paquetes de la vista; la captura no cambia.

| Filtro | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `icmp` | Muestra solo el tráfico ICMP (los Echo request y Echo reply de `ping`). | `icmp` | [10 dic](notas/2026-12-10.md#21-ping-icmp) |
| `dns` | Muestra solo las consultas y respuestas DNS. | `dns` | [10 dic](notas/2026-12-10.md#22-dns) |
| `tcp.flags.syn == 1` | Muestra los segmentos con la bandera SYN (el SYN y el SYN/ACK del handshake). | `tcp.flags.syn == 1 \|\| http` | [10 dic](notas/2026-12-10.md#23-el-handshake-de-tcp) |
| `A \|\| B` | Muestra los paquetes que cumplen uno u otro filtro (O lógico). | `tcp.flags.syn == 1 \|\| http` | [10 dic](notas/2026-12-10.md#23-el-handshake-de-tcp) |
| `http` | Muestra solo las peticiones y respuestas HTTP (texto plano). | `http` | [10 dic](notas/2026-12-10.md#23-el-handshake-de-tcp) |
| `tls` | Muestra solo el tráfico TLS (Client Hello, Server Hello, Application Data de HTTPS). | `tls` | [10 dic](notas/2026-12-10.md#24-http-frente-a-https) |
| `tcp.port == N` | Muestra solo el tráfico TCP que va o viene del puerto N. | `tcp.port == 22` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `A && B` | Muestra los paquetes que cumplen los dos filtros (Y lógico). | `tcp.flags.syn == 1 && tcp.flags.ack == 0` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Muestra solo los SYN que inician conexión (sin el SYN/ACK); una avalancha de ellos delata un escaneo. | `tcp.flags.syn == 1 && tcp.flags.ack == 0` | [12 dic](notas/2026-12-12.md#3-práctica) |

## 17. Servicios y escaneo (Nmap)

Solo contra mis propias VM (en el 12 dic, `127.0.0.1`).

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `sudo systemctl start` | Arranca un servicio del sistema. | `sudo systemctl start ssh` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `python3 -m http.server PUERTO` | Levanta un servidor web de prueba que sirve la carpeta actual en ese puerto. | `python3 -m http.server 8080` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `grep -E ':A\|:B'` | Filtra la salida de `ss` para ver solo esos puertos. | `ss -tuln \| grep -E ':22\|:8080'` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `nmap IP` | Escanea los 1000 puertos TCP más comunes de un equipo. | `nmap 127.0.0.1` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `nmap -p` | Escanea solo los puertos indicados (lista, rango o `-p-` para los 65535). | `nmap -p 22,80,8080 127.0.0.1` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `nmap -sV` | Identifica el programa y la versión detrás de cada puerto abierto. | `nmap -sV -p 22,8080 127.0.0.1` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `nmap -sS` | Escaneo SYN ("medio abierto"): corta con RST sin completar la conexión. | `sudo nmap -sS -p 22 127.0.0.1` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `getcap ARCHIVO` | Muestra las capacidades asignadas a un ejecutable (por qué Nmap hace `-sS` sin `sudo` en Kali). | `getcap /usr/lib/nmap/nmap` | [12 dic](notas/2026-12-12.md#32-primeros-escaneos) |
| `nmap -sT` | Escaneo connect: completa el handshake TCP. No necesita sudo. | `nmap -sT -p 22 127.0.0.1` | [12 dic](notas/2026-12-12.md#3-práctica) |
| `sudo iptables -A INPUT ... -j DROP` | Agrega una regla que descarta en silencio lo que entra a ese puerto (Nmap lo ve `filtered`). | `sudo iptables -A INPUT -p tcp --dport 8080 -j DROP` | [12 dic](notas/2026-12-12.md#34-puerto-filtered) |
| `sudo iptables -D INPUT ...` | Borra esa misma regla (se escribe igual, con `-D`). | `sudo iptables -D INPUT -p tcp --dport 8080 -j DROP` | [12 dic](notas/2026-12-12.md#34-puerto-filtered) |

## 18. SSH y servidor web

En srv-ubuntu y en Kali, dentro de la red NAT temporal `lab-temporal`.

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `sudo apt update && sudo apt upgrade -y` | Actualiza la lista de paquetes y, si eso funcionó, instala las versiones nuevas sin preguntar. | `sudo apt update && sudo apt upgrade -y` | [14 dic](notas/2026-12-14.md#31-configuración-del-servidor) |
| `hostnamectl` | Muestra el nombre del equipo y datos del sistema (SO, kernel, si es VM). | `hostnamectl` | [14 dic](notas/2026-12-14.md#31-configuración-del-servidor) |
| `systemctl status` | Muestra si un servicio está activo, desde cuándo y sus últimos mensajes (se sale con `q`). | `systemctl status ssh` | [14 dic](notas/2026-12-14.md#31-configuración-del-servidor) |
| `sudo systemctl enable --now SERVICIO` | Arranca el servicio ya (`--now`) y lo deja configurado para que arranque solo en cada reinicio (`enable`). | `sudo systemctl enable --now ssh` | [18 dic](notas/2026-12-18.md#1-comandos-relevantes) |
| `ssh usuario@IP` | Abre una sesión remota y cifrada en otro equipo. | `ssh vboxuser@10.0.2.4` | [14 dic](notas/2026-12-14.md#33-iniciar-conexión-ssh-desde-kali) |
| `sudo grep "Accepted" /var/log/auth.log` | Muestra los inicios de sesión SSH aceptados en el servidor. | `sudo grep "Accepted" /var/log/auth.log` | [14 dic](notas/2026-12-14.md#33-iniciar-conexión-ssh-desde-kali) |
| `sudo apt install PAQUETE -y` | Instala un paquete sin pedir confirmación. | `sudo apt install nginx -y` | [14 dic](notas/2026-12-14.md#34-servidor-web-con-nginx) |
| `curl URL` | Pide una página web y muestra su contenido en la terminal. | `curl http://10.0.2.4` | [14 dic](notas/2026-12-14.md#34-servidor-web-con-nginx) |
| `sudo tail /var/log/nginx/access.log` | Muestra las últimas 10 peticiones que recibió nginx. | `sudo tail /var/log/nginx/access.log` | [14 dic](notas/2026-12-14.md#34-servidor-web-con-nginx) |

## 19. Firewall de Ubuntu (ufw)

En srv-ubuntu. Todos los cambios de ufw necesitan `sudo` (sin él sale `ERROR: You need to be root to run this script`).

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `sudo ufw default deny incoming` | Política por defecto: bloquea todo lo que entra y no tenga una regla `allow`. | `sudo ufw default deny incoming` | [15 dic](notas/2026-12-15.md#31-firewall-ufw) |
| `sudo ufw default allow outgoing` | Política por defecto: deja salir todo lo que sale del equipo. | `sudo ufw default allow outgoing` | [15 dic](notas/2026-12-15.md#31-firewall-ufw) |
| `sudo ufw allow from IP` | Permite todo lo que llega desde esa IP, a cualquier puerto. | `sudo ufw allow from 10.0.2.4` | [15 dic](notas/2026-12-15.md#31-firewall-ufw) |
| `sudo ufw allow from IP to any port N proto tcp` | Permite solo ese puerto TCP y solo desde esa IP; `comment` le pone una descripción a la regla. | `sudo ufw allow from 10.0.2.4 to any port 22 proto tcp comment 'SSH solo desde Kali'` | [15 dic](notas/2026-12-15.md#31-firewall-ufw) |
| `sudo ufw allow N/tcp` | Permite ese puerto TCP desde cualquier IP (crea también la regla para IPv6). | `sudo ufw allow 80/tcp comment 'Web nginx'` | [15 dic](notas/2026-12-15.md#31-firewall-ufw) |
| `sudo ufw enable` | Activa el firewall y lo deja activo al reiniciar. | `sudo ufw enable` | [15 dic](notas/2026-12-15.md#31-firewall-ufw) |
| `sudo ufw status numbered` | Muestra si ufw está activo y sus reglas con número (el número sirve para borrarlas). | `sudo ufw status numbered` | [15 dic](notas/2026-12-15.md#31-firewall-ufw) |
| `sudo ufw logging on` | Activa el registro de ufw: lo que bloquea queda en `/var/log/ufw.log` como `[UFW BLOCK]`. | `sudo ufw logging on` | [15 dic](notas/2026-12-15.md#32-registro-de-ufw) |
| `sudo tail -5 /var/log/ufw.log` | Muestra los 5 últimos registros de ufw. | `sudo tail -5 /var/log/ufw.log` | [15 dic](notas/2026-12-15.md#32-registro-de-ufw) |

## 20. Llaves SSH

Las llaves se crean en Kali y la pública se copia a srv-ubuntu.

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `ssh-keygen -t ed25519 -C "comentario"` | Crea un par de llaves (privada `~/.ssh/id_ed25519` y pública `.pub`); pide una passphrase opcional. | `ssh-keygen -t ed25519 -C "kali-atacante lab"` | [15 dic](notas/2026-12-15.md#33-llaves-ssh) |
| `ls -l ~/.ssh/` | Lista las llaves y sus permisos (la privada debe ser `-rw-------`). | `ls -l ~/.ssh/` | [15 dic](notas/2026-12-15.md#33-llaves-ssh) |
| `ssh-copy-id usuario@IP` | Copia la llave pública al `~/.ssh/authorized_keys` del servidor (pide la contraseña esa vez). | `ssh-copy-id vboxuser@10.0.2.4` | [15 dic](notas/2026-12-15.md#33-llaves-ssh) |
| `sudo cp ARCHIVO ARCHIVO.bak` | Hace una copia de seguridad antes de editar un archivo de configuración. | `sudo cp /etc/ssh/sshd_config /etc/ssh/sshd_config.bak` | [15 dic](notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña) |
| `sudo nano ARCHIVO` | Abre un archivo en el editor de texto de la terminal, como administrador. | `sudo nano /etc/ssh/sshd_config` | [15 dic](notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña) |
| `sudo grep -r "TEXTO" CARPETA` | Busca un texto en todos los archivos de una carpeta. | `sudo grep -r "PasswordAuthentication" /etc/ssh/sshd_config.d/` | [15 dic](notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña) |
| `sudo sshd -t` | Revisa que la configuración de SSH no tenga errores antes de reiniciar (si no dice nada, está bien). | `sudo sshd -t` | [15 dic](notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña) |
| `sudo sshd -T \| grep passwordauthentication` | Muestra la configuración que SSH está usando de verdad (junta `sshd_config` y `sshd_config.d/`); aquí, si acepta contraseñas. | `sudo sshd -T \| grep passwordauthentication` | [18 dic](notas/2026-12-18.md#1-comandos-relevantes) |
| `sudo systemctl restart SERVICIO` | Reinicia un servicio para que tome la configuración nueva. | `sudo systemctl restart ssh` | [15 dic](notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña) |
| `ssh -o PubkeyAuthentication=no usuario@IP` | Intenta entrar sin usar la llave, para comprobar que la contraseña ya no sirve. | `ssh -o PubkeyAuthentication=no vboxuser@10.0.2.4` | [15 dic](notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña) |

## 21. Registros (logs)

En srv-ubuntu. Leer `/var/log/auth.log` y el journal necesita `sudo`. Las horas salen en UTC.

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `sudo tail -N /var/log/auth.log` | Muestra las N últimas líneas del registro de autenticación (SSH, sudo, sesiones). | `sudo tail -20 /var/log/auth.log` | [16 dic](notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog) |
| `sudo tail -f /var/log/auth.log` | Sigue en vivo el registro de autenticación: muestra cada línea nueva al llegar (se sale con Ctrl+C). | `sudo tail -f /var/log/auth.log` | [18 dic](notas/2026-12-18.md#1-comandos-relevantes) |
| `sudo grep "Failed password" /var/log/auth.log` | Muestra los intentos de entrar con contraseña incorrecta. | `sudo grep "Failed password" /var/log/auth.log` | [16 dic](notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog) |
| `sudo grep -c "sshd.*Failed password" /var/log/auth.log` | Cuenta solo los intentos fallidos de SSH (sin `sshd.*` también cuenta las líneas de `sudo` de tus propias búsquedas). | `sudo grep -c "sshd.*Failed password" /var/log/auth.log` | [16 dic](notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog) |
| `sudo grep "invalid user" /var/log/auth.log` | Muestra los intentos con usuarios que no existen en el equipo. | `sudo grep "invalid user" /var/log/auth.log` | [16 dic](notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog) |
| `sudo journalctl -u SERVICIO --since "TIEMPO"` | Muestra los registros de un servicio desde ese momento. | `sudo journalctl -u ssh --since "1 hour ago"` | [16 dic](notas/2026-12-16.md#32-consultas-con-journalctl) |
| `sudo journalctl -u SERVICIO -f` | Sigue en vivo los registros de un servicio (se sale con Ctrl+C). | `sudo journalctl -u ssh -f` | [16 dic](notas/2026-12-16.md#32-consultas-con-journalctl) |
| `sudo journalctl -p err --since today` | Muestra solo los mensajes de error o más graves de hoy. | `sudo journalctl -p err --since today` | [16 dic](notas/2026-12-16.md#32-consultas-con-journalctl) |
| `sudo journalctl -k \| grep "UFW BLOCK" \| tail -5` | Mensajes del núcleo (`-k`), filtrados a los bloqueos de ufw, los 5 últimos. | `sudo journalctl -k \| grep "UFW BLOCK" \| tail -5` | [16 dic](notas/2026-12-16.md#32-consultas-con-journalctl) |

## 22. Python

| Comando | Para qué sirve | Ejemplo | Nota |
|---|---|---|---|
| `python3 --version` | Muestra la versión de Python instalada. | `python3 --version` | [21 dic](notas/2026-12-21.md#1-preparación) |
| `python3 ARCHIVO.py` | Ejecuta un script de Python. | `python3 scripts/practica_variables.py` | [21 dic](notas/2026-12-21.md#2-variables-y-tipos) |
