"""Módulo con los distintos medios de pago polimórficos."""

from abc import ABC, abstractmethod


class MetodoPago(ABC):
    """Clase abstracta que define el contrato de cualquier método de pago."""

    @abstractmethod
    def pagar(self, importe: float) -> str:
        """Procesa un pago por el importe indicado."""
        raise NotImplementedError


class Tarjeta(MetodoPago):
    """Método de pago mediante tarjeta bancaria."""

    def __init__(self, numero: str, titular: str, pin: str = "1234") -> None:
        numero_limpio = numero.replace(" ", "")
        if len(numero_limpio) < 4 or not numero_limpio.isdigit():
            raise ValueError("Número de tarjeta inválido.")
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("El PIN debe tener 4 dígitos numéricos.")

        self._numero: str = numero_limpio
        self.titular: str = titular
        self.__pin: str = pin  # Atributo privado mediante name mangling

    @property
    def numero(self) -> str:
        """Oculta los dígitos iniciales de la tarjeta por seguridad."""
        return f"**** **** **** {self._numero[-4:]}"

    def verificar_pin(self, pin_introducido: str) -> bool:
        """Valida el PIN internamente sin exponer el atributo privado."""
        return self.__pin == pin_introducido

    def pagar(self, importe: float) -> str:
        if importe <= 0:
            raise ValueError("El importe a pagar debe ser positivo.")
        return f"Pago de {importe:.2f} € realizado con tarjeta {self.numero} ({self.titular})"


class Transferencia(MetodoPago):
    """Método de pago mediante transferencia bancaria SEPA/IBAN."""

    def __init__(self, iban: str) -> None:
        if not iban or len(iban.strip()) < 10:
            raise ValueError("IBAN no válido.")
        self.iban: str = iban.strip().upper()

    def pagar(self, importe: float) -> str:
        if importe <= 0:
            raise ValueError("El importe a transferir debe ser positivo.")
        return f"Transferencia de {importe:.2f} € enviada a la cuenta {self.iban}"


class PagoEfectivo:
    """Clase independiente sin herencia que cumple el contrato por duck typing."""

    def pagar(self, importe: float) -> str:
        if importe <= 0:
            raise ValueError("El importe en efectivo debe ser positivo.")
        return f"Pago en efectivo registrado por valor de {importe:.2f} €"