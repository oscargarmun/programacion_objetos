"""Módulo de servicios y lógica de negocio del sistema de pagos."""

from .auditoria import Auditoria
from .modelos import Cuenta


class ProcesadorPagos:
    """Orquesta los cobros sobre una cuenta registrando cada evento en auditoría."""

    def __init__(self, cuenta: Cuenta, auditoria: Auditoria) -> None:
        self.cuenta: Cuenta = cuenta
        self.auditoria: Auditoria = auditoria

    def cobrar(self, metodo, importe: float) -> str:
        """Ejecuta un cobro usando polimorfismo y actualiza el saldo encapsulado."""
        if importe <= 0:
            self.auditoria.registrar(
                f"INTENTO FALLIDO ({self.cuenta.titular}): importe inválido ({importe:.2f} €)"
            )
            raise ValueError("El importe del cobro debe ser mayor que cero.")

        if importe > self.cuenta.disponible():
            self.auditoria.registrar(
                f"COBRO RECHAZADO ({self.cuenta.titular}): saldo insuficiente para {importe:.2f} €"
            )
            raise ValueError(
                f"Fondos insuficientes. Disponible: {self.cuenta.disponible():.2f} €, "
                f"solicitado: {importe:.2f} €"
            )

        # Polimorfismo / Duck Typing: no se comprueba el tipo de 'metodo'
        confirmacion: str = metodo.pagar(importe)

        # Actualización del saldo a través de la propiedad encapsulada
        if self.cuenta.saldo >= importe:
            self.cuenta.saldo -= importe
        else:
            # Caso CuentaPremium haciendo uso de su línea de crédito
            restante = importe - self.cuenta.saldo
            self.cuenta.saldo = 0.0
            self.cuenta.limite_credito -= restante

        self.auditoria.registrar(
            f"COBRO EXITOSO ({self.cuenta.titular}): {confirmacion} | "
            f"Saldo restante: {self.cuenta.saldo:.2f} €"
        )
        return confirmacion