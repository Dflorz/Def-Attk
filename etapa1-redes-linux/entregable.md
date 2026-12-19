# Entregable de la etapa 1 · Redes y Linux

Fecha de entrega: 19 dic 2026.

<!-- Armado con los datos de las notas del 2 al 17 dic: cada dato enlaza a la nota de donde sale. Lo que aún depende de una verificación en las VM lleva su código de corrección. -->

## Contenido

1. [Resumen](#resumen)
2. [Qué aprendí](#qué-aprendí)
3. [Diseño del laboratorio v1](#diseño-del-laboratorio-v1)
4. [Diagrama de red](#diagrama-de-red)
5. [Guía de comandos](#guía-de-comandos)
6. [ISOs descargadas](#isos-descargadas)
7. [Pendientes para la etapa 2](#pendientes-para-la-etapa-2)

---

## Resumen

Durante la etapa 1 monté dos VM en VirtualBox 7.2.8, conectadas por la Red NAT temporal `lab-temporal` (`10.0.2.0/24`): Kali (`atacante`, `10.0.2.15`) y Ubuntu Server 26.04.1 (`srv-ubuntu`, `10.0.2.4`). En srv-ubuntu configuré SSH, el servidor web nginx, el firewall ufw (denegar por defecto) y el acceso con llaves SSH ed25519 desde Kali. Desde Kali practiqué el reconocimiento con `nmap` y, en srv-ubuntu, la lectura de registros con `auth.log`, `journalctl`, `ufw.log` y el `access.log` de nginx. Antes, en las notas del 2 al 12 dic, repasé Linux, Bash, redes, subnetting, Wireshark y el diseño del firewall.

## Qué aprendí

- **Un firewall cambia lo que ve un escaneo:** sin ufw, el 8080 de srv-ubuntu sale `closed` (el núcleo responde RST porque nada escucha); con `default deny incoming`, sale `filtered` (ufw descarta el SYN sin responder). El 22 y el 80 siguen `open` porque tienen regla `allow` ([nota 15 dic §3.1](../docs/notas/2026-12-15.md#31-firewall-ufw)).
- **Las llaves SSH sustituyen la contraseña:** al intentar entrar sin la llave (`-o PubkeyAuthentication=no`), el servidor respondió `Permission denied (publickey)` ([nota 15 dic §3.4](../docs/notas/2026-12-15.md#34-desactivar-el-acceso-con-contraseña)).
- **Así se ve en `auth.log` alguien probando usuarios:** `Failed password for invalid user noexiste`: el usuario ni siquiera existe en el servidor ([nota 16 dic §3.1](../docs/notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog)).
- **Contar bien en un registro exige saber quién escribe en él:** `grep -c "Failed password"` dio 10 y no 8, porque `sudo` también anota en `auth.log` cada comando, incluido el propio `grep` ([nota 16 dic §3.1](../docs/notas/2026-12-16.md#31-inicios-de-sesión-sospechosos-con-authlog)).
- **Un escaneo deja rastro en el servidor:** el `nmap -sV` contra el puerto 80 aparece en el `access.log` de nginx como peticiones a `/nmaplowercheck…`, `/sdk` y `/HNAP1` con el agente `Nmap Scripting Engine` ([nota 14 dic §3.4](../docs/notas/2026-12-14.md#34-servidor-web-con-nginx)).

## Diseño del laboratorio v1

**Estado actual (dic 2026), temporal hasta el 4 ene:**

| VM | Rol | Red | IP | Servicios y protección |
|---|---|---|---|---|
| `atacante` | Kali 2026.3, atacante | Red NAT `lab-temporal` (`10.0.2.0/24`, gateway `10.0.2.1`) | `10.0.2.15` (DHCP) | Cliente SSH con llave ed25519 |
| `srv-ubuntu` | Ubuntu Server 26.04.1, servidor a defender | Red NAT `lab-temporal` | `10.0.2.4` (DHCP) | SSH (22) solo desde Kali, nginx (80) para todos, ufw con `default deny incoming` |

- **Reglas de ufw buscadas:** `22/tcp ALLOW IN 10.0.2.15` y `80/tcp ALLOW IN Anywhere`; el resto entra bloqueado y queda en `ufw.log`.
  **⚠️ CORREGIR ([C50](../correcciones/correcciones.md#c50), [C53](../correcciones/correcciones.md#c53)):** la captura de la nota 15 dic muestra la regla con `10.0.2.4` y una regla `Anywhere ALLOW IN 10.0.2.4`; falta la salida actual de `sudo ufw status numbered` que confirme las reglas de arriba.
- **Acceso con contraseña:** desactivado el 17 dic según la nota 15 dic.
  **⚠️ CORREGIR ([C54](../correcciones/correcciones.md#c54)):** `auth.log` registra entradas `Accepted password` desde Kali después de configurar las llaves; el estado real depende de la salida de `sudo sshd -T`.

**Diseño final (desde el 4 ene),** según [`docs/direccionamiento.md`](../docs/direccionamiento.md) y la [nota 17 dic](../docs/notas/2026-12-17.md#11-cambios-de-la-v1-frente-al-diagrama-anterior): un firewall pfSense con tres segmentos internos `/24` (Atacante `10.10.10.0/24`, Servidores `10.10.20.0/24`, Vulnerable `10.10.30.0/24`, gateway `.1`, VM fijas en `.10`) y una red de gestión `192.168.56.0/24`. Política de denegar por defecto, con las reglas de ataque (Atacante → Servidores 22 y 80; Atacante → Vulnerable 21) desactivadas salvo durante cada ejercicio, e IPv6 desactivado.

## Diagrama de red

![Diagrama de red v1](../docs/diagramas/arquitectura-laboratorio.png)

Fuente editable: [`arquitectura-laboratorio.drawio`](../docs/diagramas/arquitectura-laboratorio.drawio).

**En qué difiere de la red real de hoy:** el diagrama es el diseño final. Hoy no hay firewall ni redes internas: Kali y srv-ubuntu están juntas en `lab-temporal` (`10.0.2.0/24`), con IP por DHCP (`10.0.2.15` y `10.0.2.4`) en lugar de `10.10.10.10` y `10.10.20.10`, la única protección es ufw dentro de srv-ubuntu y la máquina vulnerable aún no existe.

## Guía de comandos

[`docs/guia-comandos.md`](../docs/guia-comandos.md): solo los comandos que usé en el laboratorio, en 21 secciones (de Git y Linux básico a ufw, llaves SSH y registros), cada uno con para qué sirve, un ejemplo y la nota donde lo usé.

## ISOs descargadas

Detalle en [`docs/vms.md`](../docs/vms.md).

| Imagen | Hash SHA256 | Firma GPG |
|---|---|---|
| `kali-linux-2026.3-virtualbox-amd64.7z` | Coincide con el oficial (2 dic) | `Good signature` (7 dic) |
| `ubuntu-26.04.1-live-server-amd64.iso` | Coincide con el oficial | Pendiente |
| pfSense u OPNsense | Pendiente (descarga del 19 dic) | Pendiente |
| Metasploitable 2 o DVWA | Pendiente (descarga del 19 dic) | Pendiente |

## Pendientes para la etapa 2

Todos están, con su código, en [`correcciones/correcciones.md`](../correcciones/correcciones.md).

- **Seguridad de las VM:** cambiar las contraseñas por defecto de Kali y srv-ubuntu ([C07](../correcciones/correcciones.md#c07)); confirmar las reglas de ufw ([C50](../correcciones/correcciones.md#c50), [C53](../correcciones/correcciones.md#c53)) y el estado del acceso con contraseña ([C54](../correcciones/correcciones.md#c54)); snapshot del estado endurecido antes de restaurar `base-instalada.` para el escenario 1 ([C57](../correcciones/correcciones.md#c57)); relojes de las VM ([C58](../correcciones/correcciones.md#c58)); la llave de Kali no tiene passphrase.
- **Notas:** nota 14 dic ([C43](../correcciones/correcciones.md#c43)-[C46](../correcciones/correcciones.md#c46), [C49](../correcciones/correcciones.md#c49)); nota 15 dic ([C52](../correcciones/correcciones.md#c52), [C56](../correcciones/correcciones.md#c56)); nota 16 dic ([C55](../correcciones/correcciones.md#c55), [C59](../correcciones/correcciones.md#c59), [C60](../correcciones/correcciones.md#c60)); nota 17 dic (secciones 2 a 6 por llenar).
- **Firewall (enero):** decisiones del diseño ([C18](../correcciones/correcciones.md#c18)), IP fija de Kali ([C19](../correcciones/correcciones.md#c19)) y NTP ([C41](../correcciones/correcciones.md#c41)).
- **Repositorio:** correo privado en los commits ([C20](../correcciones/correcciones.md#c20)) y ramas viejas ([C21](../correcciones/correcciones.md#c21)).
- **ISOs:** firma GPG de Ubuntu y descarga y verificación de pfSense/OPNsense y de la máquina vulnerable.
