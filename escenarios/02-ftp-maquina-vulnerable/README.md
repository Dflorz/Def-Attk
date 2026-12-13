# Escenario 2: FTP en la máquina vulnerable (15 ene)

Formato: objetivo → ataque → detección → mitigación → verificación (igual que el [escenario 1](../01-fuerza-bruta-ssh/)).

## Decisión pendiente de Diego

Antes de cerrar las reglas del firewall hay que decidir el escenario, porque cambia los puertos que necesita la regla 6 de la [nota del 11 dic](../../docs/notas/2026-12-11.md#23-decisiones-pendientes-de-diego):

| Opción | Qué necesita en el firewall |
|---|---|
| Fuerza bruta o inicio de sesión anónimo en FTP | 21/TCP y el rango de puertos del modo pasivo de vsftpd (pfSense no trae ayudante de FTP) |
| Puerta trasera de vsftpd 2.3.4 (Metasploitable 2) | 21/TCP para activarla y 6200/TCP, donde escucha la shell |
| Cualquier payload *reverse* | Una regla temporal que deje a 10.10.30.10 conectarse a Kali, porque la regla 15 bloquea todo lo que inicia la red vulnerable |

Escenario elegido: _pendiente de Diego_.
