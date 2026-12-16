# Evidencias de las notas de sesión

Capturas y salidas de comandos que respaldan lo escrito en las notas. Nombre de cada archivo: `AAAA-MM-DD-tema.ext`, con la fecha de la nota a la que pertenece.

| Archivo | Nota | Qué prueba | Estado |
|---|---|---|---|
| [`2026-12-02-snapshot.png`](2026-12-02-snapshot.png) | [2 dic](../2026-12-02.md#4-snapshot) | Snapshot `limpia-recien-importada` de la VM de Kali. | Subida |
| [`2026-12-02-sha256-kali.png`](2026-12-02-sha256-kali.png) | [2 dic](../2026-12-02.md#2-verificación-de-integridad-sha256) | El SHA256 calculado del `.7z` de Kali coincide con el oficial. | Subida |
| [`2026-12-07-gpg-verify-kali.png`](2026-12-07-gpg-verify-kali.png) | [2 dic](../2026-12-02.md#firma-gpg-del-archivo-de-hashes) | La firma de `SHA256SUMS` es de la llave oficial de Kali y el hash del `.7z` está en él. | Subida |
| `2026-12-07-gpg-verify-kali.txt` | [2 dic](../2026-12-02.md#firma-gpg-del-archivo-de-hashes) | Lo mismo en texto, con la salida de `gpg --fingerprint`. | **Pendiente** |
| [`2026-12-04-reporte-anonimo.txt`](2026-12-04-reporte-anonimo.txt) | [4 dic](../2026-12-04.md) | Salida del pipeline top 5 de IP con intentos fallidos (anonimizada). | Subida |
| [`2026-12-10-icmp.png`](2026-12-10-icmp.png) | [10 dic](../2026-12-10.md#21-ping-icmp) | Captura de Wireshark con el filtro `icmp` (`ping -c 4 kali.org`). | Subida |
| [`2026-12-10-dns.png`](2026-12-10-dns.png) | [10 dic](../2026-12-10.md#22-dns) | Captura con el filtro `dns` (`dig kali.org`). La IP del DNS del proveedor está tapada. | Subida |
| [`2026-12-10-handshake-http.png`](2026-12-10-handshake-http.png) | [10 dic](../2026-12-10.md#23-el-handshake-de-tcp) | Captura con el filtro `tcp.flags.syn == 1 \|\| http` (`curl -I http://example.com`). | Subida |
| [`2026-12-10-tls.png`](2026-12-10-tls.png) | [10 dic](../2026-12-10.md#24-http-frente-a-https) | Captura con el filtro `tls` (`curl -I https://example.com`): Client Hello con SNI y datos cifrados. | Subida |
| [`2026-12-12-nmap-st.png`](2026-12-12-nmap-st.png) | [12 dic](../2026-12-12.md#33-análisis-con-wireshark) | `nmap -sT -p 22`: SYN, SYN/ACK, ACK y RST/ACK. | Subida |
| [`2026-12-12-nmap-ss.png`](2026-12-12-nmap-ss.png) | [12 dic](../2026-12-12.md#33-análisis-con-wireshark) | `sudo nmap -sS -p 22`: SYN, SYN/ACK y RST. | Subida |
| [`2026-12-12-nmap-syn.png`](2026-12-12-nmap-syn.png) | [12 dic](../2026-12-12.md#33-análisis-con-wireshark) | `nmap -p 1-1000`: SYN a muchos puertos y sus respuestas RST/ACK. | Subida |
| [`2026-12-14-hash-iso-ubuntu.png`](2026-12-14-hash-iso-ubuntu.png) | [14 dic](../2026-12-14.md) | `Get-FileHash` SHA256 de `ubuntu-26.04.1-live-server-amd64.iso` (solo el hash calculado). | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-hostnamectl.png`](2026-12-14-hostnamectl.png) | [14 dic](../2026-12-14.md#31-configuración-del-servidor) | `hostnamectl`: el servidor se llama `srv-ubuntu`. | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-ip-a.png`](2026-12-14-ip-a.png) | [14 dic](../2026-12-14.md#31-configuración-del-servidor) | `ip a` en srv-ubuntu: IP de `enp0s3`. | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-ssh-status.png`](2026-12-14-ssh-status.png) | [14 dic](../2026-12-14.md#31-configuración-del-servidor) | `systemctl status ssh`: SSH `active (running)`. | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-auth-accepted.png`](2026-12-14-auth-accepted.png) | [14 dic](../2026-12-14.md#33-iniciar-conexión-ssh-desde-kali) | `grep "Accepted" /var/log/auth.log`: el inicio de sesión SSH desde Kali quedó registrado. | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-nginx-status.png`](2026-12-14-nginx-status.png) | [14 dic](../2026-12-14.md#34-servidor-web-con-nginx) | `systemctl status nginx` (la captura muestra `inactive (dead)`; ver C48). | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-ss-puertos.png`](2026-12-14-ss-puertos.png) | [14 dic](../2026-12-14.md#34-servidor-web-con-nginx) | `ss -tuln \| grep -E ':22\|:80'`: solo escucha el 22 (nginx detenido; ver C48). | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-nginx-access-log.png`](2026-12-14-nginx-access-log.png) | [14 dic](../2026-12-14.md#34-servidor-web-con-nginx) | `tail /var/log/nginx/access.log`: peticiones de `curl` y un escaneo de `nmap` con respuestas 200. | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |
| [`2026-12-14-snapshot-srv-ubuntu.png`](2026-12-14-snapshot-srv-ubuntu.png) | [14 dic](../2026-12-14.md#35-snapshot) | Snapshot `base-instalada.` de srv-ubuntu (15/12/2026, 7:14 p. m.). | **Pendiente** ([C47](../../../correcciones/correcciones.md#c47)) |

## Verificación de la imagen de Kali

Resumen en [`docs/vms.md`](../../vms.md#resumen-de-la-verificación).

| Archivo | SHA256 calculado | SHA256 oficial | Resultado | Firma GPG |
|---|---|---|---|---|
| `kali-linux-2026.3-virtualbox-amd64.7z` | `84863C4FA46B2F1B29B152348583C6FB20F68F91971617C0D684E0EB163AAB6D` | `84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d` | Coinciden | OK (7 dic) |

Qué falta subir a esta carpeta:

1. **`2026-12-07-gpg-verify-kali.txt`**: la salida de la terminal de Kali al correr `gpg --fingerprint`, `gpg --verify SHA256SUMS.gpg SHA256SUMS` y el `grep -i` del hash. Se puede guardar directo con:

   ```bash
   { gpg --fingerprint 827C8569F2518CC677FECA1AED65462EC8D5E4C5; gpg --verify SHA256SUMS.gpg SHA256SUMS; grep -i 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d SHA256SUMS; } > 2026-12-07-gpg-verify-kali.txt 2>&1
   ```

   (`gpg --verify` escribe su resultado en la salida de errores, por eso va `2>&1`.)

## Antes de subir una captura

Sube el archivo de imagen a esta carpeta y enlázalo con su ruta (`evidencias/AAAA-MM-DD-tema.png`); si la pegas en el editor de GitHub, queda fuera del repositorio.

Antes de subir una captura, tapa datos que no deban ser públicos (usuario de Windows en la ruta, IP públicas, IP del DNS del proveedor).
