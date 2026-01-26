"""
Tarea: Constructores y Destructores en Python
Autor: (Tu nombre)
Descripción:
- Se demuestra el uso de __init__ (constructor) y __del__ (destructor).
- La clase maneja un recurso real: un archivo de log.
- El destructor intenta cerrar el archivo si quedó abierto.
"""

from datetime import datetime


class RegistroSesiones:
    """
    Clase que representa un "registro de sesiones" y guarda eventos en un archivo.

    CONSTRUCTOR (__init__):
    - Inicializa atributos (ruta del archivo, nombre de usuario, estado).
    - Abre un recurso (archivo) para escribir logs.

    DESTRUCTOR (__del__):
    - Se ejecuta cuando el objeto se destruye (cuando ya no hay referencias a él).
    - Intenta liberar recursos: cerrar el archivo si sigue abierto.

    Nota: __del__ NO es 100% confiable para manejo de recursos críticos.
    Por buenas prácticas, se recomienda cerrar con un método explícito (cerrar()).
    """

    def __init__(self, usuario: str, ruta_log: str = "sesiones.log"):
        # Atributos inicializados por el constructor
        self.usuario = usuario
        self.ruta_log = ruta_log
        self.activo = True

        # "Recurso" que se abre: archivo en modo append
        self._archivo = open(self.ruta_log, "a", encoding="utf-8")

        self._escribir(f"INICIO de sesión de {self.usuario}")
        print(f"[OK] Constructor ejecutado: sesión iniciada para {self.usuario}")

    def _escribir(self, mensaje: str) -> None:
        """Escribe una línea en el archivo de log con fecha y hora."""
        if self._archivo and not self._archivo.closed:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self._archivo.write(f"{fecha} - {mensaje}\n")
            self._archivo.flush()

    def registrar_accion(self, accion: str) -> None:
        """Registra una acción del usuario."""
        if not self.activo:
            raise RuntimeError("No se puede registrar acciones: la sesión está cerrada.")

        self._escribir(f"{self.usuario}: {accion}")
        print(f"[LOG] {self.usuario}: {accion}")

    def cerrar(self) -> None:
        """
        Cierre explícito (buena práctica).
        - Cierra el archivo y marca la sesión como inactiva.
        """
        if self.activo:
            self._escribir(f"CIERRE de sesión de {self.usuario}")
            self.activo = False

        if self._archivo and not self._archivo.closed:
            self._archivo.close()

        print(f"[OK] Sesión cerrada manualmente para {self.usuario}")

    def __del__(self):
        """
        Destructor:
        - Se intenta ejecutar cuando el objeto se destruye.
        - Si el archivo quedó abierto, lo cierra.
        """
        try:
            # Si la sesión seguía activa, registramos cierre automático
            if getattr(self, "activo", False):
                self._escribir(f"CIERRE AUTOMÁTICO (destructor) de {self.usuario}")
                self.activo = False

            # Cerrar archivo si aún está abierto
            archivo = getattr(self, "_archivo", None)
            if archivo and not archivo.closed:
                archivo.close()

            # Evita prints excesivos, pero sirve para demostrar el destructor
            print(f"[INFO] Destructor ejecutado: recursos liberados para {getattr(self, 'usuario', 'desconocido')}")
        except Exception:
            # Nunca lances excepciones desde __del__
            pass


def main():
    print("=== DEMO: constructores y destructores ===")

    # 1) Se crea un objeto: se ejecuta __init__ automáticamente
    sesion = RegistroSesiones("Andres")

    # 2) Usamos el objeto
    sesion.registrar_accion("Abrí el sistema")
    sesion.registrar_accion("Guardé un archivo")
    sesion.registrar_accion("Cerré una ventana")

    # 3) Cierre manual (buena práctica)
    sesion.cerrar()

    # 4) Forzamos que el objeto quede sin referencias para que pueda ejecutarse __del__
    #    (En muchos casos, aquí sí verás el mensaje del destructor)
    del sesion

    print("=== Fin de la demo ===")


if __name__ == "__main__":
    main()
