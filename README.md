# Software FJ — Sistema unificado bilingüe

Aplicación de consola para gestionar clientes, servicios, reservas y liquidaciones con Python 3.12+.

## Requisitos y ejecución

No requiere paquetes externos ni base de datos. Desde esta carpeta:

```bash
python --version
python main.py
```

Seleccione `1` para español o `2` para inglés. La aplicación ejecuta 15 simulaciones y registra eventos y errores en `sistema_fj.log`.

## Arquitectura

- `i18n.py`: textos y selección de idioma.
- `excepciones.py`: jerarquía de errores del dominio.
- `base.py`: contratos abstractos.
- `clientes.py`: clientes particulares y corporativos.
- `servicios.py`: cuatro servicios polimórficos.
- `reservas.py`: estados de reserva y liquidación.
- `gestor.py`: listas en memoria y auditoría.
- `main.py`: orquestación de simulaciones.

Los datos de negocio viven en objetos y listas durante la ejecución. El archivo de texto se utiliza exclusivamente para auditoría.
