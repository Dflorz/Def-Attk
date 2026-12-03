# Máquinas virtuales e ISOs del laboratorio

Registro de versiones y verificación de integridad de las imágenes usadas en el laboratorio. Los campos `____` están vacíos a propósito: se llenan con los datos reales de cada descarga.

> Nunca copies aquí un hash sin haberlo calculado tú. El objetivo es comprobar que la ISO descargada es idéntica a la publicada oficialmente.

## Entorno

| Campo | Valor |
|---|---|
| Sistema anfitrión | ____ |
| Versión de VirtualBox | ____ |
| Extension Pack instalado (sí/no, versión) | ____ |

Para ver la versión: menú **Ayuda → Acerca de VirtualBox**, o `VBoxManage --version`.

## Kali Linux (cierre del 2 dic)

| Campo | Valor |
|---|---|
| Nombre del archivo ISO | ____ |
| Versión de Kali | ____ |
| Fecha de descarga | ____ |
| Fuente de descarga (URL) | ____ |
| SHA256 calculado por mí | ____ |
| SHA256 oficial (kali.org) | ____ |
| ¿Coinciden? (sí/no) | ____ |

### Cómo calcular el hash

Linux o macOS:

```bash
sha256sum kali-linux-*.iso
```

Windows (PowerShell):

```powershell
Get-FileHash .\kali-linux-*.iso -Algorithm SHA256
```

### Dónde está el hash oficial

En la página de descargas de kali.org, junto a cada imagen (enlace **sum**), o en el archivo `SHA256SUMS` de la carpeta de la versión en cdimage.kali.org. Compara los 64 caracteres completos, no solo el principio y el final.

Si los hashes **no** coinciden: borra la ISO, vuelve a descargarla desde la fuente oficial y repite la verificación. No la instales.

## Demás VMs del laboratorio

| VM | Rol | Imagen / archivo | Versión | Fecha de descarga | SHA256 calculado | SHA256 oficial | ¿Coinciden? |
|---|---|---|---|---|---|---|---|
| pfSense u OPNsense | Firewall | ____ | ____ | ____ | ____ | ____ | ____ |
| Ubuntu Server LTS | Servidor a defender | ____ | ____ | ____ | ____ | ____ | ____ |
| Metasploitable 2 o DVWA | Máquina vulnerable | ____ | ____ | ____ | ____ | ____ | ____ |

Notas:
- Metasploitable 2 se distribuye como disco comprimido (.zip con .vmdk), no como ISO: anota el hash del archivo descargado. Si el sitio no publica hash oficial, escribe "no publicado" en esa columna.
- DVWA es una aplicación web, no una VM: si la usas, anota la versión y la VM o contenedor donde la montas.

## Recursos asignados

| VM | RAM | vCPU | Disco | Adaptadores de red (tipo / red interna) |
|---|---|---|---|---|
| Firewall | ____ | ____ | ____ | ____ |
| Kali | ____ | ____ | ____ | ____ |
| Ubuntu Server | ____ | ____ | ____ | ____ |
| Máquina vulnerable | ____ | ____ | ____ | ____ |

La asignación orientativa está en el [README](../README.md#requisitos).
