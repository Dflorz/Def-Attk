# Plan de direccionamiento

Plan de subredes e IPs del laboratorio. Se definió el 9 dic (subnetting II) y el 11 dic se le añadió la red de gestión del firewall. Las explicaciones y los cálculos están en la [nota del 9 dic](notas/2026-12-09.md#3-direccionamiento-del-laboratorio) y las reglas en la [nota del 11 dic](notas/2026-12-11.md#2-diseño-del-laboratorio-v1). Este archivo es la **única copia** de las tablas: si cambia el plan, se cambia aquí.

## Subredes

| Segmento | Red de VirtualBox | Tipo de adaptador | CIDR | Gateway | Rango DHCP | IP fija |
|---|---|---|---|---|---|---|
| Gestión (MGMT) | Adaptador solo-anfitrión (`VirtualBox Host-Only Ethernet Adapter`) | Solo-anfitrión | 192.168.56.0/24 | Sin gateway (el PC anfitrión es `.1`) | Sin DHCP del firewall | fw-pfsense: 192.168.56.2 |
| Atacante | lab-atacante | Red interna | 10.10.10.0/24 | 10.10.10.1 | 10.10.10.100 a 10.10.10.199 | Kali: 10.10.10.10 |
| Servidores | lab-servidores | Red interna | 10.10.20.0/24 | 10.10.20.1 | 10.10.20.100 a 10.10.20.199 | Ubuntu: 10.10.20.10 |
| Vulnerable | lab-vulnerable | Red interna | 10.10.30.0/24 | 10.10.30.1 | Sin DHCP | Metasploitable: 10.10.30.10 |

## Asignación de IPs

| Máquina | Adaptador de VirtualBox | Interfaz | Nombre en pfSense | IP | Segmento |
|---|---|---|---|---|---|
| fw-pfsense | 1 (NAT) | em0 | WAN | DHCP de VirtualBox (10.0.2.x) | NAT / Internet |
| fw-pfsense | 2 | em1 | OPT1 → `ATACANTE` | 10.10.10.1/24 | Atacante (`lab-atacante`) |
| fw-pfsense | 3 | em2 | OPT2 → `SERVIDORES` | 10.10.20.1/24 | Servidores (`lab-servidores`) |
| fw-pfsense | 4 | em3 | OPT3 → `VULNERABLE` | 10.10.30.1/24 | Vulnerable (`lab-vulnerable`) |
| fw-pfsense | 5 (solo con `VBoxManage`) | em4 | LAN → `MGMT` | 192.168.56.2/24 | Gestión (solo-anfitrión) |
| PC anfitrión (Windows) | — | Adaptador solo-anfitrión | — | 192.168.56.1/24 | Gestión (solo-anfitrión) |
| atacante | 1 | eth0 | — | 10.10.10.10/24 | Atacante (`lab-atacante`) |
| srv-ubuntu | 1 | enp0s3 | — | 10.10.20.10/24 | Servidores (`lab-servidores`) |
| vuln-meta2 | 1 | eth0 | — | 10.10.30.10/24 | Vulnerable (`lab-vulnerable`) |

## Notas

- **Prefijo /24 por segmento:** cada red se lee fácil (solo cambia el tercer octeto: 10, 20 y 30) y deja 254 direcciones usables.

  > **Analogía:** una subred es una calle y el CIDR dice cuántos números de casa tiene. En `/24` los tres primeros octetos son el nombre de la calle (`10.10.20`) y el último es el número de la casa (de `.1` a `.254`).
- **Sin solapes:** ninguna red del laboratorio coincide con la NAT de VirtualBox (10.0.2.0/24) ni con la red de casa. La red de casa es 192.168.1.0/24 (comprobada con `ipconfig` el 21 dic):

  ```text
  Dirección IPv4. . . . . . . . . . . . . . : 192.168.1.13
  Máscara de subred . . . . . . . . . . . . : 255.255.255.0
  ```

  No se solapa con las redes del laboratorio (10.10.10.0/24, 10.10.20.0/24, 10.10.30.0/24), con la de gestión (192.168.56.0/24) ni con la NAT de VirtualBox.

  > **Analogía:** dos redes se solapan cuando dos barrios de la misma ciudad usan los mismos números de casa: el cartero (el router) no sabe a cuál de las dos llevar el paquete.

- **Gateway en .1:** es la interfaz del firewall en cada segmento del lab; todo el tráfico entre redes pasa por él.

  > **Analogía:** el gateway es la portería del conjunto: para ir a otra calle (otra red) siempre se sale por ella, y ahí el firewall decide quién pasa.
- **IP fija en .10** para las VM principales; **DHCP desde .100**, fuera del gateway y de las IP fijas.

  > **Analogía:** la IP fija es un puesto con nombre en el parqueadero; el DHCP es el portero que le asigna a cada carro que llega un puesto libre de la zona de visitantes (.100 a .199).
- **Red vulnerable sin DHCP:** la IP de Metasploitable se configura a mano y las reglas del firewall le bloquean toda salida.
- **IPv6 desactivado** en las VM y en el firewall durante el laboratorio.
- **Red de gestión (MGMT):** solo el PC anfitrión y el firewall están en ella, así que la interfaz web de pfSense no se puede abrir desde Kali. Es la red que VirtualBox crea por defecto para el adaptador solo-anfitrión: el PC queda en `192.168.56.1` y pfSense se pone a mano en `.2`. El servidor DHCP de VirtualBox para esa red reparte desde `.100` (o desde `.101`, según la versión), así que `.2` no choca; se puede apagar en Archivo → Herramientas → Administrador de red.

  > **Analogía:** la red de gestión es la puerta de servicio del edificio: solo la usa el administrador (tu PC) para entrar al cuarto de máquinas (el firewall), y los inquilinos (las VMs del lab) no tienen llave.
- **Por qué la gestión es la "LAN" de pfSense:** pfSense pone su regla anti-lockout (acceso a la interfaz web y a SSH, por encima de todas las demás reglas) en la interfaz que se llama **LAN** ([Netgate, Admin Access](https://docs.netgate.com/pfsense/en/latest/config/advanced-admin.html)). Si la LAN fuera `lab-atacante`, Kali podría entrar a administrar el firewall. Por eso, al asignar interfaces en la consola (opción 1, *Assign Interfaces*), em4 va como LAN y em1 a em3 como OPT1 a OPT3, que luego se renombran. Al terminar el asistente, borra en MGMT las reglas por defecto "Default allow LAN to any" (IPv4 e IPv6): solo deben quedar la anti-lockout y la regla 1.

  > **Analogía:** la regla anti-lockout es la llave de repuesto que el cerrajero deja siempre en la portería: aunque cambies todas las cerraduras (reglas), no te quedas por fuera. Por eso importa en qué portería se deja: si fuera la del atacante, él también tendría la llave.
- **Adaptadores de fw-pfsense en VirtualBox:** 1 = NAT (em0), 2 = lab-atacante (em1), 3 = lab-servidores (em2), 4 = lab-vulnerable (em3), 5 = solo-anfitrión (em4). La interfaz gráfica de VirtualBox solo muestra 4 adaptadores, así que el 5.º se crea con la VM apagada, desde PowerShell:

  ```powershell
  & "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" modifyvm fw-pfsense --nic5 hostonly --hostonlyadapter5 "VirtualBox Host-Only Ethernet Adapter"
  ```

  El nombre exacto del adaptador sale con `VBoxManage list hostonlyifs` (campo `Name`).
- **Nombres de interfaz:** son los habituales en VirtualBox. En Kali, Ubuntu y Metasploitable se confirman con `ip a`. pfSense es FreeBSD y no tiene `ip a`: allí se usa `ifconfig` (opción 8 de la consola, *Shell*) o directamente la opción 1 del menú de consola (*Assign Interfaces*), que lista las interfaces con su MAC para emparejarlas con los adaptadores de VirtualBox.
