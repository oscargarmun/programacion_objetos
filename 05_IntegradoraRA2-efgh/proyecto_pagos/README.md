# Sistema Modular de Pagos (`pagos_app`)

Práctica integradora correspondiente a los criterios **e), f), g) y h)** del **RA2** de Programación Orientada a Objetos en Python.

## Estructura del proyecto

```text
proyecto_pagos/
├── pagos_app/
│   ├── __init__.py       # Reexportaciones y definición de __all__
│   ├── modelos.py        # Jerarquía Cuenta -> CuentaPremium y encapsulación
│   ├── metodos_pago.py   # Clase abstracta MetodoPago, subclases y duck typing
│   ├── auditoria.py      # Gestor de contexto Auditoria (__enter__ / __exit__)
│   └── servicios.py      # ProcesadorPagos con imports relativos
├── main.py               # Script principal con pruebas manuales
└── README.md             # Documentación del proyecto