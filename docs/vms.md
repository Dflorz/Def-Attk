# Máquinas virtuales e ISOs del laboratorio

## Entorno

| Campo | Valor |
|---|---|
| Sistema anfitrión | Windows |
| Versión de VirtualBox | 7.2.8 r173730 (Qt6.8.0 on windows) |
| Extension Pack instalado | No |

## Kali Linux (imagen de VM)

Se descargó la imagen de VM ya hecha para VirtualBox (archivo `.7z`), no la ISO de instalación. El hash corresponde a ese `.7z`.

### Resumen de la verificación

| Archivo | SHA256 calculado | SHA256 oficial | Resultado | Firma GPG de `SHA256SUMS` | Evidencia |
|---|---|---|---|---|---|
| `kali-linux-2026.3-virtualbox-amd64.7z` | `84863c4f…163aab6d` | `84863c4f…163aab6d` | Coinciden (2026-12-02) | OK: `Good signature`, verificada el 2026-12-07 | [Captura de `Get-FileHash`](notas/evidencias/2026-12-02-sha256-kali.png). [Captura de `gpg --verify`](notas/evidencias/2026-12-07-gpg-verify-kali.png); salida en texto: **pendiente** ([qué subir](notas/evidencias/README.md#verificación-de-la-imagen-de-kali)) |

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
| Ubuntu Server LTS | Servidor a defender (`srv-ubuntu`) | `ubuntu-26.04.1-live-server-amd64.iso` | 26.04.1 LTS | ____ | `CC8A95CD…A117F1D927` | `cc8a95cd…a117f1d927` ([detalle](#ubuntu-server-srv-ubuntu)) | Sí | Sí, 2026-12-21 ([detalle](#verificación-de-la-firma-gpg-1)) |
| Metasploitable 2 o DVWA | Máquina vulnerable (`vuln-meta2`) | ____ | ____ | ____ | ____ | ____ | ____ | ____ |

## Ubuntu Server (`srv-ubuntu`)

ISO de instalación de Ubuntu Server 26.04.1 LTS (64 bits). Los datos oficiales se consultaron el 2026-12-15; lo que queda en `____` lo completa Diego sobre su ISO descargada.

| Campo | Valor |
|---|---|
| Nombre del archivo | `ubuntu-26.04.1-live-server-amd64.iso` |
| Versión | 26.04.1 LTS |
| Fuente de descarga | https://releases.ubuntu.com/26.04.1/ |
| Archivo de hashes oficial | https://releases.ubuntu.com/26.04.1/SHA256SUMS (firma: https://releases.ubuntu.com/26.04.1/SHA256SUMS.gpg) |
| Fecha de consulta del hash oficial | 2026-12-15 |
| SHA256 oficial (releases.ubuntu.com) | cc8a95cde20f6ced61a322420de00f10cc3c90ced545daa46cb9c1a117f1d927 |
| Fecha de descarga | ____ |
| SHA256 calculado por mí | CC8A95CDE20F6CED61A322420DE00F10CC3C90CED545DAA46CB9C1A117F1D927 ([captura](notas/evidencias/2026-12-14-hash-iso-ubuntu.png)) |
| ¿Coinciden? (sí/no) | Sí |

### Verificar el hash (Windows, PowerShell)

En la carpeta donde quedó la ISO:

```powershell
Get-FileHash .\ubuntu-26.04.1-live-server-amd64.iso -Algorithm SHA256
```

PowerShell muestra el hash en mayúsculas y el oficial está en minúsculas; da igual, se comparan los caracteres. Para compararlo sin leerlo a ojo:

```powershell
(Get-FileHash .\ubuntu-26.04.1-live-server-amd64.iso -Algorithm SHA256).Hash -eq "cc8a95cde20f6ced61a322420de00f10cc3c90ced545daa46cb9c1a117f1d927"
```

`True` = coinciden. Copia el hash calculado en la tabla de arriba.

### Verificación de la firma GPG

Igual que con Kali: el hash solo prueba que la ISO no está dañada; la firma de `SHA256SUMS` prueba que la lista de hashes la publicó Ubuntu. Pasos de la guía oficial [How to verify your Ubuntu download](https://ubuntu.com/tutorials/how-to-verify-ubuntu), en Kali o en una terminal con `gpg`:

```bash
# 1. Descargar la lista de hashes y su firma
wget https://releases.ubuntu.com/26.04.1/SHA256SUMS
wget https://releases.ubuntu.com/26.04.1/SHA256SUMS.gpg

# 2. Ver qué llave firmó el archivo
gpg --keyid-format long --verify SHA256SUMS.gpg SHA256SUMS

# 3. Importar esa llave desde el servidor de llaves de Ubuntu
gpg --keyid-format long --keyserver hkp://keyserver.ubuntu.com --recv-keys 0x843938DF228D22F7B3742BC0D94AA3F0EFE21092
#    Si falla (hkp usa el puerto 11371 y muchas redes lo bloquean), bájala por HTTPS (puerto 443):
wget -q -O - "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x843938DF228D22F7B3742BC0D94AA3F0EFE21092" | gpg --import

# 4. Comprobar la huella y repetir la verificación
gpg --fingerprint 0x843938DF228D22F7B3742BC0D94AA3F0EFE21092
gpg --keyid-format long --verify SHA256SUMS.gpg SHA256SUMS

# 5. (Con la ISO en la misma carpeta) comprobar el hash contra la lista firmada
sha256sum -c SHA256SUMS 2>&1 | grep OK
```

Resultado esperado: `gpg: Good signature from "Ubuntu CD Image Automatic Signing Key (2012) <cdimage@ubuntu.com>"` y la huella `8439 38DF 228D 22F7 B374  2BC0 D94A A3F0 EFE2 1092`. El aviso `WARNING: This key is not certified with a trusted signature!` es normal, igual que con Kali. En el paso 5 debe salir `ubuntu-26.04.1-live-server-amd64.iso: OK`.

| Campo | Valor |
|---|---|
| Huella de la llave comprobada | 8439 38DF 228D 22F7 B374  2BC0 D94A A3F0 EFE2 1092 (coincide con la de la guía oficial) |
| Resultado de `gpg --verify` | Good signature from "Ubuntu CD Image Automatic Signing Key (2012) <cdimage@ubuntu.com>" [unknown] (firma hecha el 2026-08-27 con la llave RSA 843938DF228D22F7B3742BC0D94AA3F0EFE21092) |
| ¿El hash de la ISO aparece en `SHA256SUMS`? (sí/no) | Sí: línea `cc8a95cde20f6ced61a322420de00f10cc3c90ced545daa46cb9c1a117f1d927 *ubuntu-26.04.1-live-server-amd64.iso`, igual al hash calculado arriba |
| Fecha de la verificación | 2026-12-21 |

Esta verificación la hizo Claude el 2026-12-21 con los pasos 1 a 4, fuera de tu PC: la llave del paso 3 se importó por HTTPS porque `hkp://` no respondía. El paso 5 no se corrió porque la ISO está en tu PC; en su lugar se comparó tu hash calculado (Get-FileHash, [captura](notas/evidencias/2026-12-14-hash-iso-ubuntu.png)) con la línea de `SHA256SUMS` ya verificada. Para tener tu propia evidencia, repítela en Kali ([C61](../correcciones/correcciones.md#c61)).

Salida del paso 4:

```text
pub   rsa4096 2012-05-11 [SC]
      8439 38DF 228D 22F7 B374  2BC0 D94A A3F0 EFE2 1092
uid           [ unknown] Ubuntu CD Image Automatic Signing Key (2012) <cdimage@ubuntu.com>

gpg: Signature made Thu Aug 27 22:43:09 2026 UTC
gpg:                using RSA key 843938DF228D22F7B3742BC0D94AA3F0EFE21092
gpg: Good signature from "Ubuntu CD Image Automatic Signing Key (2012) <cdimage@ubuntu.com>" [unknown]
gpg: WARNING: This key is not certified with a trusted signature!
gpg:          There is no indication that the signature belongs to the owner.
Primary key fingerprint: 8439 38DF 228D 22F7 B374  2BC0 D94A A3F0 EFE2 1092
```

## Recursos asignados

| VM | RAM | vCPU | Disco | Adaptadores de red (tipo / red interna) |
|---|---|---|---|---|
| Firewall (`fw-pfsense`) | ____ | ____ | ____ | 1 NAT (em0, WAN) · 2 red interna `lab-atacante` (em1) · 3 red interna `lab-servidores` (em2) · 4 red interna `lab-vulnerable` (em3) · 5 solo-anfitrión, gestión 192.168.56.2 (em4, se crea con `VBoxManage`) |
| Kali (`atacante`) | 4 GB | 2 * | ____ | Ahora: NAT (IP 10.0.2.15, gateway 10.0.2.2). Desde el 9 ene: red interna `lab-atacante` (10.10.10.10) |
| Ubuntu Server (`srv-ubuntu`) | ____ | ____ | ____ | Red interna `lab-servidores` (10.10.20.10) |
| Máquina vulnerable (`vuln-meta2`) | ____ | ____ | ____ | Red interna `lab-vulnerable` (10.10.30.10), nunca NAT ni puente |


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

