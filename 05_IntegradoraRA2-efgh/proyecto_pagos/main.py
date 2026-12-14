"""Punto de entrada principal para demostrar el sistema de pagos."""

import pagos_app as pa


def main() -> None:
    """Ejecuta baterías de pruebas manuales sobre el sistema de pagos."""
    print("=== 1. CREACIÓN DE CUENTAS (CONSTRUCTORES Y HERENCIA) ===")
    cuenta_basica = pa.Cuenta.from_dict({"titular": "Ana García", "saldo_inicial": 200.0})
    cuenta_vip = pa.CuentaPremium.from_dict(
        {"titular": "Carlos Ruiz", "saldo_inicial": 100.0, "limite_credito": 300.0}
    )
    print(cuenta_basica)
    print(cuenta_vip)

    print("\n=== 2. PRUEBA DE ENCAPSULACIÓN Y VALIDACIONES ===")
    try:
        cuenta_basica.saldo = -50.0
    except ValueError as err:
        print(f"Validación de saldo negativo correcta: {err}")

    tarjeta = pa.Tarjeta("4532015112830366", "Ana García", pin="9876")
    print(f"Número enmascarado: {tarjeta.numero}")
    print(f"Verificación PIN correcta: {tarjeta.verificar_pin('9876')}")

    print("\n=== 3. COBROS POLIMÓRFICOS Y DUCK TYPING CON GESTOR DE CONTEXTO ===")
    with pa.Auditoria("registro_operaciones.log") as log:
        procesador_ana = pa.ProcesadorPagos(cuenta_basica, log)

        # Distintos objetos con interfaz pagar() (herencia y duck typing)
        metodos = [
            tarjeta,
            pa.Transferencia("ES9121000418450200051332"),
            pa.PagoEfectivo(),  # No hereda de MetodoPago (duck typing)
        ]

        for metodo in metodos:
            resultado = procesador_ana.cobrar(metodo, 40.0)
            print(f" -> {resultado}")

        print(f"Estado final cuenta básica: {cuenta_basica}")

        # Uso de CuentaPremium con crédito
        procesador_vip = pa.ProcesadorPagos(cuenta_vip, log)
        print(" ->", procesador_vip.cobrar(pa.PagoEfectivo(), 250.0))
        print(f"Estado final cuenta premium: {cuenta_vip}")

    print("\n=== 4. CIERRE DETERMINISTA ANTE EXCEPCIÓN ===")
    try:
        with pa.Auditoria("registro_operaciones.log") as log:
            procesador_error = pa.ProcesadorPagos(cuenta_basica, log)
            # Intentar cobrar más del saldo disponible (80.0 €)
            procesador_error.cobrar(tarjeta, 500.0)
    except ValueError as err:
        print(f"Excepción capturada tras cerrar auditoría con éxito: {err}")


if __name__ == "__main__":
    main()