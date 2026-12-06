# Máquinas virtuales e ISOs del laboratorio

## Entorno

| Campo | Valor |
|---|---|
| Sistema anfitrión | Windows |
| Versión de VirtualBox | 7.2.8 r173730 (Qt6.8.0 on windows) |
| Extension Pack instalado (sí/no, versión) | No |

## Kali Linux (imagen de VM)

Se descargó la imagen de VM ya hecha para VirtualBox (archivo `.7z`), no la ISO de instalación. El hash corresponde a ese `.7z`.

| Campo | Valor |
|---|---|
| Nombre del archivo `.7z` | kali-linux-2026.3-virtualbox-amd64.7z|
| Versión de Kali | 2026.3 |
| Fecha de descarga | 2026-12-02 * |
| Fuente de descarga | https://www.kali.org/get-kali/#kali-virtual-machines |
| SHA256 calculado por mí | 84863C4FA46B2F1B29B152348583C6FB20F68F91971617C0D684E0EB163AAB6D |
| SHA256 oficial (kali.org) | 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d|
| ¿Coinciden? (sí/no) | Sí |

\* Fecha tomada del plan (2 dic: descarga y verificación de Kali). 

Comando usado en Windows (PowerShell) para calcular el hash:

```powershell
Get-FileHash .\archivo.7z -Algorithm SHA256
```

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
| Kali | 2 GB * | 2 * | ____ | NAT (IP 10.0.2.15, gateway 10.0.2.2) |
| Ubuntu Server | ____ | ____ | ____ | ____ |
| Máquina vulnerable | ____ | ____ | ____ | ____ |

\* Valores de la nota del 2 dic. El README recomienda 4–8 GB para Kali: pendiente decidir el valor definitivo.
