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

## Kali Linux (imagen de VM)

Se descargó la imagen de VM ya hecha para VirtualBox (archivo `.7z`), no la ISO de instalación. El hash corresponde a ese `.7z`.

| Campo | Valor |
|---|---|
| Nombre del archivo `.7z` | ____ (nombre exacto, p. ej. `kali-linux-2025.x-virtualbox-amd64.7z`) |
| Versión de Kali | ____ (en la VM: `cat /etc/os-release`, campo `VERSION`) |
| Fecha de descarga | 2026-12-02 * |
| Fuente de descarga | https://www.kali.org/get-kali/#kali-virtual-machines |
| SHA256 calculado por mí | 84863C4FA46B2F1B29B152348583C6FB20F68F91971617C0D684E0EB163AAB6D |
| SHA256 oficial (kali.org) | 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d|
| ¿Coinciden? (sí/no) | Sí |

\* Fecha tomada del plan (2 dic: descarga y verificación de Kali). Corrígela si fue otro día.

Comando usado en Windows (PowerShell) para calcular el hash:

```powershell
Get-FileHash .\archivo.7z -Algorithm SHA256
```

PowerShell da el hash en mayúsculas y kali.org en minúsculas: es el mismo valor.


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
