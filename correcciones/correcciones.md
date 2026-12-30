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
| 2026-12-16 | <a id="c49"></a>**C49** Confirmar desde qué máquina corriste `curl` y `nmap` (el `access.log` los muestra desde `10.0.2.4`, la IP del servidor) | [nota 14 dic §3.4](../docs/notas/2026-12-14.md#34-servidor-web-con-nginx) | Desde Kali (`10.0.2.15`) corre otra vez `curl http://10.0.2.4`, y en srv-ubuntu `sudo tail -3 /var/log/nginx/access.log`: debe salir `10.0.2.15`. Si sale, pega esa salida en la nota; si no, revisa `ip a` en las dos VM y anota cuál es cuál. **Revisión 18 dic:** no estaba hecha: la captura sigue mostrando `10.0.2.4`. Vuelve a Pendiente y el aviso está otra vez en la nota. **Revisión 21 dic:** la nota dice que Kali tenía `10.0.2.4` y que desde ahí corrió el `curl` y el `nmap`. La captura de `ip a` apoya el cambio de IP (srv-ubuntu tenía `10.0.2.15`), pero la salida del `nmap` pegada en 3.4 parece hecha en srv-ubuntu: es Nmap 7.98 con hora `+0000`, y en Kali es 7.99 con hora `-0500` (notas 12 y 15 dic); además escanea `10.0.2.4` y encuentra ahí el nginx de Ubuntu, así que a esa hora (01:13 UTC) `10.0.2.4` era srv-ubuntu, no Kali. Repite el `curl` desde Kali y pega la línea nueva del `access.log`, o corrige la explicación. | Pendiente |
| 2026-12-17 | <a id="c50"></a>**C50** Reglas de ufw con la IP equivocada: la regla "SSH solo desde Kali" usa `10.0.2.4`, que es srv-ubuntu (lo confirma el `ssh-copy-id` de la nota), y el primer `nmap` se hizo contra `10.0.2.15`, que es Kali. **Revisión 17 dic:** Kali igual entró por SSH en la sección 3.3, así que las reglas debieron cambiar después de la captura | [nota 15 dic §3.1](../docs/notas/2026-12-15.md#31-firewall-ufw) | En srv-ubuntu: `sudo ufw status numbered`. Si la regla de SSH sigue con `10.0.2.4`, bórrala (`sudo ufw delete N`, de la más alta a la más baja) y créala con la IP de Kali: `sudo ufw allow from 10.0.2.15 to any port 22 proto tcp comment 'SSH solo desde Kali'`. Pega la salida en la nota. Para el "antes", desde Kali con `sudo ufw disable` en srv-ubuntu: `nmap -sV -p 22,80,8080 10.0.2.4`, y luego `sudo ufw enable`. **Revisión 18 dic:** en la nota ya se cambió el comando a `from 10.0.2.15` y el comentario del primer `nmap` a `10.0.2.4`, pero falta la prueba: pega como **texto** la salida de `sudo ufw status numbered` (deben quedar solo `22/tcp ALLOW IN 10.0.2.15` y `80/tcp`, más su `v6`). Esa salida reemplaza a la captura `2026-12-15-ufw-status.png` o va debajo de ella. Cierra C50 y C53 a la vez. **Revisión 21 dic:** la nota tiene una captura nueva pegada en GitHub, que Claude no puede abrir desde la nube. Falta la salida como texto para confirmar las reglas. **Revisión 22 dic:** la [nota 19 dic §5](../docs/notas/2026-12-19.md#5-cierre-de-la-etapa-1) dice que `ufw status` mostraba `22/tcp (v6) ALLOW Anywhere (v6)`, pero la captura del repo solo tiene `80/tcp (v6)`. La misma salida como texto lo aclara: si sale `22/tcp (v6)`, bórrala con `sudo ufw delete N`; si no, corrige ese hallazgo. | Pendiente |
| 2026-12-17 | <a id="c53"></a>**C53** Borrar la regla `[ 1] Anywhere ALLOW IN 10.0.2.4`: abre todos los puertos a esa IP y deja sin efecto la de "SSH solo desde Kali" | [nota 15 dic §3.1](../docs/notas/2026-12-15.md#31-firewall-ufw); `evidencias/2026-12-15-ufw-status.png` | En srv-ubuntu: `sudo ufw status numbered`, `sudo ufw delete 1` (confirma con `y`) y otra vez `sudo ufw status numbered`. Deben quedar solo 22/tcp desde Kali y 80/tcp. Reemplaza la captura con el mismo nombre y borra la corrección y el aviso. **Revisión 18 dic:** se cierra junto con [C50](#c50): si en `sudo ufw status numbered` aparece algo con `10.0.2.4`, `sudo ufw delete N` de la más alta a la más baja. **Revisión 21 dic:** igual que [C50](#c50): falta la salida como texto. | Pendiente |
| 2026-12-18 | <a id="c55"></a>**C55** Volver a copiar dos salidas cortadas: la última línea de `grep "Failed password"` (termina en `COMM`) y la de `grep "invalid user"` (termina en `05:32:16.16749`) | [nota 16 dic §3.1](../docs/notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog) | En srv-ubuntu: `sudo grep "Failed password" /var/log/auth.log` y `sudo grep "invalid user" /var/log/auth.log`. Copia las líneas completas que corresponden a esas horas (o, si ya no están, deja las salidas como están y borra solo el aviso). Luego borra el aviso. | Pendiente |
| 2026-12-18 | <a id="c57"></a>**C57** Snapshot de srv-ubuntu en el estado endurecido, antes de restaurar nada para el escenario 1 | [`lab/snapshots.md`](../lab/snapshots.md) | En VirtualBox, con srv-ubuntu apagada o encendida: Instantáneas → Tomar, con el nombre `ssh-endurecido-ufw`. Añade la fila en `lab/snapshots.md` (fecha, VM, nombre, motivo: "SSH solo con llave y ufw activo"). Así puedes volver a este estado después del escenario de fuerza bruta. | Pendiente |
| 2026-12-21 | <a id="c61"></a>**C61** Fecha de descarga de la ISO de Ubuntu y verificación GPG propia | [`docs/vms.md`](../docs/vms.md#ubuntu-server-srv-ubuntu) | Fecha: en PowerShell, en la carpeta de la ISO, `(Get-Item .\ubuntu-26.04.1-live-server-amd64.iso).CreationTime`, y escríbela en las dos tablas (hoy `____`). GPG: la firma ya la comprobó Claude el 21 dic; para tu evidencia, corre en Kali los pasos 1 a 4 de [Verificación de la firma GPG](../docs/vms.md#verificación-de-la-firma-gpg-1) (y el 5 si copias la ISO a Kali) y guarda la salida en `docs/notas/evidencias/AAAA-MM-DD-gpg-verify-ubuntu.txt`. **Revisión 21 dic:** la fecha ya está en las dos tablas (14/12/2026). Falta solo la verificación GPG propia; los pasos que había en `vms.md` se quitaron el 21 dic, ahora están en la [guía §15](../docs/guia-comandos.md#15-verificar-descargas-gpg). | Pendiente |
| 2026-12-22 | <a id="c62"></a>**C62** Descargar la imagen correcta de OPNsense: el hash calculado (`d975ed87…`) es el oficial de `OPNsense-26.7-vga-amd64.img.bz2` (para USB), no el de `OPNsense-26.7-dvd-amd64.iso.bz2` (la ISO para VirtualBox) | [nota 19 dic §4](../docs/notas/2026-12-19.md#4-descargas-para-enero); [`docs/vms.md`](../docs/vms.md#demás-vms-del-laboratorio); [entregable](../etapa1-redes-linux/entregable.md#isos-descargadas) | En https://opnsense.org/download/ elige arquitectura `amd64` y tipo de imagen `dvd`. En PowerShell, en la carpeta de la descarga: `Get-FileHash .\OPNsense-26.7-dvd-amd64.iso.bz2 -Algorithm SHA256`. Debe dar `95cafedda6d5b22ce832e249dc2309110fbee19f813ad78cf28bb3d387186bfb`. Escribe en la nota la fecha y el hash **calculado** (el oficial no se toca), cambia "No" por "Sí" y borra el aviso. Hazlo antes del 4 ene. | Pendiente |
| 2026-12-22 | <a id="c63"></a>**C63** Buscar contraseñas en el repositorio (la revisión solo buscó llaves privadas y capturas) | [nota 19 dic §2.1](../docs/notas/2026-12-19.md#21-comandos-de-búsqueda) | En la carpeta del repo, en Kali: `grep -rniE "changeme\|passw(or)?d *[:=]" --exclude-dir=.git .`. Pega la salida y di qué encontraste. `changeme` aparece en varios documentos: es la contraseña por defecto de VirtualBox, así que basta con confirmar que ya no la usa ninguna VM. | Pendiente |
| 2026-12-27 | <a id="c66"></a>**C66** `resumen_escaneo.py` no se ejecuta y falta su salida en la nota 22 dic (la pegada era la de `servicios.py`) | [`scripts/resumen_escaneo.py`](../scripts/resumen_escaneo.py); [nota 22 dic §3](../docs/notas/2026-12-22.md#3-reto-resumen-de-un-escaneo) | En el script, línea 4: cambia `resultado.items()` por `resultados.items()`. Línea 8: cambia `resultados resultados.items()` por `resultados.items()`. En Kali, en la carpeta del repo: `python3 scripts/resumen_escaneo.py`. Debe mostrar los puertos abiertos 22 y 80, y el resumen `open: 2`, `filtered: 1`, `closed: 1`. Pega la salida en §3.2, borra los dos avisos y sube el script. | Hecha (2026-12-27) |
| 2026-12-28 | <a id="c67"></a>**C67** Subir `probar_puerto.py`: la nota lo enlaza, pero no está en el repositorio. **Revisión 29 dic:** `banner.py` ya está; `probar_puertos.py` (en plural) también, pero contiene el código del reto (§4) | [nota 26 dic §2](../docs/notas/2026-12-26.md#2-probar-un-puerto) | En Kali, en la carpeta del repo: `git pull`, copia el archivo a `scripts/` si está en otra carpeta y luego `git add scripts/probar_puerto.py`, `git commit -m "Script 26 dic: probar_puerto"` y `git push`. Después borra el aviso de la nota. Claude añade su fila a `scripts/README.md` cuando esté. | Pendiente |
| 2026-12-29 | <a id="c68"></a>**C68** Subir el código del escáner v1: `escaner_puertos.py` solo tiene la plantilla con los `TODO` | [`scripts/escaner_puertos.py`](../scripts/escaner_puertos.py); [nota 28 dic §1](../docs/notas/2026-12-28.md#1-del-reto-al-escáner) | En Kali, en la carpeta del repo: guarda tu código en `scripts/escaner_puertos.py` y luego `git add scripts/escaner_puertos.py`, `git commit -m "Script 28 dic: escáner de puertos v1"`, `git pull` y `git push`. Después borra el aviso de la nota. | Hecha (2026-12-29) |
| 2026-12-29 | <a id="c69"></a>**C69** Falta el comando de Nmap que se comparó con el escáner | [nota 28 dic §3](../docs/notas/2026-12-28.md#3-comparación-con-nmap) | En Kali: `history \| grep nmap`. Pega el comando en un bloque `bash` encima de la salida, con su comentario al lado, y borra el aviso. | Pendiente |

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
| 2026-12-13 | <a id="c35"></a>**C35** Detalles de 3.1: bloque de salida del `http.server` vacío y `sudo systemctl start ssh #` con un `#` suelto | [nota 12 dic §3.1](../docs/notas/2026-12-12.md#3-práctica) | Pega la salida (empieza por `Serving HTTP on 0.0.0.0 port 8080 ...`) y borra el `#`. Claude puede aplicarla si se lo pides. | Pendiente la salida (2026-12-14: se borró el `#`; el bloque vacío quedó como "_Por llenar: salida del servidor._". **Revisión 21 dic:** en el bloque estaba repetido el comando, no la salida; el aviso está otra vez en la nota) |
| 2026-12-13 | <a id="c37"></a>**C37** Reto de hoy comprobable (hoy es un objetivo) | [nota 12 dic §4](../docs/notas/2026-12-12.md#4-reto-de-hoy) | Propuesta: "Predecir antes de correrlo qué estado dará cada puerto en `nmap -p 22,80,8080 127.0.0.1` y comprobarlo; repetir con `iptables -j REJECT` en vez de `DROP` y explicar la diferencia". **Revisión 21 dic:** se quitó el aviso, pero el reto sigue siendo un objetivo; el aviso está otra vez en la nota. | Pendiente |
| 2026-12-18 | <a id="c59"></a>**C59** Reto del 16 dic comprobable (hoy es genérico) | [nota 16 dic §4](../docs/notas/2026-12-16.md#4-reto-de-hoy) | Escribe qué correlacionaste en concreto. Ejemplo: la sesión 20, abierta desde Kali (`10.0.2.15`, puerto 32940) a las 05:09 UTC y cerrada a las 05:33:16, y los intentos fallidos lanzados dentro de ella, que salen `from 10.0.2.4`. | Pendiente |
| 2026-12-20 | <a id="c60"></a>**C60** Falta "Qué entendí" en la nota 18 dic | [nota 18 dic §3](../docs/notas/2026-12-18.md#3-qué-entendí-y-qué-me-falta) | Escribe con tus palabras qué te dejó la recapitulación (por ejemplo, qué comandos son del atacante y cuáles del defensor, o cuál te costó más) y borra el aviso. | Pendiente |
| 2026-12-23 | <a id="c64"></a>**C64** Falta la fecha de realización de la nota 21 dic | [nota 21 dic](../docs/notas/2026-12-21.md) | Escribe la fecha real en que hiciste la sesión en la fila "Fecha de Realizacion" (los scripts se subieron el 23/12/2026 a las 00:58, hora de Colombia) y borra el aviso. | Pendiente |
| 2026-12-23 | <a id="c65"></a>**C65** Falta "Qué entendí" en las secciones 2 y 3 de la nota 21 dic (siguen las preguntas de la plantilla) | [nota 21 dic §2](../docs/notas/2026-12-21.md#2-variables-y-tipos) y [§3](../docs/notas/2026-12-21.md#3-condicionales) | Responde cada viñeta con tus palabras, en una o dos frases, y borra los dos avisos. Para la de la indentación, quita los espacios de un `print` en `clasificar_puerto.py`, corre el script y mira el error. | Pendiente |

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
| <a id="c02"></a>C02 | 2026-12-21 |
| <a id="c03"></a>C03 | 2026-12-21 |
| <a id="c04"></a>C04 | 2026-12-21 |
| <a id="c05"></a>C05 | 2026-12-13 |
| <a id="c06"></a>C06 | 2026-12-21 |
| <a id="c07"></a>C07 | 2026-12-21 |
| <a id="c08"></a>C08 | 2026-12-14 |
| <a id="c10"></a>C10 | 2026-12-14 |
| <a id="c11"></a>C11 | 2026-12-19 |
| <a id="c12"></a>C12 | 2026-12-19 |
| <a id="c13"></a>C13 | 2026-12-13 |
| <a id="c17"></a>C17 | 2026-12-13 |
| <a id="c22"></a>C22 | 2026-12-21 |
| <a id="c23"></a>C23 | 2026-12-21 |
| <a id="c24"></a>C24 | 2026-12-14 |
| <a id="c25"></a>C25 | 2026-12-14 |
| <a id="c26"></a>C26 | 2026-12-14 |
| <a id="c28"></a>C28 | 2026-12-14 |
| <a id="c29"></a>C29 | 2026-12-19 |
| <a id="c30"></a>C30 | 2026-12-14 |
| <a id="c31"></a>C31 | 2026-12-21 |
| <a id="c32"></a>C32 | 2026-12-14 |
| <a id="c33"></a>C33 | 2026-12-14 |
| <a id="c34"></a>C34 | 2026-12-14 |
| <a id="c36"></a>C36 | 2026-12-14 |
| <a id="c38"></a>C38 | 2026-12-21 |
| <a id="c39"></a>C39 | 2026-12-14 |
| <a id="c40"></a>C40 | 2026-12-14 |
| <a id="c42"></a>C42 | 2026-12-16 |
| <a id="c43"></a>C43 | 2026-12-21 |
| <a id="c44"></a>C44 | 2026-12-21 |
| <a id="c45"></a>C45 | 2026-12-16 |
| <a id="c46"></a>C46 | 2026-12-16 |
| <a id="c47"></a>C47 | 2026-12-16 |
| <a id="c48"></a>C48 | 2026-12-16 |
| <a id="c51"></a>C51 | 2026-12-19 |
| <a id="c52"></a>C52 | 2026-12-21 |
| <a id="c54"></a>C54 | 2026-12-21 |
| <a id="c56"></a>C56 | 2026-12-21 |
| <a id="c58"></a>C58 | 2026-12-21 |
