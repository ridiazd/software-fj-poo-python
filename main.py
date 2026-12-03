"""Punto de entrada: selección de idioma y 15 simulaciones resistentes a errores."""
from clientes import ClienteParticular, ClienteCorporativo
from excepciones import (
    ErrorSistemaFJ, DatosInvalidosError, ServicioNoDisponibleError,
    ReservaInvalidaError, CalculoInconsistenteError, OperacionNoPermitidaError,
)
from gestor import GestorOperacionesFJ, MonitorAuditoriaLogs
from i18n import GestorIdioma
from reservas import Reserva, LiquidacionServicio
from servicios import ReservaSala, AlquilerEquipo, AsesoriaEspecializada, SoporteInfraestructura


def ejecutar_simulaciones(idioma: GestorIdioma) -> None:
    auditoria = MonitorAuditoriaLogs(idioma)
    gestor = GestorOperacionesFJ(idioma, auditoria)
    correctas = 0
    errores = 0
    ejecutadas = 0

    def registrar_resultado(numero: int, descripcion: str, accion) -> object:
        nonlocal correctas, errores, ejecutadas
        ejecutadas += 1
        print("\n" + idioma.texto("simulation", number=numero, description=descripcion))
        try:
            resultado = accion()
        except Exception as error:
            errores += 1
            auditoria.registrar_error(error)
            print(idioma.texto("controlled_error", detail=str(error)))
            return None
        else:
            # La rama ELSE acredita que la operación terminó sin excepción.
            correctas += 1
            detalle = str(resultado) if resultado is not None else "OK"
            auditoria.registrar_evento(detalle)
            print(idioma.texto("success", detail=detalle))
            return resultado

    particular = ClienteParticular(
        "1020304050", "Laura Méndez", "laura@example.com", idioma
    )
    corporativo = ClienteCorporativo(
        "9001234567", "Carlos Ríos", "carlos@empresa.com",
        "Tecnología Andina", "900123456-1", 10.0, idioma
    )

    sala = ReservaSala("SR-01", idioma.texto("service_room"), 80000, True, idioma)
    equipo = AlquilerEquipo("EQ-01", idioma.texto("service_equipment"), 45000, True, idioma)
    asesoria = AsesoriaEspecializada("AS-01", idioma.texto("service_advice"), 120000, True, idioma)
    soporte = SoporteInfraestructura("SI-01", idioma.texto("service_support"), 95000, True, idioma)

    # 1. Alta válida de cliente particular.
    registrar_resultado(1, "Alta válida de cliente particular" if idioma.idioma == "es" else "Valid individual customer", lambda: (gestor.registrar_cliente(particular), particular.descripcion())[1])

    # 2. Alta válida de cliente corporativo.
    registrar_resultado(2, "Alta válida de cliente corporativo" if idioma.idioma == "es" else "Valid corporate customer", lambda: (gestor.registrar_cliente(corporativo), corporativo.descripcion())[1])

    # 3. Alta inválida de cliente: correo mal formado (try/except).
    def cliente_invalido():
        try:
            ClienteParticular("123", "Sin correo", "correo-invalido", idioma)
        except DatosInvalidosError as error:
            raise error
    registrar_resultado(3, "Alta inválida de cliente" if idioma.idioma == "es" else "Invalid customer registration", cliente_invalido)

    # 4-7. Alta de los cuatro servicios especializados.
    registrar_resultado(4, "Registro de reserva de sala" if idioma.idioma == "es" else "Register room service", lambda: (gestor.registrar_servicio(sala), sala.descripcion())[1])
    registrar_resultado(5, "Registro de alquiler de equipo" if idioma.idioma == "es" else "Register equipment rental", lambda: (gestor.registrar_servicio(equipo), equipo.descripcion())[1])
    registrar_resultado(6, "Registro de asesoría" if idioma.idioma == "es" else "Register consulting service", lambda: (gestor.registrar_servicio(asesoria), asesoria.descripcion())[1])
    registrar_resultado(7, "Registro de soporte de infraestructura" if idioma.idioma == "es" else "Register infrastructure support", lambda: (gestor.registrar_servicio(soporte), soporte.descripcion())[1])

    # 8. Servicio inválido: tarifa no positiva.
    registrar_resultado(8, "Creación de servicio inválido" if idioma.idioma == "es" else "Invalid service creation", lambda: ReservaSala("BAD", "Servicio defectuoso", 0, True, idioma))

    # 9. Reserva correcta y confirmación.
    def crear_confirmar():
        reserva = Reserva("RS-001", corporativo, sala, 2, idioma)
        gestor.crear_reserva(reserva)
        reserva.confirmar()
        return idioma.texto("reservation_confirmed", code=reserva.codigo)
    registrar_resultado(9, "Reserva válida y confirmación" if idioma.idioma == "es" else "Valid reservation and confirmation", crear_confirmar)

    # 10. Liquidación por objeto Reserva: descuento corporativo, IVA y recargo.
    def liquidar():
        reserva = gestor.obtener_reserva("RS-001")
        liquidacion = LiquidacionServicio(reserva, idioma)
        total = liquidacion.calcular(reserva, recargo=5.0)
        return liquidacion.resumen() + f" Total={total:.2f}"
    registrar_resultado(10, "Liquidación con IVA, descuento y recargo" if idioma.idioma == "es" else "Billing with VAT, discount and surcharge", liquidar)

    # 11. Variante sobrecargada por tarifa base numérica.
    def liquidar_tarifa():
        liquidacion = LiquidacionServicio(gestor.obtener_reserva("RS-001"), idioma)
        total = liquidacion.calcular(100000.0, descuento=5.0, recargo=8.0)
        return f"Total={total:.2f}"
    registrar_resultado(11, "Sobrecarga por tarifa base" if idioma.idioma == "es" else "Overload using base amount", liquidar_tarifa)

    # 12. Indisponibilidad con encadenamiento de excepciones.
    def reserva_no_disponible():
        servicio = SoporteInfraestructura("OFF-01", "Servicio temporalmente suspendido", 50000, False, idioma)
        reserva = Reserva("RS-OFF", particular, servicio, 1, idioma)
        try:
            reserva.confirmar()
        except ServicioNoDisponibleError as err:
            # Encadenamiento explícito: la excepción de reserva conserva la causa original.
            raise ReservaInvalidaError(idioma, idioma.texto("detail_unavailable_reservation")) from err
    registrar_resultado(12, "Reserva fallida por indisponibilidad" if idioma.idioma == "es" else "Unavailable service reservation", reserva_no_disponible)

    # 13. Cancelación válida: try/except/else.
    def cancelar_reserva():
        reserva = Reserva("RS-002", particular, equipo, 1, idioma)
        gestor.crear_reserva(reserva)
        try:
            reserva.cancelar()
        except ReservaInvalidaError:
            raise
        else:
            return idioma.texto("reservation_cancelled", code=reserva.codigo)
    registrar_resultado(13, "Cancelación válida" if idioma.idioma == "es" else "Valid cancellation", cancelar_reserva)

    # 14. Operación prohibida.
    registrar_resultado(14, "Operación administrativa prohibida" if idioma.idioma == "es" else "Forbidden administrative operation", gestor.operacion_administrativa_prohibida)

    # 15. Cálculo inválido para comprobar el control de inconsistencias.
    def calculo_invalido():
        liquidacion = LiquidacionServicio(gestor.obtener_reserva("RS-001"), idioma)
        return liquidacion.calcular(-1000.0, descuento=10)
    registrar_resultado(15, "Cálculo inconsistente" if idioma.idioma == "es" else "Inconsistent billing calculation", calculo_invalido)

    print("\n" + idioma.texto("summary_title"))
    print(idioma.texto("total", value=ejecutadas))
    print(idioma.texto("success_count", value=correctas))
    print(idioma.texto("error_count", value=errores))
    print(idioma.texto("clients", value=len(gestor.clientes)))
    print(idioma.texto("services", value=len(gestor.servicios)))
    print(idioma.texto("reservations", value=len(gestor.reservas)))

    # try/finally: el cierre de auditoría se ejecuta incluso si falla el resumen.
    try:
        if ejecutadas != 15:
            raise RuntimeError("La batería no completó las 15 simulaciones.")
        estado = idioma.texto("stable")
    except Exception as error:
        auditoria.registrar_error(error)
        estado = idioma.texto("unstable")
    finally:
        auditoria.cerrar()
        print(idioma.texto("audit_closed"))
    print(estado)


def main() -> None:
    try:
        opcion = input(GestorIdioma().texto("language_prompt")).strip()
    except EOFError:
        opcion = "1"
    if opcion not in ("1", "2"):
        print(GestorIdioma().texto("invalid_language"))
        opcion = "1"
    idioma = GestorIdioma.desde_opcion(opcion)
    print("\n" + idioma.texto("app_title"))
    print(idioma.texto("starting"))
    ejecutar_simulaciones(idioma)


if __name__ == "__main__":
    main()
