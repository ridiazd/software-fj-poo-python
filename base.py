"""Clases abstractas compartidas por las entidades y transacciones."""
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any


class EntidadSistema(ABC):
    """Base abstracta con identidad, fecha de creación y validación."""

    def __init__(self, identificador: str) -> None:
        self._identificador = identificador
        self._creado_en = datetime.now()

    @property
    def identificador(self) -> str:
        return self._identificador

    @property
    def creado_en(self) -> datetime:
        return self._creado_en

    @abstractmethod
    def validar(self) -> bool:
        """Valida el estado interno de la entidad."""

    @abstractmethod
    def descripcion(self) -> str:
        """Devuelve una descripción legible."""


class TransaccionComercial(ABC):
    """Contrato abstracto para operaciones que producen un importe."""

    @abstractmethod
    def calcular_total(self) -> float:
        """Calcula el importe final de una transacción."""

    @abstractmethod
    def resumen(self) -> str:
        """Devuelve el resumen de la transacción."""
