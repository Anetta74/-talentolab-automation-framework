#Proyecto de Automatización - Talento Tech

Automatización de pruebas funcionales sobre la página web: //http: Saucedo.com/ utilizando 
**Python** **Seleium** y **Pytest** 
Este proyecto tiene como objetivo automatizar pruebas de UI y de API para el sitio SauceDemo.com y Regres.in

El Proyecto Incluye:
- Prueba de login (exitosas y fallidas)
- Prueba de navegación de catálogo
- Prueba del Carrito

## Requisitos Previos
- Python 3 o superior
- Pytest
_ Selenium
- Webdriver
- Logging
- Faker
- CSV/jSON
- Request
- Navegador Chrome Versión 143.0.7499.41 (Build oficial) (64 bits)
- Sistema Operativo Windows 11 (25H2) 64 BIT

### Reportes y Logs
El proyecto genera dos tipos principales de resultados durante la ejecución de las pruebas: reporte HTML , capturas de pantalla , archivo de log
### Reporte HTLM
Se genera un reporte HTML detallado con el nombre de  reporte.html en la carpeta raiz del proyecto
Logs de ejecución
También se genera un log con información detallada de toda la ejecución de las pruebas en la siguiente ubicación:  logs/suite.log
### Capturas de Pantalla
Ejecutar todas las pruebas
Para iniciar la ejecución de las pruebas debes ejecutar la siguiente linea

python -m run_test.py
Como interpretar los reportes ?
Al ejecutar run_test.py , se generar un archivo HTML en la carpeta raíz.
El reporte incluye:
Lista estado de cada prueba La duración de cada test Las capturas de pantalla para pruebas fallidas
Pruebas incluidas
Login exitoso y fallido
Login exitoso y fallido faker
Comportamiento de la pagina de inventario
Comportamiento de la pagina del carrito
API (Regres): GET users, POST créate user , DELETE user, validaciones de códigos HTTP , validación de estructura JSON ,debido a implementaciones nuevas del sitio Regres.in se tuvo que crear un API KEY personalizada.
Manejo de datos de prueba
En la carpeta datos se incluyen archivos como:
data_login_csv -> datos de usuarios validos o invalidos -productos.json-> datos de productos para validación

### Conclusión
Este proyecto ofrece una estructura organizada y escalable para automatizar pruebas de API utilizando Python y Pytest. Incluye un flujo simple de ejecución mediante run_test.py , generación automática de reporte HTML facilitando el análisis de las pruebas.

La arquitectura del proyecto esta pensada para agregar nuevos casos de prueba y configuraciones sin modificar el nucleo del proyecto, manteniendo buenas practicas y permitiendo su escabilidad en el tiempo.
Desarrolladores de herramientas open-source utilizadas
