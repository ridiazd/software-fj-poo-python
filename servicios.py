"""Servicios polimórficos ofrecidos por Software FJ."""
from abc import abstractmethod
from typing import Dict
from base import EntidadSistema
from excepciones import DatosInvalidosError, ServicioNoDisponibleError
from i18n import GestorIdioma


class Servicio(EntidadSistema):
    """Clase abstracta de servicios con tarifa y disponibilidad."""

    def __init__(self, codigo: str, nombre: str, tarifa_hora: float,
                 disponible: bool, idioma: GestorIdioma) -> None:
        super().__init__(codigo)
        self._idioma = idioma
        self._codigo = codigo.strip()
        self._nombre = nombre.strip()
        self._tarifa_hora = float(tarifa_hora)
        self._disponible = bool(disponible)
        self.validar()

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def tarifa_hora(self) -> float:
        return self._tarifa_hora

    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, valor: bool) -> None:
        self._disponible = bool(valor)

    def validar(self) -> bool:
        if not self._codigo or not self._nombre or self._tarifa_hora <= 0:
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_bad_service"))
        return True

    def comprobar_disponibilidad(self) -> None:
        if not self._disponible:
            raise ServicioNoDisponibleError(self._idioma, self._nombre)

    @abstractmethod
    def calcular_costo(self, duracion: float) -> float:
        raise NotImplementedError

    @abstractmethod
    def descripcion(self) -> str:
        raise NotImplementedError


class ReservaSala(Servicio):
    def calcular_costo(self, duracion: float) -> float:
        self.comprobar_disponibilidad()
        if duracion <= 0:
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_bad_duration"))
        return self.tarifa_hora * duracion + 15000.0

    def descripcion(self) -> str:
        return f"{self.nombre}: {self._idioma.texto('desc_room')}"


class AlquilerEquipo(Servicio):
    def calcular_costo(self, duracion: float) -> float:
        self.comprobar_disponibilidad()
        if duracion <= 0:
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_bad_duration"))
        return self.tarifa_hora * duracion * 1.05

    def descripcion(self) -> str:
        return f"{self.nombre}: {self._idioma.texto('desc_equipment')}"


class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, duracion: float) -> float:
        self.comprobar_disponibilidad()
        if duracion <= 0:
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_bad_duration"))
        return self.tarifa_hora * duracion

    def descripcion(self) -> str:
        return f"{self.nombre}: {self._idioma.texto('desc_advice')}"


class SoporteInfraestructura(Servicio):
    def calcular_costo(self, duracion: float) -> float:
        self.comprobar_disponibilidad()
        if duracion <= 0:
            raise DatosInvalidosError(self._idioma, self._idioma.texto("detail_bad_duration"))
        return self.tarifa_hora * duracion * 1.15

    def descripcion(self) -> str:
        return f"{self.nombre}: {self._idioma.texto('desc_support')}"
