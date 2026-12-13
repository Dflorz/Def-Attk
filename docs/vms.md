# Máquinas virtuales e ISOs del laboratorio

## Entorno

| Campo | Valor |
|---|---|
| Sistema anfitrión | Windows |
| Versión de VirtualBox | 7.2.8 r173730 (Qt6.8.0 on windows) |
| Extension Pack instalado (sí/no, versión) | No |

## Kali Linux (imagen de VM)

Se descargó la imagen de VM ya hecha para VirtualBox (archivo `.7z`), no la ISO de instalación. El hash corresponde a ese `.7z`.

### Resumen de la verificación

| Archivo | SHA256 calculado | SHA256 oficial | Resultado | Firma GPG de `SHA256SUMS` | Evidencia |
|---|---|---|---|---|---|
| `kali-linux-2026.3-virtualbox-amd64.7z` | `84863c4f…163aab6d` | `84863c4f…163aab6d` | Coinciden (2026-12-02) | OK: `Good signature`, verificada el 2026-12-07 | Captura de `Get-FileHash`: **pendiente**. Salida de `gpg --verify`: **pendiente** ([qué subir](notas/evidencias/README.md#verificación-de-la-imagen-de-kali)) |

Los hashes completos están en las tablas de abajo y en la [nota del 2 dic](notas/2026-12-02.md#2-verificación-de-integridad-sha256).

| Campo | Valor |
|---|---|
| Nombre del archivo `.7z` | kali-linux-2026.3-virtualbox-amd64.7z |
| Versión de Kali | 2026.3 |
| Fecha de descarga | 2026-12-02 * |
| Fuente de descarga | https://www.kali.org/get-kali/#kali-virtual-machines |
| SHA256 calculado por mí | 84863C4FA46B2F1B29B152348583C6FB20F68F91971617C0D684E0EB163AAB6D |
| SHA256 oficial (kali.org) | 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d |
| ¿Coinciden? (sí/no) | Sí |

\* Sin confirmar: fecha tomada del plan (2026-12-02: descarga y verificación de Kali). Comprobarla en PowerShell con `(Get-Item .\kali-linux-2026.3-virtualbox-amd64.7z).CreationTime` y quitar el asterisco.

Comando usado en Windows (PowerShell) para calcular el hash:

```powershell
Get-FileHash .\archivo.7z -Algorithm SHA256
```

### Verificación de la firma GPG

El hash de arriba prueba que el `.7z` no está dañado, pero no que sea auténtico: si alguien manipulara la página de descarga, cambiaría el archivo y el hash a la vez. Para comprobar la autenticidad se verifica que el archivo de hashes (`SHA256SUMS`) esté firmado con la llave oficial de Kali, siguiendo la guía [Download Kali Linux Images Securely](https://www.kali.org/docs/introduction/download-images-securely).

Resultado esperado: `gpg: Good signature from "Kali Linux Archive Automatic Signing Key (2025) ..."`. El aviso `WARNING: This key is not certified with a trusted signature!` es normal: solo indica que no has firmado tú esa llave. Lo importante es que la huella que muestra `gpg --fingerprint` coincida con la oficial (pasos completos en la [nota del 2 dic](notas/2026-12-02.md#firma-gpg-del-archivo-de-hashes)).

| Campo | Valor |
|---|---|
| Huella de la llave comprobada | 827C 8569 F251 8CC6 77FE  CA1A ED65 462E C8D5 E4C5 |
| Resultado de `gpg --verify` | Good signature from "Kali Linux Archive Automatic Signing Key (2025) <devel@kali.org>" [unknown] |
| ¿El hash del `.7z` aparece en `SHA256SUMS`? (sí/no) | Sí |
| Fecha de la verificación | 2026-12-07 |

## Demás VMs del laboratorio

Para cada ISO, verifica también la firma GPG del archivo de hashes, como con Kali (Ubuntu publica `SHA256SUMS` y `SHA256SUMS.gpg`). Anota el resultado en la última columna.

| VM | Rol | Imagen / archivo | Versión | Fecha de descarga | SHA256 calculado | SHA256 oficial | ¿Coinciden? | Firma GPG verificada |
|---|---|---|---|---|---|---|---|---|
| pfSense u OPNsense | Firewall (`fw-pfsense`) | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Ubuntu Server LTS | Servidor a defender (`srv-ubuntu`) | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Metasploitable 2 o DVWA | Máquina vulnerable (`vuln-meta2`) | ____ | ____ | ____ | ____ | ____ | ____ | ____ |

## Recursos asignados

| VM | RAM | vCPU | Disco | Adaptadores de red (tipo / red interna) |
|---|---|---|---|---|
| Firewall (`fw-pfsense`) | ____ | ____ | ____ | 1 NAT (em0, WAN) · 2 red interna `lab-atacante` (em1) · 3 red interna `lab-servidores` (em2) · 4 red interna `lab-vulnerable` (em3) · 5 solo-anfitrión, gestión 192.168.56.2 (em4, se crea con `VBoxManage`) |
| Kali (`atacante-kali`) | 4 GB | 2 * | ____ | Ahora: NAT (IP 10.0.2.15, gateway 10.0.2.2). Desde el 9 ene: red interna `lab-atacante` (10.10.10.10) |
| Ubuntu Server (`srv-ubuntu`) | ____ | ____ | ____ | Red interna `lab-servidores` (10.10.20.10) |
| Máquina vulnerable (`vuln-meta2`) | ____ | ____ | ____ | Red interna `lab-vulnerable` (10.10.30.10), nunca NAT ni puente |

\* Sin confirmar: comprobar en Kali con `nproc` y quitar el asterisco. El nombre `atacante-kali` se decidió el 2026-12-07; falta confirmar con `VBoxManage list vms` que la VM ya esté renombrada en VirtualBox.

Las IP y los adaptadores salen del [plan de direccionamiento](direccionamiento.md). El 5.º adaptador del firewall no aparece en la interfaz gráfica de VirtualBox: se crea con la VM apagada con `VBoxManage modifyvm fw-pfsense --nic5 hostonly --hostonlyadapter5 "VirtualBox Host-Only Ethernet Adapter"` (detalle en `direccionamiento.md`).

## Antes de pasar Kali a la red interna (9 ene)

Mientras Kali tenga NAT puede instalar paquetes; en `lab-atacante` solo tendrá salida cuando se activen las reglas 8 y 9 del firewall ([nota del 11 dic](notas/2026-12-11.md#21-reglas-del-firewall)). Antes del cambio:

| Qué | Comando o paso | Estado |
|---|---|---|
| Actualizar Kali | `sudo apt update && sudo apt full-upgrade -y` | _Pendiente_ |
| Hydra (ataque 1, 12 ene) | `sudo apt install hydra -y` (suele venir en Kali; comprobar con `hydra -h`) | _Pendiente_ |
| `ipcalc` | Instalado el 7 dic | Hecho |
| Wireshark | Ya está (se usó el 10 dic) | Hecho |
| Nmap (9 ene) | Viene en Kali; comprobar con `nmap --version` | _Pendiente_ |
| Cambiar la contraseña por defecto | `passwd` (plan del 15 dic) | _Pendiente_ |
| IP fija 10.10.10.10 | Decidir: `nmcli` dentro de Kali o reserva DHCP (*static mapping*) en pfSense | _Decisión pendiente de Diego_ |
| VMs fuera de OneDrive | Están en `C:\VMs\` desde el 9 dic; crear `fw-pfsense` también ahí | Hecho |

