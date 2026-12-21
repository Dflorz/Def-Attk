# Correcciones pendientes

Correcciones que Claude no puede aplicar por su cuenta, porque necesitan algo que solo está en tu PC, en tus VM o en tu cabeza: correr un comando, subir una captura, decidir algo o escribirlo con tus palabras. Cada fila dice en qué archivo va y cómo aplicarla.

Cuando apliques una, cambia su **Estado** a `Hecha (AAAA-MM-DD)`. En la siguiente limpieza la fila se borra y su código pasa a [Historial: resueltas](#historial-resueltas), para que las revisiones que lo citan sigan teniendo sentido. Los códigos no se renumeran. Las correcciones nuevas se añaden al final de la tabla con la fecha en que se detectaron.

### Resaltados en las notas

Cada corrección tiene un código (**C01**, **C02**...). En la nota donde falta el valor hay un aviso que lo señala en el lugar exacto y enlaza a su fila:

```markdown
> [!WARNING]
> **⚠️ CORREGIR ([C08](...)):** falta la captura ...
```

En una tabla o en una viñeta el aviso va en la misma línea, solo en negrita: `**⚠️ CORREGIR ([C11](...)):** ...`.

Cuando apliques una corrección:

1. Escribe el valor en la nota.
2. Quita el resaltado: borra las dos líneas `> [!WARNING]` y `> **⚠️ CORREGIR (Cxx)...` (y la línea en blanco que deja), o el texto en negrita si está dentro de una tabla o viñeta. Para encontrarlo, busca `CORREGIR (C` o el código en el archivo.
3. Cambia el **Estado** de su fila a `Hecha (AAAA-MM-DD)` (o pide que se quite y pase al historial).

Las correcciones de `docs/vms.md`, `docs/direccionamiento.md` y las de fuera del repositorio no llevan resaltado: solo las de las notas diarias.

### Reglas para el agente

- El agente no marca una corrección como **Hecha** sin ver el cambio en el archivo. Quitar el aviso sin escribir el valor no la resuelve: la fila vuelve a `Pendiente`.
- El agente borra sus bloques `Corrección` cuando dejan de ser ciertos (por ejemplo, si la salida que señalaba ya se reemplazó).

## Contenido

1. [Comandos en el PC y en las VM](#1-comandos-en-el-pc-y-en-las-vm)
2. [Evidencias por subir](#2-evidencias-por-subir)
3. [Notas: lo que tienes que escribir tú](#3-notas-lo-que-tienes-que-escribir-tú)
4. [Decisiones pendientes](#4-decisiones-pendientes)
5. [Fuera del repositorio](#5-fuera-del-repositorio)
6. [Historial: resueltas](#historial-resueltas)

---

## 1. Comandos en el PC y en las VM

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c02"></a>**C02** Confirmar la fecha de descarga del `.7z` de Kali (hoy dice `2026-12-02 *`) | [`docs/vms.md`](../docs/vms.md#kali-linux-imagen-de-vm) | En PowerShell, en la carpeta del archivo: `(Get-Item .\kali-linux-2026.3-virtualbox-amd64.7z).CreationTime`. Escribe la fecha y quita el asterisco y la nota "Sin confirmar". | Hecha (2026-12-21) |
| 2026-12-13 | <a id="c03"></a>**C03** Confirmar los vCPU de Kali (hoy dice `2 *`) | [`docs/vms.md`](../docs/vms.md#recursos-asignados) | En Kali: `nproc`. Escribe el número en la columna vCPU y quita el asterisco. | Hecha (2026-12-21) |
| 2026-12-13 | <a id="c04"></a>**C04** Anotar el disco de Kali (columna vacía `____`) | [`docs/vms.md`](../docs/vms.md#recursos-asignados) | En VirtualBox: Configuración de la VM → Almacenamiento → disco `.vdi` (tamaño virtual). O en Kali: `lsblk -d -o NAME,SIZE`. Escribe el tamaño en la columna Disco. | Hecha (2026-12-21) |
| 2026-12-13 | <a id="c06"></a>**C06** Anotar la red de tu casa para comprobar que no se solapa con el lab | [nota 9 dic §3.1](../docs/notas/2026-12-09.md#31-subredes), [`docs/direccionamiento.md`](../docs/direccionamiento.md) | En PowerShell: `ipconfig`. Copia la red del adaptador Wi-Fi (ej. `192.168.1.0/24`, sin la IP exacta del PC) en lugar de "_Pendiente de Diego: anotar la red de tu casa_" en los dos archivos. Si coincide con `10.10.x.x` o `192.168.56.x`, avisa para cambiar el plan. | Hecha (2026-12-21) |
| 2026-12-13 | <a id="c07"></a>**C07** Cambiar la contraseña por defecto de Kali (`kali/kali`) antes de la etapa 3 | [`docs/vms.md`](../docs/vms.md#antes-de-pasar-kali-a-la-red-interna-9-ene) | En Kali: `passwd`. Cambia el estado de esa fila a "Hecho" (no escribas la contraseña en ningún archivo). **Revisión 13 dic:** el 13 dic quedaron arrancados `ssh` y un `python3 -m http.server`. Mientras siga `kali/kali`, al terminar cada sesión: `sudo systemctl stop ssh`, cerrar el `http.server` (Ctrl+C) y comprobar con `ss -tuln` que el 22 y el 8080 ya no escuchan. Mejor: haz el `passwd` al empezar la sesión del 14 dic (SSH). **Revisión 18 dic:** si restauras la snapshot sin hardening para el escenario 1 (`base-instalada.`), srv-ubuntu vuelve a aceptar `changeme` por SSH: cámbiala con `passwd` justo después de restaurar. | Hecha (2026-12-21) |
| 2026-12-13 | <a id="c22"></a>**C22** Pegar la salida real de `nmap -sV` (la que hay es copia de la anterior: misma hora 18:08, misma latencia y sale el puerto 80, que no se pidió) | [nota 12 dic §3.2](../docs/notas/2026-12-12.md#3-práctica) | En Kali, con `ssh` y el `http.server` arrancados: `nmap -sV -p 22,8080 127.0.0.1`. La salida real trae la columna VERSION (algo como `OpenSSH 10.x` y `SimpleHTTPServer 0.6 (Python 3.x)`). Pégala en lugar de la actual y explica la diferencia: puerto abierto frente a qué programa y versión hay detrás. Puedes hacerlo en la sesión del 14 dic con `nmap -sV -p 22 127.0.0.1`. | Hecha (2026-12-21) |
| 2026-12-13 | <a id="c23"></a>**C23** Explicar por qué `-sS` funcionó sin `sudo` (la sección 2 dice que necesita sudo, y `nmap 127.0.0.1` muestra `closed tcp ports (reset)`, propio de un escaneo SYN) | [nota 12 dic §2 y §3.2](../docs/notas/2026-12-12.md#2-escaneo-de-mis-vm) | En Kali: `id` y `getcap $(readlink -f $(which nmap))`. Si `id` da `uid=0`, la terminal era root; si `getcap` muestra `cap_net_raw,cap_net_admin`, nmap tiene capacidades de red asignadas. Escribe la explicación en la interpretación de 3.2 para que la sección 2 y las salidas no se contradigan. | Hecha (2026-12-21) |
| 2026-12-16 | <a id="c44"></a>**C44** Comando con el que se escribió la página de nginx y error `Def-Arrk` | [nota 14 dic §3.4](../docs/notas/2026-12-14.md#34-servidor-web-con-nginx) | En srv-ubuntu, pega en la nota el comando que usaste para cambiar `/var/www/html/index.html` (nginx trae "Welcome to nginx!"). Para corregir el texto: `echo "<h1>srv-ubuntu - laboratorio Def-Attk</h1>" \| sudo tee /var/www/html/index.html`, vuelve a correr `curl http://10.0.2.4` desde Kali y pega la salida nueva. | Pendiente |
| 2026-12-16 | <a id="c49"></a>**C49** Confirmar desde qué máquina corriste `curl` y `nmap` (el `access.log` los muestra desde `10.0.2.4`, la IP del servidor) | [nota 14 dic §3.4](../docs/notas/2026-12-14.md#34-servidor-web-con-nginx) | Desde Kali (`10.0.2.15`) corre otra vez `curl http://10.0.2.4`, y en srv-ubuntu `sudo tail -3 /var/log/nginx/access.log`: debe salir `10.0.2.15`. Si sale, pega esa salida en la nota; si no, revisa `ip a` en las dos VM y anota cuál es cuál. **Revisión 18 dic:** no estaba hecha: la captura sigue mostrando `10.0.2.4`. Vuelve a Pendiente y el aviso está otra vez en la nota. | Pendiente |
| 2026-12-17 | <a id="c50"></a>**C50** Reglas de ufw con la IP equivocada: la regla "SSH solo desde Kali" usa `10.0.2.4`, que es srv-ubuntu (lo confirma el `ssh-copy-id` de la nota), y el primer `nmap` se hizo contra `10.0.2.15`, que es Kali. **Revisión 17 dic:** Kali igual entró por SSH en la sección 3.3, así que las reglas debieron cambiar después de la captura | [nota 15 dic §3.1](../docs/notas/2026-12-15.md#31-firewall-ufw) | En srv-ubuntu: `sudo ufw status numbered`. Si la regla de SSH sigue con `10.0.2.4`, bórrala (`sudo ufw delete N`, de la más alta a la más baja) y créala con la IP de Kali: `sudo ufw allow from 10.0.2.15 to any port 22 proto tcp comment 'SSH solo desde Kali'`. Pega la salida en la nota. Para el "antes", desde Kali con `sudo ufw disable` en srv-ubuntu: `nmap -sV -p 22,80,8080 10.0.2.4`, y luego `sudo ufw enable`. **Revisión 18 dic:** en la nota ya se cambió el comando a `from 10.0.2.15` y el comentario del primer `nmap` a `10.0.2.4`, pero falta la prueba: pega como **texto** la salida de `sudo ufw status numbered` (deben quedar solo `22/tcp ALLOW IN 10.0.2.15` y `80/tcp`, más su `v6`). Esa salida reemplaza a la captura `2026-12-15-ufw-status.png` o va debajo de ella. Cierra C50 y C53 a la vez. | Pendiente |
| 2026-12-17 | <a id="c53"></a>**C53** Borrar la regla `[ 1] Anywhere ALLOW IN 10.0.2.4`: abre todos los puertos a esa IP y deja sin efecto la de "SSH solo desde Kali" | [nota 15 dic §3.1](../docs/notas/2026-12-15.md#31-firewall-ufw); `evidencias/2026-12-15-ufw-status.png` | En srv-ubuntu: `sudo ufw status numbered`, `sudo ufw delete 1` (confirma con `y`) y otra vez `sudo ufw status numbered`. Deben quedar solo 22/tcp desde Kali y 80/tcp. Reemplaza la captura con el mismo nombre y borra la corrección y el aviso. **Revisión 18 dic:** se cierra junto con [C50](#c50): si en `sudo ufw status numbered` aparece algo con `10.0.2.4`, `sudo ufw delete N` de la más alta a la más baja. | Pendiente |
| 2026-12-17 | <a id="c54"></a>**C54** Qué cambiaste en `sshd_config` y salida del `grep -r` | [nota 15 dic §3.4](../docs/notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña) | En srv-ubuntu: `sudo grep -n "PasswordAuthentication" /etc/ssh/sshd_config` y `sudo grep -r "PasswordAuthentication" /etc/ssh/sshd_config.d/`. Pega las dos salidas en la nota (debe verse `PasswordAuthentication no` sin `#` delante, y ningún archivo de `sshd_config.d` con `yes`). Luego borra el aviso. **Revisión 18 dic:** mejor que el `grep`: `sudo sshd -T \| grep -i -E "passwordauthentication\|pubkeyauthentication"` muestra la configuración **efectiva**, incluida la de `sshd_config.d/` (en Ubuntu la instalación suele dejar ahí un archivo con `PasswordAuthentication yes` que gana sobre `sshd_config`). Debe decir `passwordauthentication no`. Ojo: `auth.log` registra `Accepted password ... from 10.0.2.15` el 17 dic a las 05:08, 05:09 y 05:33 UTC, después de las llaves (01:28 UTC). Si `sshd -T` dice `yes`, escríbelo tal cual en la nota y en el entregable, con el motivo (por ejemplo, que restauraste la snapshot); lo que no vale es que la nota afirme algo que los registros contradicen. | Pendiente |
| 2026-12-18 | <a id="c55"></a>**C55** Volver a copiar dos salidas cortadas: la última línea de `grep "Failed password"` (termina en `COMM`) y la de `grep "invalid user"` (termina en `05:32:16.16749`) | [nota 16 dic §3.1](../docs/notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog) | En srv-ubuntu: `sudo grep "Failed password" /var/log/auth.log` y `sudo grep "invalid user" /var/log/auth.log`. Copia las líneas completas que corresponden a esas horas (o, si ya no están, deja las salidas como están y borra solo el aviso). Luego borra el aviso. | Pendiente |
| 2026-12-18 | <a id="c57"></a>**C57** Snapshot de srv-ubuntu en el estado endurecido, antes de restaurar nada para el escenario 1 | [`lab/snapshots.md`](../lab/snapshots.md) | En VirtualBox, con srv-ubuntu apagada o encendida: Instantáneas → Tomar, con el nombre `ssh-endurecido-ufw`. Añade la fila en `lab/snapshots.md` (fecha, VM, nombre, motivo: "SSH solo con llave y ufw activo"). Así puedes volver a este estado después del escenario de fuerza bruta. | Pendiente |
| 2026-12-18 | <a id="c58"></a>**C58** Comprobar los relojes de las dos VM: `ls -l ~/.ssh/` dice que `id_ed25519` es del 17 dic a las 21:08 (hora de Kali), pero `auth.log` ya aceptó esa llave el 17 dic a las 01:28 UTC (16 dic, 20:28 en Colombia) | [nota 15 dic §3.3](../docs/notas/2026-12-15.md#33-llaves-ssh) | En Kali y en srv-ubuntu: `timedatectl`. Pega las dos salidas en la nota. Si las horas no cuadran (o `System clock synchronized: no`), dilo: sin relojes iguales no se pueden correlacionar los registros de Kali con los del servidor (reto del 16 dic). | Pendiente |
| 2026-12-21 | <a id="c61"></a>**C61** Fecha de descarga de la ISO de Ubuntu y verificación GPG propia | [`docs/vms.md`](../docs/vms.md#ubuntu-server-srv-ubuntu) | Fecha: en PowerShell, en la carpeta de la ISO, `(Get-Item .\ubuntu-26.04.1-live-server-amd64.iso).CreationTime`, y escríbela en las dos tablas (hoy `____`). GPG: la firma ya la comprobó Claude el 21 dic; para tu evidencia, corre en Kali los pasos 1 a 4 de [Verificación de la firma GPG](../docs/vms.md#verificación-de-la-firma-gpg-1) (y el 5 si copias la ISO a Kali) y guarda la salida en `docs/notas/evidencias/AAAA-MM-DD-gpg-verify-ubuntu.txt`. **Revisión 21 dic:** la fecha ya está en las dos tablas (14/12/2026). Falta solo la verificación GPG propia; los pasos que había en `vms.md` se quitaron el 21 dic, ahora están en la [guía §15](../docs/guia-comandos.md#15-verificar-descargas-gpg). | Pendiente |

## 2. Evidencias por subir

Todas van en [`docs/notas/evidencias/`](../docs/notas/evidencias/README.md). Antes de subir una captura, tapa el usuario de Windows, IP públicas y la IP del DNS de tu proveedor.

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c09"></a>**C09** Subir la salida de la verificación GPG | `docs/notas/evidencias/2026-12-07-gpg-verify-kali.txt`; luego nota 2 dic, `vms.md` y `evidencias/README.md` | En Kali, en la carpeta donde está `SHA256SUMS`, corre el comando de una línea de [`evidencias/README.md`](../docs/notas/evidencias/README.md#verificación-de-la-imagen-de-kali) que guarda todo en el `.txt`. Súbelo y cambia "pendiente" por el enlace. **Revisión 13 dic:** `evidencias/2026-12-02-GPG.md` es solo una imagen `user-attachments`. Para GPG vale más el texto que la imagen (se puede buscar y comparar): guarda la salida que pegaste como `.txt` con este nombre. | Pendiente el `.txt` (2026-12-14: la captura ya está en el repo como `2026-12-07-gpg-verify-kali.png` y se borró el `.md`) |

## 3. Notas: lo que tienes que escribir tú

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c14"></a>**C14** "Qué entendí" con tus palabras en VLAN, NAT y firewall | [nota 11 dic §4](../docs/notas/2026-12-11.md#4-qué-entendí-y-qué-me-falta) | Las tres definiciones parecen copiadas de las fuentes. Reescríbelas como las explicarías tú, en una o dos frases cada una. | Pendiente |
| 2026-12-13 | <a id="c15"></a>**C15** Añadir práctica de TTL y NAT (la nota no tiene sección de práctica) | [nota 11 dic](../docs/notas/2026-12-11.md) | Corre `ping -c 4 kali.org` en Kali y `ping kali.org` en PowerShell, compara el TTL y explica la diferencia. Usa la captura del 10 dic (todo sale de `10.0.2.15`) como ejemplo de NAT. Formato: comando, salida, interpretación. | Pendiente |
| 2026-12-13 | <a id="c16"></a>**C16** Citar la fuente de la tabla de reglas del firewall | [nota 11 dic §5](../docs/notas/2026-12-11.md#5-fuentes-consultadas) | Si las reglas salieron de una conversación con Claude, cítala como en la [nota del 9 dic](../docs/notas/2026-12-09.md#6-fuentes-consultadas). Si son tuyas, borra el aviso "Pendiente de Diego (fuente de las reglas)". | Pendiente |
| 2026-12-13 | <a id="c27"></a>**C27** Quitar o llenar la columna "Correcto" de la tabla 2.1 (las celdas están vacías) | [nota 9 dic §2.1](../docs/notas/2026-12-09.md#21-vlsm-repartir-19216850024) | Si quieres la columna, marca cada fila (✓ o la corrección); si no, bórrala de la cabecera, del separador y de cada fila. | Pendiente |
| 2026-12-13 | <a id="c31"></a>**C31** Escribir las interpretaciones de la práctica de Nmap: 3.1 y 3.2 dicen "Por llenar"; 3.3 (Wireshark) y 3.4 (`filtered`) no tienen | [nota 12 dic §3](../docs/notas/2026-12-12.md#3-práctica) | Con tus palabras. Lo que deberías poder explicar: 3.3, con `-sT` se ve SYN, SYN/ACK, ACK y luego un RST/ACK de Nmap; con `-sS`, SYN, SYN/ACK y un RST sin ACK previo ("medio abierto"); los cerrados contestan RST/ACK directamente. 3.4, con `DROP` no llega respuesta, Nmap reintenta y espera (2.05 s frente a 0.05 s), por eso dice `filtered`. | Hecha (2026-12-21) |
| 2026-12-13 | <a id="c35"></a>**C35** Detalles de 3.1: bloque de salida del `http.server` vacío y `sudo systemctl start ssh #` con un `#` suelto | [nota 12 dic §3.1](../docs/notas/2026-12-12.md#3-práctica) | Pega la salida (empieza por `Serving HTTP on 0.0.0.0 port 8080 ...`) y borra el `#`. Claude puede aplicarla si se lo pides. | Pendiente la salida (2026-12-14: se borró el `#`; el bloque vacío quedó como "_Por llenar: salida del servidor._". **Revisión 21 dic:** en el bloque estaba repetido el comando, no la salida; el aviso está otra vez en la nota) |
| 2026-12-13 | <a id="c37"></a>**C37** Reto de hoy comprobable (hoy es un objetivo) | [nota 12 dic §4](../docs/notas/2026-12-12.md#4-reto-de-hoy) | Propuesta: "Predecir antes de correrlo qué estado dará cada puerto en `nmap -p 22,80,8080 127.0.0.1` y comprobarlo; repetir con `iptables -j REJECT` en vez de `DROP` y explicar la diferencia". **Revisión 21 dic:** se quitó el aviso, pero el reto sigue siendo un objetivo; el aviso está otra vez en la nota. | Pendiente |
| 2026-12-13 | <a id="c38"></a>**C38** "Qué entendí" con tus palabras en Nmap (solo está la definición de Nmap) | [nota 12 dic §5](../docs/notas/2026-12-12.md#5-qué-entendí-y-qué-me-falta) | 2 frases por concepto sobre lo que viste, no sobre la fuente: open, closed y filtered; `-sS` frente a `-sT`. | Hecha (2026-12-21) |
| 2026-12-16 | <a id="c43"></a>**C43** Interpretación de 3.1 (dice "Por llenar") | [nota 14 dic §3.1](../docs/notas/2026-12-14.md#31-configuración-del-servidor) | Con tus palabras, qué te dijeron `hostnamectl`, `ip a` y `systemctl status ssh` (nombre del equipo, IP de `enp0s3`, si SSH estaba corriendo). **Revisión 18 dic:** no estaba hecha: Diego quitó el bloque sin escribir la interpretación (tercera revisión). Vuelve a Pendiente y el aviso está otra vez en la nota. | Pendiente |
| 2026-12-17 | <a id="c52"></a>**C52** Terminar la frase de las llaves SSH ("Funcionan como una cerradura y su llave:" no sigue nada) | [nota 15 dic §2](../docs/notas/2026-12-15.md#2-llaves-ssh) | Con tus palabras, una o dos frases: cuál archivo es la cerradura (la pública, `~/.ssh/id_ed25519.pub`, que se copia al servidor) y cuál la llave (la privada, que se queda en Kali). **Revisión 18 dic:** seguía sin decir cuál es cuál; el aviso está otra vez en la nota. Se añadió la línea en blanco que faltaba antes de `## 3. Práctica`. | Pendiente |
| 2026-12-18 | <a id="c56"></a>**C56** Orden de los dos `nmap` de 3.1: el "antes de ufw" es de las 22:50 y el "ya con ufw activo" de las 22:31 | [nota 15 dic §3.1](../docs/notas/2026-12-15.md#31-firewall-ufw) | Si los hiciste con `sudo ufw disable` → escaneo → `sudo ufw enable`, escríbelo en una línea en lugar del aviso. Si no, vuelve a correr el "antes" así y pega la salida nueva. | Pendiente |
| 2026-12-18 | <a id="c59"></a>**C59** Reto del 16 dic comprobable (hoy es genérico) | [nota 16 dic §4](../docs/notas/2026-12-16.md#4-reto-de-hoy) | Escribe qué correlacionaste en concreto. Ejemplo: la sesión 20, abierta desde Kali (`10.0.2.15`, puerto 32940) a las 05:09 UTC y cerrada a las 05:33:16, y los intentos fallidos lanzados dentro de ella, que salen `from 10.0.2.4`. | Pendiente |
| 2026-12-20 | <a id="c60"></a>**C60** Falta "Qué entendí" en la nota 18 dic | [nota 18 dic §3](../docs/notas/2026-12-18.md#3-qué-entendí-y-qué-me-falta) | Escribe con tus palabras qué te dejó la recapitulación (por ejemplo, qué comandos son del atacante y cuáles del defensor, o cuál te costó más) y borra el aviso. | Pendiente |

## 4. Decisiones pendientes

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c18"></a>**C18** 4 decisiones del firewall: anti-lockout, regla 7 para Nmap, escenario FTP y salida de Ubuntu | [nota 11 dic §2.3](../docs/notas/2026-12-11.md#23-decisiones-pendientes-de-diego) | Escribe en la nota tu respuesta a cada punto: (1) **Anti-lockout:** ¿la gestión (em4) se asigna como LAN, o dejas la LAN en otra interfaz y desactivas la anti-lockout en *System → Advanced → Admin Access* después de crear la regla 2? (2) **Nmap (9 ene):** sin la regla 7, Kali solo llega a 22, 80 y 21 y el resto sale `filtered`; ¿usas la regla 7 solo durante el escaneo o escaneas con esa limitación y lo anotas? (3) **Escenario FTP (15 ene):** permitir solo el 21 no basta (el modo pasivo abre el canal de datos en un puerto alto; la puerta trasera de vsftpd 2.3.4 escucha en el 6200; un payload *reverse* lo bloquea la regla 15); decide el escenario y apúntalo en `escenarios/02-ftp-maquina-vulnerable/`. (4) **Salida de Ubuntu (regla 13):** está activa siempre y la de Kali es temporal; ¿la haces temporal o explicas por qué Ubuntu la necesita? **14 dic:** las preguntas estaban en la nota como bloque "Complemento" y se pasaron aquí al quitar los complementos. Hay que decidirlas antes del 4 ene. **Revisión 13 dic (anti-lockout):** la regla 1 automática ya abre 443, 80 y 22 a toda la red MGMT, por encima de la regla 2 (solo tu PC y solo 443), que queda redundante. No es grave (en MGMT solo están tu PC y el firewall), pero si quieres que mande la regla 2, desactiva la anti-lockout después de crearla. | Pendiente |
| 2026-12-13 | <a id="c19"></a>**C19** Cómo darle a Kali la IP fija 10.10.10.10 | [`docs/vms.md`](../docs/vms.md#antes-de-pasar-kali-a-la-red-interna-9-ene) | Elige `nmcli` dentro de Kali o reserva DHCP (*static mapping*) en pfSense y anótalo en esa fila. **Revisión 21 dic:** en `vms.md` la fila dice "Se decide administrar el firewall desde una red aparte", que responde a la red de gestión del firewall, no a cómo Kali tendrá la IP 10.10.10.10. Falta elegir `nmcli` o *static mapping* y escribirlo en esa fila. | Pendiente |
| 2026-12-13 | <a id="c41"></a>**C41** Permitir NTP en las reglas del firewall (las reglas 9 y 13 solo dejan salir 80 y 443; si la hora se desfasa, `apt` falla con "Release file … is not valid yet") | [nota 11 dic §2.1](../docs/notas/2026-12-11.md#21-reglas-del-firewall) | Decide si lo añades: "UDP 123 → dirección de la interfaz" junto a la del DNS (reglas 8 y 12), y en pfSense activar Services → NTP en esas interfaces. Si lo apruebas, Claude puede añadir las filas a la tabla. | Pendiente |

## 5. Fuera del repositorio

| Fecha | Corrección | Dónde | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c20"></a>**C20** Usar el correo privado de GitHub en los commits | GitHub → Settings → Emails; Git en Windows y en Kali | Activa "Keep my email addresses private" y copia el correo `...@users.noreply.github.com`. En cada equipo: `git config --global user.name "Diego David"` y `git config --global user.email "<ese correo noreply>"`. | Pendiente |
| 2026-12-13 | <a id="c21"></a>**C21** Borrar las ramas viejas de los PR ya fusionados | GitHub → Def-Attk → Branches | Borra las ramas `claude/...` cuyo PR ya está fusionado (botón de papelera). Opcional: Settings → General → activar "Automatically delete head branches". | Pendiente |

## Historial: resueltas

Códigos ya aplicados y quitados de las tablas. No se reutilizan.

| Código | Hecha |
|---|---|
| <a id="c01"></a>C01 | 2026-12-13 |
| <a id="c05"></a>C05 | 2026-12-13 |
| <a id="c08"></a>C08 | 2026-12-14 |
| <a id="c10"></a>C10 | 2026-12-14 |
| <a id="c11"></a>C11 | 2026-12-19 |
| <a id="c12"></a>C12 | 2026-12-19 |
| <a id="c13"></a>C13 | 2026-12-13 |
| <a id="c17"></a>C17 | 2026-12-13 |
| <a id="c24"></a>C24 | 2026-12-14 |
| <a id="c25"></a>C25 | 2026-12-14 |
| <a id="c26"></a>C26 | 2026-12-14 |
| <a id="c28"></a>C28 | 2026-12-14 |
| <a id="c29"></a>C29 | 2026-12-19 |
| <a id="c30"></a>C30 | 2026-12-14 |
| <a id="c32"></a>C32 | 2026-12-14 |
| <a id="c33"></a>C33 | 2026-12-14 |
| <a id="c34"></a>C34 | 2026-12-14 |
| <a id="c36"></a>C36 | 2026-12-14 |
| <a id="c39"></a>C39 | 2026-12-14 |
| <a id="c40"></a>C40 | 2026-12-14 |
| <a id="c42"></a>C42 | 2026-12-16 |
| <a id="c45"></a>C45 | 2026-12-16 |
| <a id="c46"></a>C46 | 2026-12-16 |
| <a id="c47"></a>C47 | 2026-12-16 |
| <a id="c48"></a>C48 | 2026-12-16 |
| <a id="c51"></a>C51 | 2026-12-19 |
