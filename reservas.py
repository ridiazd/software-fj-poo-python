"""Reservas y liquidación de servicios."""
from datetime import datetime
from functools import singledispatchmethod
from typing import Optional
from base import EntidadSistema, TransaccionComercial
from clientes import Cliente, ClienteCorporativo
from excepciones import ReservaInvalidaError, CalculoInconsistenteError
from i18n import GestorIdioma
from servicios import Servicio


class EstadoReserva:
    PENDIENTE = "PENDIENTE"
    CONFIRMADA = "CONFIRMADA"
    CANCELADA = "CANCELADA"


class Reserva(EntidadSistema):
    def __init__(self, codigo: str, cliente: Cliente, servicio: Servicio,
                 duracion: float, idioma: GestorIdioma) -> None:
        super().__init__(codigo)
        self._idioma = idioma
        self._codigo = codigo
        self._cliente = cliente
        self._servicio = servicio
        self._duracion = float(duracion)
        self._estado = EstadoReserva.PENDIENTE
        self._creada_en = datetime.now()
        self.validar()

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def servicio(self) -> Servicio:
        return self._servicio

    @property
    def duracion(self) -> float:
        return self._duracion

    @property
    def estado(self) -> EstadoReserva:
        return self._estado

    @property
    def creada_en(self) -> datetime:
        return self._creada_en

    def validar(self) -> bool:
        if not self._codigo or self._duracion <= 0:
            raise ReservaInvalidaError(self._idioma, self._idioma.texto("detail_bad_reservation"))
        if not self._cliente.validar() or not self._servicio.validar():
            raise ReservaInvalidaError(self._idioma, self._idioma.texto("detail_bad_related"))
        return True

    def confirmar(self) -> None:
        if self._estado is not EstadoReserva.PENDIENTE:
            raise ReservaInvalidaError(self._idioma, self._idioma.texto("confirm_only_pending"))
        self._servicio.comprobar_disponibilidad()
        self._estado = EstadoReserva.CONFIRMADA

    def cancelar(self) -> None:
        if self._estado not in (EstadoReserva.PENDIENTE, EstadoReserva.CONFIRMADA):
            raise ReservaInvalidaError(self._idioma, self._idioma.texto("cancel_only_pending"))
        self._estado = EstadoReserva.CANCELADA

    def descripcion(self) -> str:
        return f"{self._codigo}: {self._cliente.nombre} / {self._servicio.nombre} / {self._estado}"


class LiquidacionServicio(TransaccionComercial):
    """Liquidación con despacho por tipo de argumento (sobrecarga Python)."""

    IVA = 0.19

    def __init__(self, reserva: Reserva, idioma: GestorIdioma) -> None:
        self._reserva = reserva
        self._idioma = idioma
        self._subtotal = 0.0
        self._descuento = 0.0
        self._recargo = 0.0
        self._iva = 0.0
        self._total = 0.0

    @property
    def subtotal(self) -> float:
        return self._subtotal

    @property
    def descuento(self) -> float:
        return self._descuento

    @property
    def recargo(self) -> float:
        return self._recargo

    @property
    def iva(self) -> float:
        return self._iva

    @property
    def total(self) -> float:
        return self._total

    @singledispatchmethod
    def calcular(self, base: float, descuento: float = 0.0,
                 recargo: float = 0.0) -> float:
        """Variante general: tarifa base con porcentajes de descuento y recargo."""
        return self._calcular_importes(float(base), float(descuento), float(recargo))

    @calcular.register
    def _(self, reserva: Reserva, descuento: float = 0.0,
          recargo: float = 0.0) -> float:
        """Variante por Reserva: obtiene el costo polimórfico del servicio."""
        base = reserva.servicio.calcular_costo(reserva.duracion)
        if isinstance(reserva.cliente, ClienteCorporativo):
            descuento += reserva.cliente.descuento
        return self._calcular_importes(base, descuento, recargo)

    def _calcular_importes(self, base: float, descuento: float,
                           recargo: float) -> float:
        if base < 0 or descuento < 0 or recargo < 0 or descuento > 100:
            raise CalculoInconsistenteError(self._idioma, self._idioma.texto("invalid_amount"))
        self._subtotal = base
        self._descuento = base * descuento / 100
        self._recargo = base * recargo / 100
        base_neto = base - self._descuento + self._recargo
        self._iva = base_neto * self.IVA
        self._total = base_neto + self._iva
        if self._total < 0:
            raise CalculoInconsistenteError(self._idioma, self._idioma.texto("detail_negative_total"))
        return round(self._total, 2)

    def calcular_total(self) -> float:
        if self._total == 0:
            return self.calcular(self._reserva)
        return round(self._total, 2)

    def resumen(self) -> str:
        return self._idioma.texto(
            "billing", subtotal=self._subtotal, tax=self._iva, total=self._total
        )
