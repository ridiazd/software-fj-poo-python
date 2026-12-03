"""Controladores en memoria y monitor de auditoría."""
import logging
from typing import List
from clientes import Cliente
from servicios import Servicio
from reservas import Reserva
from excepciones import DatosInvalidosError, OperacionNoPermitidaError
from i18n import GestorIdioma


class MonitorAuditoriaLogs:
    """Registra eventos simultáneamente en consola y en sistema_fj.log."""

    def __init__(self, idioma: GestorIdioma, archivo: str = "sistema_fj.log") -> None:
        self._idioma = idioma
        self._cerrado = False
        self._logger = logging.getLogger(f"software_fj_{idioma.idioma}")
        self._logger.setLevel(logging.INFO)
        self._logger.propagate = False
        if not self._logger.handlers:
            formato = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
            archivo_handler = logging.FileHandler(archivo, encoding="utf-8")
            consola_handler = logging.StreamHandler()
            archivo_handler.setFormatter(formato)
            consola_handler.setFormatter(formato)
            self._logger.addHandler(archivo_handler)
            self._logger.addHandler(consola_handler)
        self.registrar_evento(self._idioma.texto("audit_start"))

    @property
    def cerrado(self) -> bool:
        return self._cerrado

    def registrar_evento(self, mensaje: str) -> None:
        if self._cerrado:
            raise OperacionNoPermitidaError(self._idioma)
        self._logger.info("%s | %s", self._idioma.texto("audit_event"), mensaje)

    def registrar_error(self, error: Exception) -> None:
        if self._cerrado:
            return
        self._logger.exception(
            "%s | %s", self._idioma.texto("audit_error"), str(error),
            exc_info=(type(error), error, error.__traceback__)
        )

    def cerrar(self) -> None:
        if not self._cerrado:
            self.registrar_evento(self._idioma.texto("audit_end"))
            for handler in tuple(self._logger.handlers):
                handler.flush()
                handler.close()
                self._logger.removeHandler(handler)
            self._cerrado = True


class GestorOperacionesFJ:
    """Administra listas internas; no persiste datos de negocio en archivos."""

    def __init__(self, idioma: GestorIdioma, auditoria: MonitorAuditoriaLogs) -> None:
        self._idioma = idioma
        self._auditoria = auditoria
        self._clientes: List[Cliente] = []
        self._servicios: List[Servicio] = []
        self._reservas: List[Reserva] = []

    @property
    def clientes(self) -> tuple:
        return tuple(self._clientes)

    @property
    def servicios(self) -> tuple:
        return tuple(self._servicios)

    @property
    def reservas(self) -> tuple:
        return tuple(self._reservas)

    def registrar_cliente(self, cliente: Cliente) -> None:
        if any(c.documento == cliente.documento for c in self._clientes):
            raise DatosInvalidosError(self._idioma, self._idioma.texto("duplicate_client"))
        cliente.validar()
        self._clientes.append(cliente)
        self._auditoria.registrar_evento(self._idioma.texto("client_created", name=cliente.nombre))

    def registrar_servicio(self, servicio: Servicio) -> None:
        if any(s.codigo == servicio.codigo for s in self._servicios):
            raise DatosInvalidosError(self._idioma, self._idioma.texto("duplicate_service"))
        servicio.validar()
        self._servicios.append(servicio)
        self._auditoria.registrar_evento(self._idioma.texto("service_created", name=servicio.nombre))

    def crear_reserva(self, reserva: Reserva) -> None:
        if not any(c.documento == reserva.cliente.documento for c in self._clientes):
            raise DatosInvalidosError(self._idioma, self._idioma.texto("missing_client"))
        if not any(s.codigo == reserva.servicio.codigo for s in self._servicios):
            raise DatosInvalidosError(self._idioma, self._idioma.texto("missing_service"))
        if any(r.codigo == reserva.codigo for r in self._reservas):
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_duplicate_reservation"))
        self._reservas.append(reserva)
        self._auditoria.registrar_evento(
            self._idioma.texto("reservation_created",
                               code=reserva.codigo, client=reserva.cliente.nombre)
        )

    def obtener_reserva(self, codigo: str) -> Reserva:
        for reserva in self._reservas:
            if reserva.codigo == codigo:
                return reserva
        raise DatosInvalidosError(self._idioma, f"reserva inexistente: {codigo}")

    def operacion_administrativa_prohibida(self) -> None:
        raise OperacionNoPermitidaError(self._idioma)
