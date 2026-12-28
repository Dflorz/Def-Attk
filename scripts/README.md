# Scripts

Scripts en Python de la etapa 2. Solo se usan contra las VMs propias del laboratorio.

| Script | Descripción |
|---|---|
| `practica_variables.py` | Práctica de variables, tipos (`str`, `int`, `bool`, `float`) y f-strings ([nota 21 dic](../docs/notas/2026-12-21.md#2-variables-y-tipos)). |
| `clasificar_puerto.py` | Pide un puerto y su estado de Nmap, y dice qué tipo de puerto es y qué significa el estado ([nota 21 dic](../docs/notas/2026-12-21.md#3-condicionales)). |
| `lista_puertos.py` | Recorre una lista de puertos con `for`, los cuenta y agrega uno al final ([nota 22 dic](../docs/notas/2026-12-22.md#1-listas-y-bucles)). |
| `servicios.py` | Relaciona cada puerto con su servicio usando un diccionario y `.get()` ([nota 22 dic](../docs/notas/2026-12-22.md#2-diccionarios)). |
| `resumen_escaneo.py` | Muestra los puertos abiertos de un escaneo y cuenta cuántos hay por estado ([nota 22 dic](../docs/notas/2026-12-22.md#3-reto-resumen-de-un-escaneo)). |
| `funciones.py` | Valida puertos y busca su servicio con dos funciones, `es_valido()` y `nombre_servicio()` ([nota 23 dic](../docs/notas/2026-12-23.md#1-funciones)). |
| `leer_escaneo.py` | Lee `escaneo_ejemplo.txt`, muestra cada puerto y guarda los abiertos en `abiertos.txt`. Se ejecuta desde la carpeta `scripts/` ([nota 23 dic](../docs/notas/2026-12-23.md#2-archivos)). |
| `escaner_puertos.py` | Escáner de puertos TCP (v1 el 28 dic, v2 con argparse y timeout el 29 dic). |
| `analizador_logs.py` | Analizador de logs: top 5 de IP con intentos fallidos (2 ene). |

## Requisitos

## Uso

## Ejemplos
