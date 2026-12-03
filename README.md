# Def-Attk · Laboratorio de ataque y defensa en máquinas virtuales

Laboratorio personal de ciberseguridad para practicar el ciclo completo **ataque → detección → mitigación** en una red segmentada montada sobre VirtualBox. Es la base práctica de un proyecto de dos semestres que empieza en enero de 2027.

> ⚠️ **Aviso legal y ético**
> Todo lo que hay en este repositorio se ejecuta **solo en máquinas virtuales propias**, dentro de redes internas aisladas de VirtualBox. Nunca se usa contra redes, equipos o servicios de terceros. Las herramientas ofensivas (Nmap, Hydra, etc.) se emplean únicamente contra las VMs del propio laboratorio y con fines educativos. Usar estas técnicas contra sistemas ajenos sin autorización es ilegal.

---

## Acerca del proyecto

Este es un proyecto de vacaciones desarrollado por un estudiante de ingeniería en ciberseguridad de la Escuela Colombiana de Ingeniería, en el que construimos una red segmentada compuesta por una máquina virtual que es atacada y una máquina virtual que ataca. Durante el proyecto detectaremos en los logs lo que pasó y finalmente se mitigará el ataque.

## Objetivo

1. Montar una red segmentada con firewall, un servidor a defender, una máquina vulnerable aislada y un equipo atacante.
2. Ejecutar ataques controlados contra mis propias VMs.
3. Detectar esos ataques en los logs.
4. Mitigarlos (fail2ban, llaves SSH, reglas de firewall) y verificar que la mitigación funciona.
5. Documentarlo todo: diagrama, comandos, scripts e informe final.

## Arquitectura prevista

```
                    Internet (solo para actualizar, vía NAT)
                                   │
                         ┌─────────┴─────────┐
                         │  Firewall          │
                         │  pfSense/OPNsense  │
                         └──┬──────┬──────┬───┘
                            │      │      │
             ┌──────────────┘      │      └───────────────┐
             │                     │                      │
   ┌─────────┴────────┐  ┌─────────┴────────┐  ┌──────────┴─────────┐
   │ Red ATACANTE     │  │ Red SERVIDORES   │  │ Red VULNERABLE     │
   │ 10.10.10.0/24    │  │ 10.10.20.0/24    │  │ 10.10.30.0/24      │
   │                  │  │                  │  │ (aislada)          │
   │ Kali Linux       │  │ Ubuntu Server    │  │ Metasploitable 2   │
   │                  │  │ SSH + web        │  │ o DVWA             │
   └──────────────────┘  └──────────────────┘  └────────────────────┘
```

| Máquina | Rol | Red (supuesto) | Servicios |
|---|---|---|---|
| pfSense u OPNsense | Firewall y router entre segmentos, DHCP | WAN (NAT) + 3 interfaces internas | Reglas con denegación por defecto |
| Kali Linux | Atacante | 10.10.10.0/24 | Nmap, Hydra, Wireshark |
| Ubuntu Server | Servidor a defender | 10.10.20.0/24 | SSH, servidor web, ufw, fail2ban |
| Metasploitable 2 o DVWA | Máquina vulnerable | 10.10.30.0/24 | FTP y otros servicios inseguros a propósito |

**Reglas clave:**
- La máquina vulnerable **nunca** tiene salida a Internet ni adaptador en modo puente.
- Cada segmento usa una "Red interna" de VirtualBox distinta; solo el firewall las une.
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
| 15 dic | Seguridad básica de Linux: ufw, llaves SSH |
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
├── docs/
│   ├── diagramas/          # .drawio y exportaciones PNG/SVG
│   ├── guia-comandos.md    # guía de comandos Linux, Bash y redes
│   ├── direccionamiento.md # plan de subredes e IPs
│   ├── vms.md              # VMs, recursos, versiones y hashes de las ISOs
│   └── notas/              # apuntes por día (2026-12-03.md, ...)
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

## Estado

- [ ] Etapa 1 · Redes y Linux
- [ ] Etapa 2 · Python
- [ ] Etapa 3 · Laboratorio
- [ ] Informe final

## Autor

Diego David · Estudiante de ingeniería en ciberseguridad, Escuela Colombiana de Ingeniería. Proyecto personal de aprendizaje.

## Licencia y uso ético

- **Licencia:** [MIT](LICENSE) © 2026 Diego David.
- **Uso ético:** las condiciones de uso están en [ETICA.md](ETICA.md); amplían el aviso legal del inicio de este README.
