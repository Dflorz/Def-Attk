# Máquinas virtuales e ISOs del laboratorio

Registro de versiones y verificación de integridad de las imágenes usadas en el laboratorio. Los campos `____` están vacíos a propósito: se llenan con los datos reales de cada descarga.

> Nunca copies aquí un hash sin haberlo calculado tú. El objetivo es comprobar que la ISO descargada es idéntica a la publicada oficialmente.

## Entorno

| Campo | Valor |
|---|---|
| Sistema anfitrión | Windows |
| Versión de VirtualBox | 7.2.8 r173730 (Qt6.8.0 on windows) |
| Extension Pack instalado (sí/no, versión) | No |

Para ver la versión: menú **Ayuda → Acerca de VirtualBox**, o `VBoxManage --version`.

## Kali Linux (cierre del 2 dic)

| Campo | Valor |
|---|---|
| Nombre del archivo ISO | Proyecto |
| Versión de Kali | 24.04.4 LTS |
| Fecha de descarga | 26.12.2026 |
| Fuente de descarga | https://www.kali.org/get-kali/#kali-virtual-machines) |
| SHA256 calculado por mí | 84863C4FA46B2F1B29B152348583C6FB20F68F91971617C0D684E0EB163AAB6D |
| SHA256 oficial (kali.org) | 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d|
| ¿Coinciden? (sí/no) | Si |


## Demás VMs del laboratorio

| VM | Rol | Imagen / archivo | Versión | Fecha de descarga | SHA256 calculado | SHA256 oficial | ¿Coinciden? |
|---|---|---|---|---|---|---|---|
| pfSense u OPNsense | Firewall | ____ | ____ | ____ | ____ | ____ | ____ |
| Ubuntu Server LTS | Servidor a defender | ____ | ____ | ____ | ____ | ____ | ____ |
| Metasploitable 2 o DVWA | Máquina vulnerable | ____ | ____ | ____ | ____ | ____ | ____ |

## Recursos asignados

| VM | RAM | vCPU | Disco | Adaptadores de red (tipo / red interna) |
|---|---|---|---|---|
| Firewall | ____ | ____ | ____ | ____ |
| Kali | ____ | ____ | ____ | ____ |
| Ubuntu Server | ____ | ____ | ____ | ____ |
| Máquina vulnerable | ____ | ____ | ____ | ____ |
