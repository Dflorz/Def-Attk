# Plan de direccionamiento

Plan de subredes e IPs del laboratorio. Se definió el 9 dic (subnetting II); el detalle y los cálculos están en la [nota del 9 dic](notas/2026-12-09.md#3-direccionamiento-del-laboratorio).

## Subredes

| Segmento | Red interna de VirtualBox | CIDR | Gateway | Rango DHCP | IP fija |
|---|---|---|---|---|---|
| Atacante | lab-atacante | 10.10.10.0/24 | 10.10.10.1 | 10.10.10.100 a 10.10.10.199 | Kali: 10.10.10.10 |
| Servidores | lab-servidores | 10.10.20.0/24 | 10.10.20.1 | 10.10.20.100 a 10.10.20.199 | Ubuntu: 10.10.20.10 |
| Vulnerable | lab-vulnerable | 10.10.30.0/24 | 10.10.30.1 | Sin DHCP | Metasploitable: 10.10.30.10 |

## Asignación de IPs

| Máquina | Interfaz | IP | Segmento |
|---|---|---|---|
| fw-pfsense | WAN (em0) | DHCP de VirtualBox (10.0.2.x) | NAT / Internet |
| fw-pfsense | LAN1 (em1) | 10.10.10.1/24 | Atacante (`lab-atacante`) |
| fw-pfsense | LAN2 (em2) | 10.10.20.1/24 | Servidores (`lab-servidores`) |
| fw-pfsense | LAN3 (em3) | 10.10.30.1/24 | Vulnerable (`lab-vulnerable`) |
| atacante-kali | eth0 | 10.10.10.10/24 | Atacante (`lab-atacante`) |
| srv-ubuntu | enp0s3 | 10.10.20.10/24 | Servidores (`lab-servidores`) |
| vuln-meta2 | eth0 | 10.10.30.10/24 | Vulnerable (`lab-vulnerable`) |

## Notas

- **Prefijo /24 por segmento:** cada red se lee fácil (solo cambia el tercer octeto: 10, 20 y 30) y deja 254 direcciones usables.
- **Sin solapes:** ninguna red coincide con la de casa (_pendiente: anotar la red de casa con `ipconfig`_) ni con la NAT de VirtualBox (10.0.2.0/24).
- **Gateway en .1:** es la interfaz del firewall en cada segmento; todo el tráfico entre redes pasa por él.
- **IP fija en .10** para las VM principales; **DHCP desde .100**, fuera del gateway y de las IP fijas.
- **Red vulnerable sin DHCP:** la IP de Metasploitable se configura a mano y las reglas del firewall le bloquean toda salida.
- **IPv6 desactivado** en las VM y en el firewall durante el laboratorio.
- **Adaptadores de fw-pfsense en VirtualBox:** 1 = NAT (em0), 2 = lab-atacante (em1), 3 = lab-servidores (em2), 4 = lab-vulnerable (em3).
- Los nombres de interfaz son los habituales en VirtualBox; se confirman con `ip a` (o la consola de pfSense) al crear cada VM.
