"""Modelo de clientes particulares y corporativos."""
import re
from typing import Optional
from base import EntidadSistema
from excepciones import DatosInvalidosError
from i18n import GestorIdioma


class Cliente(EntidadSistema):
    """Cliente base con datos privados y propiedades controladas."""

    def __init__(self, documento: str, nombre: str, correo: str,
                 idioma: GestorIdioma) -> None:
        super().__init__(documento)
        self._idioma = idioma
        self._documento = documento.strip()
        self._nombre = nombre.strip()
        self._correo = correo.strip().lower()
        self.validar()

    @property
    def documento(self) -> str:
        return self._documento

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def correo(self) -> str:
        return self._correo

    @property
    def tipo(self) -> str:
        return "cliente"

    def validar(self) -> bool:
        if len(self._documento) < 5 or not self._nombre:
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_bad_customer"))
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", self._correo):
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_bad_email"))
        return True

    def descripcion(self) -> str:
        return f"{self._nombre} ({self._documento})"


class ClienteParticular(Cliente):
    @property
    def tipo(self) -> str:
        return "particular"


class ClienteCorporativo(Cliente):
    def __init__(self, documento: str, nombre: str, correo: str, empresa: str,
                 nit: str, descuento: float, idioma: GestorIdioma) -> None:
        self._empresa = empresa.strip()
        self._nit = nit.strip()
        self._descuento = float(descuento)
        super().__init__(documento, nombre, correo, idioma)
        if not self._empresa or not re.fullmatch(r"[0-9]{8,12}(-[0-9])?", self._nit):
            raise DatosInvalidosError(idioma, idioma.texto("detail_bad_company"))
        if not 0 <= self._descuento <= 30:
            raise DatosInvalidosError(idioma, idioma.texto("detail_bad_discount"))

    @property
    def empresa(self) -> str:
        return self._empresa

    @property
    def nit(self) -> str:
        return self._nit

    @property
    def descuento(self) -> float:
        return self._descuento

    @property
    def tipo(self) -> str:
        return "corporativo"
