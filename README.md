# HashCustodia-CLI

```
    __  __           __   ______               __             _        
   / / / /____ _ ___/ /_ / ____/__  __ _____ / /_ ____  ____/ /(_)____ _
  / /_/ // __ `// __  // /    / / / // ___// __// __ \/ __  // // __ `/
 / __  // /_/ // /_/ // /___ / /_/ /(__  )/ /_ / /_/ // /_/ // // /_/ / 
/_/ /_/ \__,_/ \__,_/ \____/ \__,_//____/ \__/ \____/ \__,_//_/ \__,_/  
```

## Descripción

HashCustodia-CLI es una herramienta de línea de comandos (CLI) multiplataforma diseñada para la preservación de evidencia estática. Su función principal es garantizar la integridad de los archivos digitales mediante el cálculo de hashes SHA-256 y el registro automatizado de la cadena de custodia en una base de datos SQLite local, incluyendo marcas de tiempo en formato UTC (ISO 8601).

## Casos de Uso

Esta herramienta está orientada a:
- Investigadores forenses digitales.
- Peritos informáticos.
- Profesionales del derecho y Legal-Tech.
- Administradores de sistemas que requieran validar el principio de inalterabilidad de la prueba digital.

## Instalación y Uso

Siga estos pasos para desplegar la herramienta en su sistema:

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/HashCustodia-CLI.git
   ```
   (Reemplace "tu-usuario" por su nombre de usuario en GitHub).

2. Acceder al directorio del proyecto:
   ```bash
   cd HashCustodia-CLI
   ```

3. Ejecutar el script:
   - En Linux/macOS:
     ```bash
     python3 main.py
     ```
   - En Windows:
     ```bash
     python main.py
     ```

Al iniciar el script, se desplegará un menú interactivo completamente en español para procesar los archivos.

## Licencia y Limitación de Responsabilidad (Disclaimer)

> AVISO LEGAL Y ÉTICO (DISCLAIMER):
> Este software ha sido desarrollado por CharDev (https://chardev.com.ar) con fines estrictamente educativos, académicos y para la práctica legítima de la informática forense y el peritaje digital.
> El código se distribuye bajo la Licencia MIT, lo que permite su copia, clonación, modificación y distribución. Sin embargo, el autor original NO asume ninguna responsabilidad por el uso indebido, despliegue en entornos no autorizados, o modificaciones (forks) realizadas por terceros con fines ilícitos o maliciosos.
> La utilización de esta herramienta para procesar evidencia digital debe realizarse en estricto cumplimiento del Código Procesal Penal aplicable a la jurisdicción del usuario y bajo los lineamientos de la norma ISO/IEC 27037. El usuario final es el único responsable de garantizar que el uso de este software no vulnere la privacidad de terceros ni constituya un acceso indebido a sistemas informáticos.
