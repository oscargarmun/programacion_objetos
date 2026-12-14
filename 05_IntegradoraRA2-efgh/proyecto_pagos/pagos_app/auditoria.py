"""Módulo de auditoría mediante gestor de contexto."""

from datetime import datetime
from typing import Optional, TextIO


class Auditoria:
    """Gestor de contexto para registrar operaciones en un fichero de log."""

    def __init__(self, ruta_fichero: str = "auditoria_pagos.log") -> None:
        self.ruta_fichero: str = ruta_fichero
        self._fichero: Optional[TextIO] = None

    def __enter__(self) -> "Auditoria":
        self._fichero = open(self.ruta_fichero, "a", encoding="utf-8")
        self.registrar("SESIÓN DE AUDITORÍA INICIADA")
        return self

    def registrar(self, mensaje: str) -> None:
        """Escribe una línea con marca de tiempo en el log abierto."""
        if self._fichero is None or self._fichero.closed:
            raise RuntimeError("El fichero de auditoría no está abierto. Use 'with'.")
        marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._fichero.write(f"[{marca_tiempo}] {mensaje}\n")
        self._fichero.flush()

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        if self._fichero is not None and not self._fichero.closed:
            if exc_type is not None:
                self.registrar(f"SESIÓN INTERRUMPIDA POR ERROR ({exc_type.__name__}): {exc_val}")
            else:
                self.registrar("SESIÓN DE AUDITORÍA CERRADA CORRECTAMENTE")
            self._fichero.close()
        self._fichero = None
        # Devuelve False para no silenciar excepciones ocurridas dentro del bloque with
        return False

    def __del__(self) -> None:
        """Red de seguridad: avisa y cierra si el programador olvidó usar 'with'."""
        fichero = getattr(self, "_fichero", None)
        if fichero is not None and not fichero.closed:
            print(
                f"[AVISO] El fichero '{self.ruta_fichero}' fue cerrado por __del__. "
                "Utilice siempre el gestor de contexto 'with'."
            )
            try:
                fichero.close()
            except Exception:
                pass
            self._fichero = None