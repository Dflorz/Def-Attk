<h1 align="center">Def-Attk</h1>

<p align="center"><strong>Laboratorio de ataque y defensa en máquinas virtuales</strong><br>
ataque → detección → mitigación</p>

<p align="center">
  <img src="https://img.shields.io/badge/Kali_Linux-2026.3-268BEE?style=flat-square&logo=kalilinux&logoColor=white" alt="Kali Linux 2026.3">
  <img src="https://img.shields.io/badge/VirtualBox-7.2-183A61?style=flat-square&logo=virtualbox&logoColor=white" alt="VirtualBox 7.2">
  <img src="https://img.shields.io/badge/Firewall-pfSense%20%7C%20OPNsense-212121?style=flat-square&logo=pfsense&logoColor=white" alt="pfSense u OPNsense">
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/Licencia-MIT-green?style=flat-square" alt="Licencia MIT">
  <img src="https://img.shields.io/badge/Estado-Etapa_1_en_cierre-yellow?style=flat-square" alt="Estado: etapa 1 en cierre">
</p>

<p align="center">
  <img src="docs/diagramas/arquitectura-laboratorio.png" width="860" alt="Diagrama de la arquitectura del laboratorio">
</p>

Laboratorio personal de ciberseguridad para practicar el ciclo completo **ataque → detección → mitigación** en una red segmentada montada sobre VirtualBox. Es la base práctica de un proyecto de dos semestres que empieza en enero de 2027.

> [!WARNING]
> **Aviso legal y ético.** Todo lo que hay en este repositorio se ejecuta **solo en máquinas virtuales propias**, dentro de redes internas aisladas de VirtualBox. Nunca se usa contra redes, equipos o servicios de terceros. Las herramientas ofensivas (Nmap, Hydra, etc.) se emplean únicamente contra las VMs del propio laboratorio y con fines educativos. Usar estas técnicas contra sistemas ajenos sin autorización es ilegal.

---

## Contenido

- [Acerca del proyecto](#acerca-del-proyecto)
- [Objetivo](#objetivo)
- [Progreso](#progreso)
- [Resumen de la etapa 1](#resumen-de-la-etapa-1)
- [Notas de sesión](#notas-de-sesión)
- [Arquitectura prevista](#arquitectura-prevista)
- [Requisitos](#requisitos)
- [Plan de trabajo](#plan-de-trabajo)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Proyecto de dos semestres](#proyecto-de-dos-semestres-desde-enero-de-2027)

## Acerca del proyecto

Es un proyecto de vacaciones que desarrollo como estudiante de ingeniería en ciberseguridad de la Escuela Colombiana de Ingeniería. Construyo una red segmentada con cuatro máquinas virtuales (un firewall, un equipo atacante con Kali, un servidor Ubuntu a defender y una máquina vulnerable aislada), ataco de forma controlada mis propias VMs, detecto en los logs lo que pasó y mitigo el ataque.

## Objetivo

1. Montar una red segmentada con firewall, un servidor a defender, una máquina vulnerable aislada y un equipo atacante.
2. Ejecutar ataques controlados contra mis propias VMs.
3. Detectar esos ataques en los logs.
4. Mitigarlos (fail2ban, llaves SSH, reglas de firewall) y verificar que la mitigación funciona.
5. Documentarlo todo: diagrama, comandos, scripts e informe final.

## Progreso

| Etapa | Fechas | Avance |
|---|---|---|
| 1 · Redes y Linux | 2 a 19 dic 2026 | `▰▰▰▰▰▰▰▰▰▰` 100 % (15 de 15 sesiones, con el [entregable](etapa1-redes-linux/entregable.md)); falta descargar la ISO `dvd` de OPNsense ([C62](correcciones/correcciones.md#c62)); Metasploitable 2 ya está verificada |
| 2 · Python | 21 dic 2026 a 2 ene 2027 | `▰▰▰▰▰▰▱▱▱▱` 63 % (5 de 8 sesiones) |
| 3 · Laboratorio | 4 a 16 ene 2027 | `▱▱▱▱▱▱▱▱▱▱` 0 % |

## Resumen de la etapa 1

- **Qué quedó montado:** Kali (`atacante`) y Ubuntu Server (`srv-ubuntu`) en VirtualBox, en la Red NAT temporal `lab-temporal`. En srv-ubuntu, SSH con llaves ed25519, nginx y ufw con denegación por defecto.
- **Qué practiqué:** Linux y Bash, redes y subnetting, Wireshark, Nmap y lectura de registros (`auth.log`, `journalctl`, `ufw.log`, `access.log`).
- **Qué quedó diseñado para enero:** firewall con tres segmentos internos y una red de gestión ([diagrama v1](docs/diagramas/arquitectura-laboratorio.png), [direccionamiento](docs/direccionamiento.md)).

Detalle y pendientes: [entregable de la etapa 1](etapa1-redes-linux/entregable.md).

## Notas de sesión

| Fecha | Tema | Nota |
|---|---|---|
| 2 dic | Preparación del laboratorio: VirtualBox, imagen de Kali, hash SHA256 y firma GPG | [2026-12-02](docs/notas/2026-12-02.md) |
| 3 dic | Linux básico: navegación, archivos y permisos | [2026-12-03](docs/notas/2026-12-03.md) |
| 4 dic | Bash: redirecciones, pipes, grep, awk y sed | [2026-12-04](docs/notas/2026-12-04.md) |
| 5 dic | Redes I: OSI, TCP/IP, IP, puertos y DNS | [2026-12-05](docs/notas/2026-12-05.md) |
| 7 dic | Subnetting I (CIDR): máscaras, método del salto e ipcalc | [2026-12-07](docs/notas/2026-12-07.md) |
| 9 dic | Subnetting II y direccionamiento del laboratorio: subredes iguales, VLSM y plan de IPs del lab | [2026-12-09](docs/notas/2026-12-09.md) |
| 10 dic | Wireshark: ICMP, DNS, handshake TCP y HTTP frente a HTTPS | [2026-12-10](docs/notas/2026-12-10.md) |
| 11 dic | VLAN, NAT, firewall y reglas del lab v1 | [2026-12-11](docs/notas/2026-12-11.md) |
| 12 dic | Nmap I: estados de los puertos, -sS frente a -sT, -sV y un puerto filtered con iptables (hecha el 13 dic) | [2026-12-12](docs/notas/2026-12-12.md) |
| 14 dic | SSH y servidor web: srv-ubuntu con SSH y nginx, red NAT temporal con Kali, `auth.log`, `access.log` y `nmap -sV` (hecha el 15 dic) | [2026-12-14](docs/notas/2026-12-14.md) |
| 15 dic | Seguridad básica de Linux: reglas y registro de ufw en srv-ubuntu, llaves SSH ed25519 desde Kali y acceso con contraseña desactivado (hecha el 16 y 17 dic) | [2026-12-15](docs/notas/2026-12-15.md) |
| 16 dic | Logs: intentos fallidos, usuarios inexistentes y top de IP en auth.log; journalctl por servicio, en vivo, por gravedad y bloqueos de ufw (práctica el 17 dic) | [2026-12-16](docs/notas/2026-12-16.md) |
| 17 dic | Diagrama de red v1 en draw.io: reglas con estado, gateway y DHCP por segmento, IPv6 desactivado y exportación a PNG y SVG (hecha el 18 dic) | [2026-12-17](docs/notas/2026-12-17.md) |
| 18 dic | Guía de comandos en limpio: los 10 comandos más usados de la etapa 1 (red, puertos, Nmap, SSH, ufw, systemctl, sshd -T, auth.log, top de IP y Git) (hecha el 19 dic) | [2026-12-18](docs/notas/2026-12-18.md) |
| 19 dic | Entregable de la etapa 1: revisión del repositorio y de seguridad, README, descargas para enero y cierre con los hallazgos más útiles (hecha el 22 dic; falta la ISO de OPNsense) | [2026-12-19](docs/notas/2026-12-19.md) |
| 21 dic | Python I: variables, tipos y condicionales; clasificador de puertos con el estado de Nmap y lectura de errores (`NameError`, `ValueError`) | [2026-12-21](docs/notas/2026-12-21.md) |
| 22 dic | Python II: listas (índices, slicing y métodos), bucles `for`, diccionarios con `.get()` y resumen de un escaneo por estado (hecha el 24 dic) | [2026-12-22](docs/notas/2026-12-22.md) |
| 23 dic | Python III: funciones (`def`, `return`), lectura y escritura de archivos con `with open()`, `split()` y filtro de puertos abiertos (hecha el 27 dic) | [2026-12-23](docs/notas/2026-12-23.md) |
| 26 dic | Python IV: módulo `socket`, prueba de puertos con `connect_ex()` y `settimeout()`, banner de SSH y función `puerto_abierto` (hecha el 28 dic) | [2026-12-26](docs/notas/2026-12-26.md) |
| 28 dic | Python V: escáner de puertos v1 (1026 puertos TCP con nombre del servicio), comparación con `nmap -sT` y manejo de errores con `try` / `except` / `finally` (hecha el 29 dic) | [2026-12-28](docs/notas/2026-12-28.md) |
| 29 dic | Python VI: escáner de puertos v2 (en preparación) | [2026-12-29](docs/notas/2026-12-29.md) |

Comandos usados en todas las sesiones: [guía de comandos](docs/guia-comandos.md).

Correcciones que tengo que aplicar yo (comandos en las VM, capturas, decisiones), con su fecha y el archivo donde van: [correcciones](correcciones/correcciones.md).

En las notas, lo que escribo yo va como texto normal. Las correcciones que hace Claude al revisarlas van en bloques marcados como **Corrección**. Las analogías las propone Claude y las reviso yo.

## Arquitectura prevista

El [diagrama completo (v1)](docs/diagramas/arquitectura-laboratorio.png) está arriba y sus cambios se explican en la [nota del 17 dic](docs/notas/2026-12-17.md); su fuente editable es [`docs/diagramas/arquitectura-laboratorio.drawio`](docs/diagramas/).

| Máquina | Rol | Red | Servicios |
|---|---|---|---|
| pfSense u OPNsense | Firewall y router entre segmentos, DHCP | WAN (NAT) + 3 redes internas (10.10.10.1, 10.10.20.1, 10.10.30.1) + gestión 192.168.56.2 | Reglas con denegación por defecto |
| Kali Linux | Atacante | 10.10.10.10 (10.10.10.0/24) | Nmap, Hydra, Wireshark |
| Ubuntu Server | Servidor a defender | 10.10.20.10 (10.10.20.0/24) | SSH, servidor web, ufw, fail2ban |
| Metasploitable 2 o DVWA | Máquina vulnerable | 10.10.30.10 (10.10.30.0/24) | FTP y otros servicios inseguros a propósito |

**Reglas clave:**
- La máquina vulnerable **nunca** tiene salida a Internet ni adaptador en modo puente.
- Cada segmento usa una "Red interna" de VirtualBox distinta; solo el firewall las une.
- El firewall solo se administra desde la red de gestión (solo-anfitrión, `192.168.56.0/24`), nunca desde la red atacante. Plan completo en [`docs/direccionamiento.md`](docs/direccionamiento.md).
- Antes de cada ataque se toma un snapshot de las VMs implicadas.

## Requisitos

- **Hardware:** portátil con 64 GB de RAM (suficiente para tener todas las VMs encendidas a la vez) y espacio en disco para las VMs y snapshots (estimado: 100 GB o más).
- **Software:** VirtualBox (con Extension Pack opcional), draw.io para diagramas, Git.
- **ISOs / imágenes:**
  - Kali Linux (verificar el hash SHA-256 contra el publicado oficialmente).
  - pfSense u OPNsense.
  - Ubuntu Server LTS.
  - Metasploitable 2 o DVWA.
- **Python 3** para los scripts de la etapa 2.

Asignación orientativa de recursos:

| VM | RAM | vCPU |
|---|---|---|
| Firewall | 2 GB | 1 |
| Kali | 4–8 GB | 2 |
| Ubuntu Server | 2–4 GB | 2 |
| Máquina vulnerable | 1–2 GB | 1 |

## Plan de trabajo

Bloques diarios a las 14:00 (2 h entre semana, 3 h los sábados; 1–2 h entre el 21 dic y el 2 ene).

### Etapa 1 · Redes y Linux (2 a 19 dic 2026)

| Fecha | Tema |
|---|---|
| 2 dic | Repositorio, VirtualBox, ISO de Kali (verificar hash), boceto de la red |
| 3 dic | Linux básico: instalar Kali, comandos, permisos |
| 4 dic | Bash: pipes, redirecciones, grep/awk/sed |
| 5 dic | Redes I: TCP/IP, IP, puertos, DNS |
| 7 dic | Subnetting I (CIDR) |
| 9 dic | Subnetting II y direccionamiento del laboratorio |
| 10 dic | Wireshark |
| 11 dic | VLAN, NAT, firewall y diseño del lab v1 |
| 12 dic | Nmap I (solo contra mis VMs) |
| 14 dic | SSH y servidor web |
| 15 dic | Seguridad básica de Linux: ufw, llaves SSH, cambiar la contraseña por defecto de Kali (`passwd`) |
| 16 dic | Logs: auth.log, journalctl |
| 17 dic | Diagrama de red v1 (draw.io) |
| 18 dic | Guía de comandos en limpio |
| 19 dic | **Entregable etapa 1** y descarga de ISOs (firewall, máquina vulnerable) |

### Etapa 2 · Python (21 dic 2026 a 2 ene 2027)

| Fecha | Tema |
|---|---|
| 21 dic | Variables y condicionales |
| 22 dic | Bucles, listas y diccionarios |
| 23 dic | Funciones y archivos |
| 26 dic | Módulo `socket` |
| 28 dic | Escáner de puertos v1 |
| 29 dic | Escáner de puertos v2 (`argparse`, timeout) |
| 30 dic | Expresiones regulares para logs |
| 2 ene | **Analizador de logs** (top 5 de IP con intentos fallidos) y scripts al repo con README |

### Etapa 3 · El laboratorio (4 a 16 ene 2027)

| Fecha | Tema |
|---|---|
| 4 ene | VM del firewall (pfSense/OPNsense) |
| 5 ene | Interfaces y DHCP |
| 6 ene | Reglas base: denegar por defecto |
| 7 ene | Servidor a defender (Ubuntu con SSH y web) |
| 8 ene | Máquina vulnerable aislada |
| 9 ene | Kali como atacante, reconocimiento con Nmap, snapshots |
| 12 ene | Ataque 1: fuerza bruta con Hydra contra mi propio SSH |
| 13 ene | Detección en los logs |
| 14 ene | Mitigación (fail2ban, llaves, firewall) y verificación |
| 15 ene | Escenario 2 en la máquina vulnerable (p. ej. FTP) y bloqueo con firewall |
| 16 ene | **Informe final** y repositorio |

## Estructura del repositorio

```
.
├── README.md
├── LICENSE             # licencia MIT
├── ETICA.md            # aviso de uso ético
├── correcciones/
│   └── correcciones.md # correcciones pendientes que aplico yo, con fecha
├── docs/
│   ├── diagramas/          # .drawio y exportaciones PNG/SVG
│   ├── guia-comandos.md    # guía de comandos Linux, Bash y redes
│   ├── direccionamiento.md # plan de subredes e IPs
│   ├── vms.md              # VMs, recursos, versiones y hashes de las ISOs
│   └── notas/              # apuntes por día (AAAA-MM-DD.md)
│       └── evidencias/     # capturas y salidas que respaldan las notas
├── etapa1-redes-linux/
│   └── entregable.md
├── scripts/
│   ├── escaner_puertos.py
│   ├── analizador_logs.py
│   └── README.md
├── lab/
│   ├── firewall/           # export de configuración y reglas
│   ├── servidor/           # sshd_config, jail.local de fail2ban, reglas ufw
│   └── snapshots.md        # registro de snapshots
├── escenarios/
│   ├── 01-fuerza-bruta-ssh/
│   │   ├── ataque.md
│   │   ├── deteccion.md
│   │   └── mitigacion.md
│   └── 02-ftp-maquina-vulnerable/
├── informe/
│   └── informe-final.md
└── .gitignore              # excluir ISOs, discos .vdi/.vmdk, capturas .pcap grandes, credenciales
```

Formato de cada escenario: **objetivo → ataque (comandos y evidencias) → detección (qué logs y qué patrón) → mitigación → verificación (repetir el ataque y comprobar que falla)**.

## Proyecto de dos semestres (desde enero de 2027)

Este laboratorio es la base de un proyecto más grande con estas líneas:

- **Balance ofensivo / defensivo:** cada técnica de ataque practicada tiene su contraparte de detección y mitigación.
- **Contexto real:** trasladar el diseño a un escenario realista de una universidad, un hospital o una entidad gubernamental (segmentación por áreas, activos críticos, requisitos de disponibilidad y privacidad).
- **Cloud networking:** reforzar redes y servicios en la nube montando una infraestructura digital (VPC/VNet, subredes, grupos de seguridad, VPN, monitorización centralizada).

## Autor

Diego David · Estudiante de ingeniería en ciberseguridad, Escuela Colombiana de Ingeniería. Proyecto personal de aprendizaje.

## Licencia y uso ético

- **Licencia:** [MIT](LICENSE) © 2026 Diego David.
- **Uso ético:** las condiciones de uso están en [ETICA.md](ETICA.md); amplían el aviso legal del inicio de este README.
