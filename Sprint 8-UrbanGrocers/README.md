# Proyecto de Automatización de API - Creación de Kits Urban Grocers

Este proyecto contiene la suite de pruebas automatizadas para validar la creación de kits de usuario en la API de Urban Grocers. Evalúa los límites del campo `name` utilizando datos válidos e inválidos basados en una lista de comprobación de 9 casos de prueba.

## Requisitos Previos
* Python 3.x instalado.
* Conexión a la plataforma TripleTen para obtener el servidor activo.

## Instalación de Dependencias
Instala los paquetes necesarios ejecutando el siguiente comando en tu terminal:
```bash
pip install requests pytest
```

## Configuración antes de ejecutar
Abre el archivo `configuration.py` y reemplaza el valor de `URL_SERVICE` con la URL de tu contenedor asignado en el Sprint.

## Instrucciones para Ejecutar las Pruebas
Para correr la suite de pruebas completa, ejecuta la siguiente línea de comandos desde la raíz del proyecto:
```bash
pytest create_kit_name_kit_test.py
```

*Nota: Es esperado que algunas pruebas fallen (FAILED) debido a discrepancias o bugs existentes entre la documentación y el comportamiento real del backend analizado.*
