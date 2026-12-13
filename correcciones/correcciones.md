# Correcciones pendientes

Correcciones que Claude no puede aplicar por su cuenta, porque necesitan algo que solo está en tu PC, en tus VM o en tu cabeza: correr un comando, subir una captura, decidir algo o escribirlo con tus palabras. Cada fila dice en qué archivo va y cómo aplicarla.

Cuando apliques una, cambia su **Estado** a `Hecha (AAAA-MM-DD)` en vez de borrarla, para que quede el registro. Las correcciones nuevas se añaden al final de la tabla con la fecha en que se detectaron.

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
3. Cambia el **Estado** de su fila a `Hecha (AAAA-MM-DD)`.

Las correcciones de `docs/vms.md`, `docs/direccionamiento.md` y las de fuera del repositorio no llevan resaltado: solo las de las notas diarias.

## Contenido

1. [Comandos en el PC y en las VM](#1-comandos-en-el-pc-y-en-las-vm)
2. [Evidencias por subir](#2-evidencias-por-subir)
3. [Notas: lo que tienes que escribir tú](#3-notas-lo-que-tienes-que-escribir-tú)
4. [Decisiones pendientes](#4-decisiones-pendientes)
5. [Fuera del repositorio](#5-fuera-del-repositorio)

---

## 1. Comandos en el PC y en las VM

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c01"></a>**C01** Confirmar el nombre real de la VM de Kali en VirtualBox (hoy figura `atacante-kali`, pero en el PC se llama `MaquinaVul`) | [`docs/vms.md`](../docs/vms.md#recursos-asignados), [nota 2 dic §3](../docs/notas/2026-12-02.md#3-problemas-y-soluciones) | En PowerShell: `VBoxManage list vms`. Si sigue como `MaquinaVul`, renómbrala con la VM apagada (`VBoxManage modifyvm MaquinaVul --name atacante-kali`) o deja anotado el nombre real. Luego quita la frase "Falta confirmar con `VBoxManage list vms`..." en los dos archivos. | Pendiente |
| 2026-12-13 | <a id="c02"></a>**C02** Confirmar la fecha de descarga del `.7z` de Kali (hoy dice `2026-12-02 *`) | [`docs/vms.md`](../docs/vms.md#kali-linux-imagen-de-vm) | En PowerShell, en la carpeta del archivo: `(Get-Item .\kali-linux-2026.3-virtualbox-amd64.7z).CreationTime`. Escribe la fecha y quita el asterisco y la nota "Sin confirmar". | Pendiente |
| 2026-12-13 | <a id="c03"></a>**C03** Confirmar los vCPU de Kali (hoy dice `2 *`) | [`docs/vms.md`](../docs/vms.md#recursos-asignados) | En Kali: `nproc`. Escribe el número en la columna vCPU y quita el asterisco. | Pendiente |
| 2026-12-13 | <a id="c04"></a>**C04** Anotar el disco de Kali (columna vacía `____`) | [`docs/vms.md`](../docs/vms.md#recursos-asignados) | En VirtualBox: Configuración de la VM → Almacenamiento → disco `.vdi` (tamaño virtual). O en Kali: `lsblk -d -o NAME,SIZE`. Escribe el tamaño en la columna Disco. | Pendiente |
| 2026-12-13 | <a id="c05"></a>**C05** Comparar la huella de la llave de Kali con un servidor de llaves independiente | [nota 2 dic, firma GPG](../docs/notas/2026-12-02.md#firma-gpg-del-archivo-de-hashes) | En Kali: `gpg --keyserver keyserver.ubuntu.com --recv-keys ED65462EC8D5E4C5` y `gpg --fingerprint ED65462EC8D5E4C5`. Si la huella es `827C 8569 F251 8CC6 77FE CA1A ED65 462E C8D5 E4C5`, anótalo y quita el aviso "Pendiente (rigor)". | Hecha (2026-12-13): la nota 2 dic dice que la huella coincide en keyserver.ubuntu.com |
| 2026-12-13 | <a id="c06"></a>**C06** Anotar la red de tu casa para comprobar que no se solapa con el lab | [nota 9 dic §3.1](../docs/notas/2026-12-09.md#31-subredes), [`docs/direccionamiento.md`](../docs/direccionamiento.md) | En PowerShell: `ipconfig`. Copia la red del adaptador Wi-Fi (ej. `192.168.1.0/24`, sin la IP exacta del PC) en lugar de "_Pendiente de Diego: anotar la red de tu casa_" en los dos archivos. Si coincide con `10.10.x.x` o `192.168.56.x`, avisa para cambiar el plan. | Pendiente |
| 2026-12-13 | <a id="c07"></a>**C07** Cambiar la contraseña por defecto de Kali (`kali/kali`) antes de la etapa 3 | [`docs/vms.md`](../docs/vms.md#antes-de-pasar-kali-a-la-red-interna-9-ene) | En Kali: `passwd`. Cambia el estado de esa fila a "Hecho" (no escribas la contraseña en ningún archivo). | Pendiente |

## 2. Evidencias por subir

Todas van en [`docs/notas/evidencias/`](../docs/notas/evidencias/README.md). Antes de subir una captura, tapa el usuario de Windows, IP públicas y la IP del DNS de tu proveedor.

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c08"></a>**C08** Subir la captura del SHA256 del `.7z` | `docs/notas/evidencias/2026-12-02-sha256-kali.png`; luego [nota 2 dic](../docs/notas/2026-12-02.md#2-verificación-de-integridad-sha256), [`vms.md`](../docs/vms.md#resumen-de-la-verificación) y [`evidencias/README.md`](../docs/notas/evidencias/README.md) | Si ya no tienes la captura, corre otra vez `Get-FileHash .\kali-linux-2026.3-virtualbox-amd64.7z -Algorithm SHA256`, captura la pantalla y anota en la nota que se repitió ese día. Súbela con ese nombre y cambia "pendiente" por el enlace en los tres archivos. | Hecha (2026-12-13): subida como [`2026-12-02-SHA256.md`](../docs/notas/evidencias/2026-12-02-SHA256.md) (imagen alojada en GitHub) |
| 2026-12-13 | <a id="c09"></a>**C09** Subir la salida de la verificación GPG | `docs/notas/evidencias/2026-12-07-gpg-verify-kali.txt`; luego nota 2 dic, `vms.md` y `evidencias/README.md` | En Kali, en la carpeta donde está `SHA256SUMS`, corre el comando de una línea de [`evidencias/README.md`](../docs/notas/evidencias/README.md#verificación-de-la-imagen-de-kali) que guarda todo en el `.txt`. Súbelo y cambia "pendiente" por el enlace. | Hecha (2026-12-13): subida como captura en [`2026-12-02-GPG.md`](../docs/notas/evidencias/2026-12-02-GPG.md) (imagen alojada en GitHub) |
| 2026-12-13 | <a id="c10"></a>**C10** Subir las 4 capturas de Wireshark al repo (hoy son enlaces `user-attachments` de GitHub, fuera del repo) | `docs/notas/evidencias/2026-12-10-icmp.png`, `-dns.png`, `-handshake-http.png`, `-tls.png`; luego [nota 10 dic](../docs/notas/2026-12-10.md) y `evidencias/README.md` | Abre la nota del 10 dic en GitHub, clic derecho en cada imagen → Guardar imagen como, con el nombre de la tabla de `evidencias/README.md`. Súbelas y cambia cada `src` de la nota por `evidencias/2026-12-10-....png`. | Pendiente |

## 3. Notas: lo que tienes que escribir tú

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c11"></a>**C11** Duración real del 7 dic | [nota 7 dic](../docs/notas/2026-12-07.md) | En la tabla del encabezado, cambia "Duración real: _Pendiente de Diego._" por la duración y el día en que la hiciste. | Pendiente |
| 2026-12-13 | <a id="c12"></a>**C12** Duración real del 9 dic | [nota 9 dic](../docs/notas/2026-12-09.md) | En la tabla del encabezado, cambia "_Pendiente de confirmar por Diego..._" por la duración y el día en que la hiciste (como en la nota del 10 dic: "≈2 h, hecha el ..."). | Pendiente |
| 2026-12-13 | <a id="c13"></a>**C13** "Qué entendí" con tus palabras en Wireshark | [nota 10 dic §4](../docs/notas/2026-12-10.md#4-qué-entendí-y-qué-me-falta) | Hoy solo está la definición de Wireshark. Añade 2 o 3 líneas tuyas sobre lo que viste: qué distingue el handshake, qué se lee en HTTP y qué no en HTTPS. | Pendiente |
| 2026-12-13 | <a id="c14"></a>**C14** "Qué entendí" con tus palabras en VLAN, NAT y firewall | [nota 11 dic §4](../docs/notas/2026-12-11.md#4-qué-entendí-y-qué-me-falta) | Las tres definiciones parecen copiadas de las fuentes. Reescríbelas como las explicarías tú, en una o dos frases cada una. | Pendiente |
| 2026-12-13 | <a id="c15"></a>**C15** Añadir práctica de TTL y NAT (la nota no tiene sección de práctica) | [nota 11 dic](../docs/notas/2026-12-11.md) | Corre `ping -c 4 kali.org` en Kali y `ping kali.org` en PowerShell, compara el TTL y explica la diferencia. Usa la captura del 10 dic (todo sale de `10.0.2.15`) como ejemplo de NAT. Formato: comando, salida, interpretación. | Pendiente |
| 2026-12-13 | <a id="c16"></a>**C16** Citar la fuente de la tabla de reglas del firewall | [nota 11 dic §5](../docs/notas/2026-12-11.md#5-fuentes-consultadas) | Si las reglas salieron de una conversación con Claude, cítala como en la [nota del 9 dic](../docs/notas/2026-12-09.md#6-fuentes-consultadas). Si son tuyas, borra el aviso "Pendiente de Diego (fuente de las reglas)". | Pendiente |
| 2026-12-13 | <a id="c17"></a>**C17** Hacer la sesión de Nmap I y llenar la nota | [nota 12 dic](../docs/notas/2026-12-12.md) | Solo contra `127.0.0.1` en Kali. Llena duración, objetivo, la tabla de estados (hoy está con tabuladores, no es tabla Markdown), práctica, reto, qué entendí y fuentes. Luego pide "dale formato". | Pendiente |

## 4. Decisiones pendientes

| Fecha | Corrección | Archivo | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c18"></a>**C18** 4 decisiones del firewall: anti-lockout, regla 7 para Nmap, escenario FTP y salida de Ubuntu | [nota 11 dic §2.3](../docs/notas/2026-12-11.md#23-decisiones-pendientes-de-diego) | Lee cada punto, marca la casilla `[x]` y escribe tu respuesta debajo. Hay que decidirlas antes del 4 ene. | Pendiente |
| 2026-12-13 | <a id="c19"></a>**C19** Cómo darle a Kali la IP fija 10.10.10.10 | [`docs/vms.md`](../docs/vms.md#antes-de-pasar-kali-a-la-red-interna-9-ene) | Elige `nmcli` dentro de Kali o reserva DHCP (*static mapping*) en pfSense y anótalo en esa fila. | Pendiente |

## 5. Fuera del repositorio

| Fecha | Corrección | Dónde | Cómo aplicarla | Estado |
|---|---|---|---|---|
| 2026-12-13 | <a id="c20"></a>**C20** Usar el correo privado de GitHub en los commits | GitHub → Settings → Emails; Git en Windows y en Kali | Activa "Keep my email addresses private" y copia el correo `...@users.noreply.github.com`. En cada equipo: `git config --global user.name "Diego David"` y `git config --global user.email "<ese correo noreply>"`. | Pendiente |
| 2026-12-13 | <a id="c21"></a>**C21** Borrar las ramas viejas de los PR ya fusionados | GitHub → Def-Attk → Branches | Borra las ramas `claude/...` cuyo PR ya está fusionado (botón de papelera). Opcional: Settings → General → activar "Automatically delete head branches". | Pendiente |
