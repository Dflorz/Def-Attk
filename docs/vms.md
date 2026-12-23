# Máquinas virtuales e ISOs del laboratorio

## Entorno

| Campo | Valor |
|---|---|
| Sistema anfitrión | Windows |
| Versión de VirtualBox | 7.2.8 r173730 (Qt6.8.0 on windows) |
| Extension Pack instalado | No |

## Kali Linux (imagen de VM)

Se descargó la imagen de VM ya hecha para VirtualBox (archivo `.7z`), no la ISO de instalación. El hash corresponde a ese `.7z`.

> **Analogía:** la ISO es la caja de piezas con el manual para armar el mueble tú mismo; la imagen de VM (`.7z`) es el mueble ya armado, solo hay que descomprimirlo y abrirlo en VirtualBox.

### Resumen de la verificación

| Archivo | SHA256 calculado | SHA256 oficial | Resultado | Firma GPG de `SHA256SUMS` | Evidencia |
|---|---|---|---|---|---|
| `kali-linux-2026.3-virtualbox-amd64.7z` | `84863c4f…163aab6d` | `84863c4f…163aab6d` | Coinciden (2026-12-02) | OK: `Good signature`, verificada el 2026-12-07 | [Captura de `Get-FileHash`](notas/evidencias/2026-12-02-sha256-kali.png). [Captura de `gpg --verify`](notas/evidencias/2026-12-07-gpg-verify-kali.png); salida en texto: **pendiente** ([qué subir](notas/evidencias/README.md#verificación-de-la-imagen-de-kali)) |

Los hashes completos están en las tablas de abajo y en la [nota del 2 dic](notas/2026-12-02.md#2-verificación-de-integridad-sha256).

| Campo | Valor |
|---|---|
| Nombre del archivo `.7z` | kali-linux-2026.3-virtualbox-amd64.7z |
| Versión de Kali | 2026.3 |
| Fecha de descarga | 2026-12-02 |
| Fuente de descarga | https://www.kali.org/get-kali/#kali-virtual-machines |
| SHA256 calculado por mí | 84863C4FA46B2F1B29B152348583C6FB20F68F91971617C0D684E0EB163AAB6D |
| SHA256 oficial (kali.org) | 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d |
| ¿Coinciden? (sí/no) | Sí |

### Verificación de la firma GPG

El hash de arriba prueba que el `.7z` no está dañado, pero no que sea auténtico: si alguien manipulara la página de descarga, cambiaría el archivo y el hash a la vez. Para comprobar la autenticidad se verifica que el archivo de hashes (`SHA256SUMS`) esté firmado con la llave oficial de Kali, siguiendo la guía [Download Kali Linux Images Securely](https://www.kali.org/docs/introduction/download-images-securely).

> **Analogía:** el hash SHA256 es la huella dactilar del archivo: si cambia un solo bit, la huella es otra. La firma GPG es el sello de notaría sobre la lista de huellas (`SHA256SUMS`): prueba que esa lista la escribió Kali y no otra persona. La huella de la llave es como el número de cédula del notario: se compara con la publicada oficialmente para saber que el sello es del notario real.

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
| OPNsense (elegido el 22 dic) | Firewall (`fw-pfsense`) | `OPNsense-26.7-dvd-amd64.iso.bz2` | 26.7 | Pendiente: se descargó la imagen `vga` ([C62](../correcciones/correcciones.md#c62)) | Pendiente | `95cafedda6d5b22ce832e249dc2309110fbee19f813ad78cf28bb3d387186bfb` | Pendiente | Pendiente |
| Ubuntu Server LTS | Servidor a defender (`srv-ubuntu`) | `ubuntu-26.04.1-live-server-amd64.iso` | 26.04.1 LTS | 2026-12-14 | `CC8A95CD…A117F1D927` | `cc8a95cd…a117f1d927` ([detalle](#ubuntu-server-srv-ubuntu)) | Sí | Sí, 2026-12-21 ([detalle](#verificación-de-la-firma-gpg-1)) |
| Metasploitable 2 | Máquina vulnerable (`vuln-meta2`) | `metasploitable-linux-2.0.0.zip` | 2.0.0 | 2026-12-20 | `2AE8788E95273EEE87BD379A250D86EC52F286FA7FE84773A3A8F6524085A1FF` | `2ae8788e95273eee87bd379a250d86ec52f286fa7fe84773a3a8f6524085a1ff` ([nota 19 dic](notas/2026-12-19.md#4-descargas-para-enero)) | Sí | Pendiente |

> **Corrección (revisión del 21 dic):** la fecha de descarga de Ubuntu estaba vacía (`____`) en esta tabla. Se copió la que anotaste en la [tabla de detalle](#ubuntu-server-srv-ubuntu) (14/12/2026) para que las dos tablas digan lo mismo.

## Ubuntu Server (`srv-ubuntu`)

ISO de instalación de Ubuntu Server 26.04.1 LTS (64 bits). Los datos oficiales se consultaron el 2026-12-15 y los de la ISO descargada los completó Diego.

> **Corrección (revisión del 21 dic):** antes decía "lo que queda en `____` lo completa Diego sobre su ISO descargada". Ya no queda ningún campo vacío en esta sección, así que la frase dejó de ser cierta.

| Campo | Valor |
|---|---|
| Nombre del archivo | `ubuntu-26.04.1-live-server-amd64.iso` |
| Versión | 26.04.1 LTS |
| Fuente de descarga | https://releases.ubuntu.com/26.04.1/ |
| Archivo de hashes oficial | https://releases.ubuntu.com/26.04.1/SHA256SUMS (firma: https://releases.ubuntu.com/26.04.1/SHA256SUMS.gpg) |
| Fecha de consulta del hash oficial | 2026-12-15 |
| SHA256 oficial (releases.ubuntu.com) | cc8a95cde20f6ced61a322420de00f10cc3c90ced545daa46cb9c1a117f1d927 |
| Fecha de descarga | 14/12/2026 9:28:48 |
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

| Campo | Valor |
|---|---|
| Huella de la llave comprobada | 8439 38DF 228D 22F7 B374  2BC0 D94A A3F0 EFE2 1092 (coincide con la de la guía oficial) |
| Resultado de `gpg --verify` | Good signature from "Ubuntu CD Image Automatic Signing Key (2012) <cdimage@ubuntu.com>" [unknown] (firma hecha el 2026-08-27 con la llave RSA 843938DF228D22F7B3742BC0D94AA3F0EFE21092) |
| ¿El hash de la ISO aparece en `SHA256SUMS`? (sí/no) | Sí: línea `cc8a95cde20f6ced61a322420de00f10cc3c90ced545daa46cb9c1a117f1d927 *ubuntu-26.04.1-live-server-amd64.iso`, igual al hash calculado arriba |
| Fecha de la verificación | 2026-12-21 |

## Recursos asignados

| VM | RAM | vCPU | Disco | Adaptadores de red (tipo / red interna) |
|---|---|---|---|---|
| Firewall (`fw-pfsense`) | ____ | ____ | ____ | 1 NAT (em0, WAN) · 2 red interna `lab-atacante` (em1) · 3 red interna `lab-servidores` (em2) · 4 red interna `lab-vulnerable` (em3) · 5 solo-anfitrión, gestión 192.168.56.2 (em4, se crea con `VBoxManage`) |
| Kali (`atacante`) | 4 GB | 2 | 80 GB | Ahora: NAT (IP 10.0.2.15, gateway 10.0.2.2). Desde el 9 ene: red interna `lab-atacante` (10.10.10.10) |
| Ubuntu Server (`srv-ubuntu`) | 2 GB | 2 | 25 GB | Red interna `lab-servidores` (10.10.20.10) |
| Máquina vulnerable (`vuln-meta2`) | ____ | ____ | ____ | Red interna `lab-vulnerable` (10.10.30.10), nunca NAT ni puente |

Las IP y los adaptadores salen del [plan de direccionamiento](direccionamiento.md). El 5.º adaptador del firewall no aparece en la interfaz gráfica de VirtualBox: se crea con la VM apagada con `VBoxManage modifyvm fw-pfsense --nic5 hostonly --hostonlyadapter5 "VirtualBox Host-Only Ethernet Adapter"` (detalle en `direccionamiento.md`).

> **Analogía:** una vCPU es un cajero que le prestas a la VM de los que tiene tu PC: con 2 vCPU atiende dos filas a la vez, pero esos cajeros se comparten con el anfitrión y con las demás VMs.

> **Analogía:** los tipos de adaptador son formas de conectar una casa a la calle. **NAT** es salir por la portería del edificio (VirtualBox): sales a Internet, pero desde fuera nadie te ve. **Red interna** es un pasillo privado entre apartamentos: solo se ven las VMs conectadas al mismo nombre de red y el PC anfitrión no entra. **Solo-anfitrión** es un intercomunicador entre la VM y el PC: se hablan entre ellos, pero no salen a Internet.

## Antes de pasar Kali a la red interna (9 ene)

Mientras Kali tenga NAT puede instalar paquetes; en `lab-atacante` solo tendrá salida cuando se activen las reglas 8 y 9 del firewall ([nota del 11 dic](notas/2026-12-11.md#21-reglas-del-firewall)). Antes del cambio:

| Qué | Comando o paso | Estado |
|---|---|---|
| Actualizar Kali | `sudo apt update && sudo apt full-upgrade -y` | Hecho |
| Hydra (ataque 1, 12 ene) | `sudo apt install hydra -y` (suele venir en Kali; comprobar con `hydra -h`) | Hecho |
| `ipcalc` | Instalado el 7 dic | Hecho |
| Wireshark | Ya está (se usó el 10 dic) | Hecho |
| Nmap (9 ene) | Viene en Kali; comprobar con `nmap --version` | Hecho |
| Cambiar la contraseña por defecto | `passwd` | Hecho |
| IP fija 10.10.10.10 | Decidir: `nmcli` dentro de Kali o reserva DHCP (*static mapping*) en pfSense | Se decide administrar el firewall desde una red aparte |
| VMs fuera de OneDrive | Están en `C:\VMs\` desde el 9 dic; crear `fw-pfsense` también ahí | Hecho |

