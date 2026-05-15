"""
HashCustodia-CLI
Desarrollado por: CharDev (https://chardev.com.ar)
Proposito: Herramienta de preservacion de evidencia digital estatica.
Garantiza la integridad mediante el calculo de hashes SHA-256 y el registro
de cadena de custodia en base de datos local con marcas de tiempo UTC.
"""

import sqlite3
import hashlib
import os
from datetime import datetime, timezone
from typing import List, Tuple, Optional


class HashCustodiaCLI:
    """
    Clase principal para la gestion de cadena de custodia y preservacion de hash.
    Cumple con los requisitos de analisis forense digital para evidencia estatica.
    """

    def __init__(self, db_path: str = "cadena_custodia.db"):
        self.db_path: str = db_path
        self._inicializar_base_datos()

    def _inicializar_base_datos(self) -> None:
        """
        Crea la base de datos y la tabla de registros si no existen.
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS registros (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre_archivo TEXT NOT NULL,
                        ruta_absoluta TEXT NOT NULL,
                        hash_sha256 TEXT NOT NULL,
                        fecha_hora_utc TEXT NOT NULL
                    )
                """)
                conn.commit()
        except sqlite3.Error as e:
            print(f"Error al inicializar la base de datos: {e}")
            exit(1)

    def calcular_sha256(self, ruta_archivo: str) -> str:
        """
        Calcula el hash SHA-256 de un archivo utilizando lectura por bloques
        para optimizar el uso de memoria en archivos grandes.
        """
        sha256_hash = hashlib.sha256()
        try:
            with open(ruta_archivo, "rb") as f:
                # Lectura en bloques de 8192 bytes
                for byte_block in iter(lambda: f.read(8192), b""):
                    sha256_hash.update(byte_block)
            return sha256_hash.hexdigest()
        except FileNotFoundError:
            raise FileNotFoundError(f"El archivo no existe: {ruta_archivo}")
        except PermissionError:
            raise PermissionError(f"Permisos insuficientes para leer: {ruta_archivo}")
        except Exception as e:
            raise Exception(f"Error inesperado al procesar el archivo: {e}")

    def registrar_evidencia(self, ruta_archivo: str) -> Optional[Tuple[str, str]]:
        """
        Calcula el hash y registra la entrada en la base de datos.
        """
        try:
            ruta_absoluta = os.path.abspath(ruta_archivo)
            nombre_archivo = os.path.basename(ruta_archivo)
            
            if not os.path.isfile(ruta_absoluta):
                print("Error: La ruta especificada no es un archivo valido.")
                return None

            print("Procesando archivo, por favor espere...")
            hash_resultado = self.calcular_sha256(ruta_absoluta)
            fecha_utc = datetime.now(timezone.utc).isoformat()

            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO registros (nombre_archivo, ruta_absoluta, hash_sha256, fecha_hora_utc)
                    VALUES (?, ?, ?, ?)
                """, (nombre_archivo, ruta_absoluta, hash_resultado, fecha_utc))
                conn.commit()

            return hash_resultado, fecha_utc

        except Exception as e:
            print(f"Error durante la preservacion: {e}")
            return None

    def obtener_ultimos_registros(self, limite: int = 10) -> List[Tuple]:
        """
        Recupera los ultimos registros de la base de datos.
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT id, nombre_archivo, hash_sha256, fecha_hora_utc 
                    FROM registros 
                    ORDER BY id DESC 
                    LIMIT ?
                """, (limite,))
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error al consultar la base de datos: {e}")
            return []

    def mostrar_tabla_registros(self) -> None:
        """
        Muestra los registros en formato tabular simple.
        """
        registros = self.obtener_ultimos_registros()
        if not registros:
            print("\nNo hay registros en la cadena de custodia.")
            return

        print("\n" + "-" * 100)
        print(f"{'ID':<5} | {'ARCHIVO':<25} | {'HASH SHA-256':<64} | {'FECHA (UTC)':<25}")
        print("-" * 100)
        
        for reg in registros:
            id_reg, nombre, sha, fecha = reg
            # Truncar nombre si es muy largo para la vista tabular
            nombre_display = (nombre[:22] + "..") if len(nombre) > 24 else nombre
            print(f"{id_reg:<5} | {nombre_display:<25} | {sha:<64} | {fecha[:23]}")
        
        print("-" * 100)

    def ejecutar(self) -> None:
        """
        Bucle principal de la interfaz de consola.
        """
        print(r"""
    __  __           __   ______               __             _        
   / / / /____ _ ___/ /_ / ____/__  __ _____ / /_ ____  ____/ /(_)____ _
  / /_/ // __ `// __  // /    / / / // ___// __// __ \/ __  // // __ `/
 / __  // /_/ // /_/ // /___ / /_/ /(__  )/ /_ / /_/ // /_/ // // /_/ / 
/_/ /_/ \__,_/ \__,_/ \____/ \__,_//____/ \__/ \____/ \__,_//_/ \__,_/  
        """)
        print("Desarrollado por: CharDev | Web: https://chardev.com.ar")
        
        while True:
            print("\n" + "=" * 70)
            print("MENU PRINCIPAL - HashCustodia-CLI")
            print("=" * 70)
            print("[1] Preservar nuevo archivo")
            print("[2] Ver registro de cadena de custodia")
            print("[3] Salir del programa")
            
            opcion = input("\nSeleccione una opcion: ").strip()

            if opcion == "1":
                ruta = input("Ingrese la ruta absoluta o relativa del archivo: ").strip()
                if not ruta:
                    print("Error: La ruta no puede estar vacia.")
                    continue
                
                resultado = self.registrar_evidencia(ruta)
                if resultado:
                    h, f = resultado
                    print("\nRegistro exitoso:")
                    print(f"Hash SHA-256: {h}")
                    print(f"Timestamp UTC: {f}")

            elif opcion == "2":
                self.mostrar_tabla_registros()

            elif opcion == "3":
                print("Cerrando programa. Sesion finalizada.")
                break
            else:
                print("Opcion no valida. Intente de nuevo.")


if __name__ == "__main__":
    app = HashCustodiaCLI()
    app.ejecutar()
