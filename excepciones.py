"""Excepciones de dominio de Software FJ."""
from i18n import GestorIdioma


class ErrorSistemaFJ(Exception):
    """Excepción base traducible de la aplicación."""

    def __init__(self, clave: str, idioma: GestorIdioma, **datos: object) -> None:
        self.clave = clave
        self.idioma = idioma
        self.datos = datos
        super().__init__(idioma.texto(clave, **datos))


class DatosInvalidosError(ErrorSistemaFJ):
    def __init__(self, idioma: GestorIdioma, detalle: str) -> None:
        super().__init__("invalid_data", idioma, detail=detalle)


class ServicioNoDisponibleError(ErrorSistemaFJ):
    def __init__(self, idioma: GestorIdioma, detalle: str) -> None:
        super().__init__("service_unavailable", idioma, detail=detalle)


class ReservaInvalidaError(ErrorSistemaFJ):
    def __init__(self, idioma: GestorIdioma, detalle: str) -> None:
        super().__init__("invalid_reservation", idioma, detail=detalle)


class CalculoInconsistenteError(ErrorSistemaFJ):
    def __init__(self, idioma: GestorIdioma, detalle: str) -> None:
        super().__init__("calculation_error", idioma, detail=detalle)


class OperacionNoPermitidaError(ErrorSistemaFJ):
    def __init__(self, idioma: GestorIdioma) -> None:
        super().__init__("forbidden", idioma)
