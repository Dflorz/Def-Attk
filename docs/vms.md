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

### Verificación de la firma GPG

El hash de arriba prueba que el `.7z` no está dañado, pero no que sea auténtico: si alguien manipulara la página de descarga, cambiaría el archivo y el hash a la vez. Para comprobar la autenticidad se verifica que el archivo de hashes (`SHA256SUMS`) esté firmado con la llave oficial de Kali, siguiendo la guía [Download Kali Linux Images Securely](https://www.kali.org/docs/introduction/download-images-securely).

En Kali:

```bash
# 1. Importar la llave oficial de Kali
wget -q -O - https://archive.kali.org/archive-key.asc | gpg --import

# 2. Comprobar la huella: debe ser 827C 8569 F251 8CC6 77FE  CA1A ED65 462E C8D5 E4C5
gpg --fingerprint 827C8569F2518CC677FECA1AED65462EC8D5E4C5

# 3. Descargar el archivo de hashes y su firma de la carpeta de la versión 2026.3
wget -q https://cdimage.kali.org/kali-2026.3/SHA256SUMS{.gpg,}

# 4. Verificar la firma
gpg --verify SHA256SUMS.gpg SHA256SUMS

# 5. Comprobar que el hash del .7z está en el archivo firmado
grep -i 84863c4fa46b2f1b29b152348583c6fb20f68f91971617c0d684e0eb163aab6d SHA256SUMS
```

Resultado esperado: `gpg: Good signature from "Kali Linux Archive Automatic Signing Key (2025) ..."`. El aviso `WARNING: This key is not certified with a trusted signature!` es normal: solo indica que no has firmado tú esa llave. Lo importante es que la huella del paso 2 coincida.

| Campo | Valor |
|---|---|
| Huella de la llave comprobada | ____ |
| Resultado de `gpg --verify` | ____ (pegar la línea `Good signature`) |
| ¿El hash del `.7z` aparece en `SHA256SUMS`? (sí/no) | ____ |
| Fecha de la verificación | ____ |

> Si el `.7z` no aparece en el `SHA256SUMS` de `kali-2026.3/`, busca el `SHA256SUMS` de la carpeta desde la que se descargó la imagen de VM y repite los pasos 3 a 5 con él.

## Demás VMs del laboratorio

Para cada ISO, verifica también la firma GPG del archivo de hashes, como con Kali (Ubuntu publica `SHA256SUMS` y `SHA256SUMS.gpg`). Anota el resultado en la última columna.

| VM | Rol | Imagen / archivo | Versión | Fecha de descarga | SHA256 calculado | SHA256 oficial | ¿Coinciden? | Firma GPG verificada |
|---|---|---|---|---|---|---|---|---|
| pfSense u OPNsense | Firewall | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Ubuntu Server LTS | Servidor a defender | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Metasploitable 2 o DVWA | Máquina vulnerable | ____ | ____ | ____ | ____ | ____ | ____ | ____ |

## Recursos asignados

| VM | RAM | vCPU | Disco | Adaptadores de red (tipo / red interna) |
|---|---|---|---|---|
| Firewall | ____ | ____ | ____ | ____ |
| Kali (VM `proyecto`) | 4 GB | 2 * | ____ | NAT (IP 10.0.2.15, gateway 10.0.2.2) |
| Ubuntu Server | ____ | ____ | ____ | ____ |
| Máquina vulnerable | ____ | ____ | ____ | ____ |

\* Valor de la nota del 2 dic, por confirmar.
