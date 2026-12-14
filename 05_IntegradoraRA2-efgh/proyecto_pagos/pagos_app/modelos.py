"""Módulo de modelos de dominio para cuentas bancarias."""


class Cuenta:
    """Representa una cuenta bancaria básica con saldo encapsulado."""

    def __init__(self, titular: str, saldo_inicial: float = 0.0) -> None:
        if not titular or not titular.strip():
            raise ValueError("El titular de la cuenta es obligatorio.")
        self.titular: str = titular.strip()
        self._saldo: float = 0.0
        self.saldo = saldo_inicial  # Delega la validación en el setter

    @property
    def saldo(self) -> float:
        """Devuelve el saldo actual de la cuenta."""
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float) -> None:
        """Asigna un nuevo saldo validando que nunca sea negativo."""
        if valor < 0:
            raise ValueError("El saldo de una cuenta básica no puede ser negativo.")
        self._saldo = float(valor)

    def disponible(self) -> float:
        """Devuelve el importe máximo disponible para operar."""
        return self._saldo

    @classmethod
    def from_dict(cls, datos: dict) -> "Cuenta":
        """Constructor alternativo desde un diccionario."""
        return cls(
            titular=datos["titular"],
            saldo_inicial=datos.get("saldo_inicial", 0.0),
        )

    def __str__(self) -> str:
        return f"Cuenta de {self.titular} | Saldo: {self.saldo:.2f} €"


class CuentaPremium(Cuenta):
    """Subclase de Cuenta que incorpora una línea de crédito adicional."""

    def __init__(
        self,
        titular: str,
        saldo_inicial: float = 0.0,
        limite_credito: float = 500.0,
    ) -> None:
        super().__init__(titular, saldo_inicial)
        if limite_credito < 0:
            raise ValueError("El límite de crédito no puede ser negativo.")
        self._limite_credito: float = float(limite_credito)

    @property
    def limite_credito(self) -> float:
        """Devuelve el límite de crédito autorizado."""
        return self._limite_credito

    @limite_credito.setter
    def limite_credito(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("El límite de crédito no puede ser negativo.")
        self._limite_credito = float(valor)

    def disponible(self) -> float:
        """Devuelve la suma del saldo actual y el límite de crédito."""
        return self._saldo + self._limite_credito

    @classmethod
    def from_dict(cls, datos: dict) -> "CuentaPremium":
        """Constructor alternativo desde diccionario que respeta la subclase."""
        return cls(
            titular=datos["titular"],
            saldo_inicial=datos.get("saldo_inicial", 0.0),
            limite_credito=datos.get("limite_credito", 500.0),
        )

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} (Premium | Crédito: {self.limite_credito:.2f} €)"