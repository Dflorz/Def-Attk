# Evidencias de las notas de sesión

Capturas y salidas de comandos que respaldan lo escrito en las notas. Nombre de cada archivo: `AAAA-MM-DD-tema.ext`, con la fecha de la nota a la que pertenece.

| Archivo | Nota | Qué prueba | Estado |
|---|---|---|---|
| [`2026-12-02-snapshot.png`](2026-12-02-snapshot.png) | [2 dic](../2026-12-02.md#4-snapshot) | Snapshot `limpia-recien-importada` de la VM de Kali. | Subida |
| `2026-12-02-sha256-kali.png` | [2 dic](../2026-12-02.md#2-verificación-de-integridad-sha256) | El SHA256 calculado del `.7z` de Kali coincide con el oficial. | **Pendiente** |
| `2026-12-07-gpg-verify-kali.txt` | [2 dic](../2026-12-02.md#firma-gpg-del-archivo-de-hashes) | La firma de `SHA256SUMS` es de la llave oficial de Kali y el hash del `.7z` está en él. | **Pendiente** |
| [`2026-12-04-reporte-anonimo.txt`](2026-12-04-reporte-anonimo.txt) | [4 dic](../2026-12-04.md) | Salida del pipeline top 5 de IP con intentos fallidos (anonimizada). | Subida |
| `2026-12-10-icmp.png` | [10 dic](../2026-12-10.md#21-ping-icmp) | Captura de Wireshark con el filtro `icmp` (`ping -c 4 kali.org`). | **Pendiente** (hoy solo está como imagen de GitHub, fuera del repo) |
| `2026-12-10-dns.png` | [10 dic](../2026-12-10.md#22-dns) | Captura con el filtro `dns` (`dig kali.org`). Antes de subirla, comprueba que no se ve la IP del DNS de tu proveedor. | **Pendiente** (imagen de GitHub, fuera del repo) |
| `2026-12-10-handshake-http.png` | [10 dic](../2026-12-10.md#23-el-handshake-de-tcp) | Captura con el filtro `tcp.flags.syn == 1 \|\| http` (`curl -I http://example.com`). | **Pendiente** (imagen de GitHub, fuera del repo) |
| `2026-12-10-tls.png` | [10 dic](../2026-12-10.md#24-http-frente-a-https) | Captura con el filtro `tls` (`curl -I https://example.com`): Client Hello con SNI y datos cifrados. | **Pendiente** (imagen de GitHub, fuera del repo) |

## Verificación de la imagen de Kali

Resumen en [`docs/vms.md`](../../vms.md#resumen-de-la-verificación).

| Archivo | SHA256 calculado | SHA256 oficial | Resultado | Firma GPG |
|---|---|---|---|---|
| `kali-linux-2026.3-virtualbox-amd64.7z` | `84863C4FA46B2F1B29B152348583C6FB20F68F91971617C0D684E0EB163AAB6D` | `84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d` | Coinciden | OK (7 dic) |

Qué falta subir a esta carpeta:

1. **`2026-12-02-sha256-kali.png`**: captura de PowerShell con `Get-FileHash ... -Algorithm SHA256` y el hash en pantalla. Si ya no la tienes, vuelve a correr el comando sobre el `.7z` y captura el resultado (anota en la nota que se repitió el día que lo hagas).
2. **`2026-12-07-gpg-verify-kali.txt`**: la salida de la terminal de Kali al correr `gpg --fingerprint`, `gpg --verify SHA256SUMS.gpg SHA256SUMS` y el `grep -i` del hash. Se puede guardar directo con:

   ```bash
   { gpg --fingerprint 827C8569F2518CC677FECA1AED65462EC8D5E4C5; gpg --verify SHA256SUMS.gpg SHA256SUMS; grep -i 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d SHA256SUMS; } > 2026-12-07-gpg-verify-kali.txt 2>&1
   ```

   (`gpg --verify` escribe su resultado en la salida de errores, por eso va `2>&1`.)

## Capturas de Wireshark del 10 dic

Las 4 capturas de la nota del 10 dic están como enlaces `user-attachments` de GitHub, fuera del repositorio, y no se pueden descargar desde aquí. Para guardarlas: abre la nota en GitHub, clic derecho en cada imagen → Guardar imagen como, ponle el nombre de la tabla y súbela a esta carpeta. Después, en la nota, se puede cambiar cada `src` por la ruta `evidencias/2026-12-10-....png`.

Antes de subir una captura, tapa datos que no deban ser públicos (usuario de Windows en la ruta, IP públicas, IP del DNS del proveedor).
