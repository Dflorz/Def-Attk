# Guía de comandos

Guía de comandos de Linux, Bash y redes usados en el laboratorio. Se pasa en limpio el 18 dic.

## Linux básico

Comandos de uso diario en Kali y Ubuntu. Si dudas de una opción, `man <comando>` o `<comando> --help`.

### Moverse por el sistema de archivos

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `pwd` | Muestra la carpeta en la que estás. | `pwd` |
| `ls` | Lista el contenido de una carpeta. `-l` da detalles, `-a` incluye ocultos, `-h` tamaños legibles. | `ls -lah ~/Def-Attk` |
| `cd` | Cambia de carpeta. `cd` solo va a tu home, `cd ..` sube un nivel, `cd -` vuelve a la anterior. | `cd /var/log` |
| `tree` | Muestra un árbol de carpetas (en Ubuntu: `sudo apt install tree`). | `tree -L 2 ~/Def-Attk` |

### Crear, copiar, mover y borrar

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `mkdir` | Crea carpetas. `-p` crea también las intermedias. | `mkdir -p ~/lab/capturas/dia10` |
| `touch` | Crea un archivo vacío o actualiza su fecha. | `touch notas.txt` |
| `cp` | Copia archivos. `-r` copia carpetas completas. | `cp -r ~/lab ~/lab-respaldo` |
| `mv` | Mueve o renombra. | `mv notas.txt docs/notas/dia3.txt` |
| `rm` | Borra archivos. `-r` borra carpetas, `-i` pide confirmación. No hay papelera. | `rm -i prueba.txt` |
| `rmdir` | Borra una carpeta vacía. | `rmdir capturas-viejas` |
| `ln -s` | Crea un enlace simbólico (acceso directo). | `ln -s /var/log/auth.log ~/auth.log` |

### Ver y buscar contenido

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `cat` | Muestra un archivo completo en pantalla. | `cat /etc/hostname` |
| `less` | Lee un archivo largo página a página (`/` busca, `q` sale). | `less /var/log/syslog` |
| `head` / `tail` | Muestra el inicio o el final de un archivo. `tail -f` sigue el archivo en vivo. | `sudo tail -f /var/log/auth.log` |
| `wc` | Cuenta líneas, palabras y bytes. `-l` solo líneas. | `wc -l /etc/passwd` |
| `grep` | Busca texto dentro de archivos. `-i` ignora mayúsculas, `-r` recursivo, `-n` número de línea. | `grep -i "failed password" /var/log/auth.log` |
| `find` | Busca archivos por nombre, tipo, tamaño o permisos. | `find / -name "*.conf" -type f 2>/dev/null` |
| `which` | Dice dónde está instalado un programa. | `which nmap` |
| `file` | Dice qué tipo de archivo es. | `file kali-linux.iso` |

### Ayuda e historial

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `man` | Abre el manual de un comando. | `man chmod` |
| `--help` | Ayuda corta del comando. | `ls --help` |
| `history` | Lista los comandos que has escrito. `!n` repite el número n. | `history \| grep ssh` |
| `clear` | Limpia la pantalla (o `Ctrl+L`). | `clear` |

### Administración y paquetes

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `sudo` | Ejecuta un comando como root. Úsalo solo cuando haga falta. | `sudo systemctl restart ssh` |
| `sudo -i` | Abre una consola de root (salir con `exit`). | `sudo -i` |
| `apt update` | Actualiza la lista de paquetes. | `sudo apt update` |
| `apt upgrade` | Instala las actualizaciones disponibles. | `sudo apt upgrade -y` |
| `apt install` | Instala un paquete. | `sudo apt install wireshark` |
| `apt remove` | Desinstala un paquete. | `sudo apt remove telnet` |
| `systemctl` | Controla servicios: `status`, `start`, `stop`, `restart`, `enable`. | `sudo systemctl status ssh` |

### Información del sistema y procesos

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `uname -a` | Muestra el kernel y la arquitectura. | `uname -a` |
| `hostname` | Muestra el nombre de la máquina. | `hostname` |
| `df -h` | Espacio libre en disco. | `df -h` |
| `du -sh` | Cuánto ocupa una carpeta. | `du -sh ~/Descargas` |
| `free -h` | Memoria RAM usada y libre. | `free -h` |
| `ps aux` | Lista todos los procesos. | `ps aux \| grep sshd` |
| `top` / `htop` | Procesos en vivo (salir con `q`). | `htop` |
| `kill` | Termina un proceso por su PID. `-9` lo fuerza. | `kill 1234` |
| `ip a` | Muestra interfaces y direcciones IP de la VM. | `ip a` |
| `shutdown` / `reboot` | Apaga o reinicia la VM. | `sudo shutdown now` |

### Atajos de la terminal

- `Tab` autocompleta comandos y rutas.
- `Ctrl+C` corta el comando en curso.
- `Ctrl+R` busca en el historial.
- `↑` / `↓` recorren los comandos anteriores.
- `~` es tu carpeta personal, `.` la carpeta actual y `..` la de arriba.

## Permisos

### Leer `ls -l`

```text
-rwxr-x--- 1 diego lab 4096 dic  3 14:00 escaner.py
│└┬┘└┬┘└┬┘   └─┬─┘ └┬┘
│ │  │  │      │    └── grupo dueño
│ │  │  │      └─────── usuario dueño
│ │  │  └── otros (o): ---  sin permisos
│ │  └───── grupo (g): r-x  leer y ejecutar
│ └──────── usuario (u): rwx  leer, escribir y ejecutar
└────────── tipo: - archivo, d carpeta, l enlace
```

| Letra | En un archivo | En una carpeta | Valor octal |
|---|---|---|---|
| `r` | Leer el contenido. | Listar lo que contiene. | 4 |
| `w` | Modificarlo. | Crear, borrar o renombrar archivos dentro. | 2 |
| `x` | Ejecutarlo como programa. | Entrar con `cd`. | 1 |

El número octal de cada grupo es la suma: `rwx` = 4+2+1 = 7, `r-x` = 5, `r--` = 4, `---` = 0. Por eso `rwxr-x---` es `750`.

### Usuarios y grupos

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `whoami` | Muestra con qué usuario estás. | `whoami` |
| `id` | Muestra tu UID, GID y los grupos a los que perteneces. | `id diego` |
| `groups` | Lista los grupos de un usuario. | `groups diego` |
| `who` / `w` | Muestra quién tiene sesión abierta en la máquina. | `w` |
| `adduser` | Crea un usuario con home y contraseña (forma interactiva de Debian/Ubuntu). | `sudo adduser analista` |
| `passwd` | Cambia la contraseña de un usuario. | `sudo passwd analista` |
| `groupadd` | Crea un grupo. | `sudo groupadd lab` |
| `usermod -aG` | Añade un usuario a un grupo sin quitarle los demás (no olvides la `-a`). | `sudo usermod -aG lab analista` |
| `deluser` | Borra un usuario. `--remove-home` borra también su carpeta. | `sudo deluser --remove-home analista` |
| `su` | Cambia a otro usuario. | `su - analista` |
| `sudo -l` | Muestra qué puede ejecutar tu usuario con sudo. | `sudo -l` |

Archivos donde vive esta información: `/etc/passwd` (usuarios), `/etc/group` (grupos) y `/etc/shadow` (hashes de contraseñas, solo root).

### Cambiar permisos con `chmod`

Modo simbólico: quién (`u` usuario, `g` grupo, `o` otros, `a` todos), operación (`+` añade, `-` quita, `=` fija exacto) y permiso (`r`, `w`, `x`).

| Ejemplo | Qué hace |
|---|---|
| `chmod u+x escaner.py` | Da permiso de ejecución al dueño. |
| `chmod go-w notas.txt` | Quita escritura al grupo y a otros. |
| `chmod o= secreto.txt` | Deja a otros sin ningún permiso. |
| `chmod u=rwx,g=rx,o= script.sh` | Fija `rwxr-x---` de una vez. |
| `chmod -R g+r docs/` | Da lectura al grupo en toda la carpeta (recursivo). |

Modo octal: tres dígitos, uno para usuario, grupo y otros.

| Ejemplo | Resultado | Uso típico |
|---|---|---|
| `chmod 755 script.sh` | `rwxr-xr-x` | Scripts y programas que todos pueden ejecutar. |
| `chmod 750 script.sh` | `rwxr-x---` | Scripts solo para ti y tu grupo. |
| `chmod 644 index.html` | `rw-r--r--` | Archivos normales y páginas web. |
| `chmod 640 config.conf` | `rw-r-----` | Configuración que el grupo puede leer. |
| `chmod 600 ~/.ssh/id_ed25519` | `rw-------` | Llaves privadas SSH (SSH las rechaza si son más abiertas). |
| `chmod 700 ~/.ssh` | `rwx------` | Carpeta `.ssh`. |

### Cambiar dueño y grupo

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `chown` | Cambia el usuario dueño. | `sudo chown diego notas.txt` |
| `chown usuario:grupo` | Cambia dueño y grupo a la vez. | `sudo chown www-data:www-data /var/www/html/index.html` |
| `chown -R` | Lo aplica a toda una carpeta. | `sudo chown -R diego:lab ~/lab` |
| `chgrp` | Cambia solo el grupo. | `sudo chgrp lab informe.md` |

### Permisos por defecto: `umask`

`umask` resta permisos a los archivos nuevos. Los archivos parten de `666` y las carpetas de `777`.

| Comando | Para qué sirve | Ejemplo |
|---|---|---|
| `umask` | Muestra la máscara actual (normalmente `0022`: archivos `644`, carpetas `755`). | `umask` |
| `umask -S` | La muestra en simbólico. | `umask -S` |
| `umask 027` | Archivos nuevos `640` y carpetas `750` en esta sesión. Para dejarlo fijo, añádelo a `~/.bashrc`. | `umask 027` |

### Permisos especiales

| Permiso | Qué hace | Ejemplo |
|---|---|---|
| SUID (`s` en el dueño, `4xxx`) | El programa corre con los permisos de su dueño (p. ej. root). Es un vector clásico de escalada de privilegios. | `ls -l /usr/bin/passwd` |
| SGID (`s` en el grupo, `2xxx`) | En carpetas, lo nuevo hereda el grupo de la carpeta. | `sudo chmod 2770 /srv/lab` |
| Sticky bit (`t`, `1xxx`) | En carpetas compartidas, solo el dueño puede borrar sus archivos (como `/tmp`). | `ls -ld /tmp` |

Buscar binarios con SUID en tu VM, útil para la parte defensiva y ofensiva del lab:

```bash
find / -perm -4000 -type f 2>/dev/null
```

### Errores comunes

- `Permission denied` al ejecutar un script: falta la `x`. Arreglo: `chmod u+x script.sh` y ejecutarlo con `./script.sh`.
- No usar `chmod 777`: le da escritura a cualquiera y es justo lo que se busca en una auditoría.
- Tras `usermod -aG` hay que cerrar sesión y volver a entrar para que el grupo nuevo aplique.

## Bash (pipes, redirecciones, grep/awk/sed)

## Redes

## SSH y servidor web

## Seguridad básica (ufw, llaves SSH)

## Logs (auth.log, journalctl)

## Nmap
