"""Internacionalización de la aplicación Software FJ."""
from typing import Dict


_TEXTOS: Dict[str, Dict[str, str]] = {
    "es": {
        "app_title": "SISTEMA INTEGRAL SOFTWARE FJ",
        "language_prompt": "Seleccione el idioma / Select language:\n[1] Español\n[2] English\nOpción: ",
        "invalid_language": "Selección no válida. Se utilizará español.",
        "starting": "Iniciando batería de 15 simulaciones.",
        "simulation": "SIMULACIÓN {number}: {description}",
        "success": "Correcto: {detail}",
        "controlled_error": "Error controlado: {detail}",
        "summary_title": "RESUMEN FINAL DE ESTABILIDAD",
        "total": "Simulaciones ejecutadas: {value}/15",
        "success_count": "Operaciones correctas: {value}",
        "error_count": "Errores controlados: {value}",
        "clients": "Clientes registrados: {value}",
        "services": "Servicios registrados: {value}",
        "reservations": "Reservas registradas: {value}",
        "stable": "Estado: EJECUCIÓN COMPLETADA SIN INTERRUPCIONES",
        "unstable": "Estado: SE DETECTARON INTERRUPCIONES INESPERADAS",
        "audit_closed": "Monitor de auditoría cerrado correctamente.",
        "client_created": "Cliente registrado: {name}",
        "service_created": "Servicio registrado: {name}",
        "reservation_created": "Reserva {code} creada para {client}.",
        "reservation_confirmed": "Reserva {code} confirmada.",
        "reservation_cancelled": "Reserva {code} cancelada.",
        "billing": "Liquidación calculada: subtotal={subtotal:.2f}, IVA={tax:.2f}, total={total:.2f}.",
        "forbidden": "La operación solicitada no está permitida.",
        "invalid_data": "Los datos suministrados no son válidos: {detail}",
        "service_unavailable": "El servicio no está disponible: {detail}",
        "invalid_reservation": "La reserva no es válida: {detail}",
        "calculation_error": "No fue posible completar el cálculo: {detail}",
        "system_error": "Error del sistema: {detail}",
        "audit_event": "EVENTO",
        "audit_error": "ERROR",
        "audit_start": "Auditoría iniciada.",
        "audit_end": "Auditoría finalizada.",
        "service_room": "Reserva de sala",
        "service_equipment": "Alquiler de equipo",
        "service_advice": "Asesoría especializada",
        "service_support": "Soporte de infraestructura",
        "particular": "particular",
        "corporate": "corporativo",
        "cancel_only_pending": "Solo se pueden cancelar reservas pendientes o confirmadas.",
        "confirm_only_pending": "Solo se pueden confirmar reservas pendientes.",
        "duplicate_client": "Ya existe un cliente con ese documento.",
        "duplicate_service": "Ya existe un servicio con ese código.",
        "missing_client": "El cliente no está registrado en el gestor.",
        "missing_service": "El servicio no está registrado en el gestor.",
        "duration_positive": "La duración debe ser mayor que cero.",
        "invalid_amount": "Los importes y porcentajes deben ser valores no negativos.",
        "closed_monitor": "El monitor de auditoría ya está cerrado.",
        "corporate_discount": "Descuento corporativo aplicado: {value:.1f}%.",
        "detail_bad_customer": "documento o nombre vacío/corto",
        "detail_bad_email": "formato de correo incorrecto",
        "detail_bad_company": "empresa o NIT inválido",
        "detail_bad_discount": "descuento corporativo fuera del rango 0-30",
        "detail_bad_service": "código, nombre o tarifa inválidos",
        "detail_bad_duration": "duración no positiva",
        "detail_bad_reservation": "código vacío o duración no positiva",
        "detail_bad_related": "cliente o servicio no válido",
        "detail_duplicate_reservation": "código de reserva duplicado",
        "detail_negative_total": "total negativo",
        "detail_unavailable_reservation": "confirmación imposible por indisponibilidad",
        "desc_room": "sala equipada, tarifa por hora más alistamiento",
        "desc_equipment": "alquiler de equipo con recargo operativo del 5%",
        "desc_advice": "acompañamiento profesional especializado",
        "desc_support": "soporte técnico con recargo de atención del 15%",
    },
    "en": {
        "app_title": "SOFTWARE FJ INTEGRATED MANAGEMENT SYSTEM",
        "language_prompt": "Seleccione el idioma / Select language:\n[1] Español\n[2] English\nOption: ",
        "invalid_language": "Invalid selection. Spanish will be used.",
        "starting": "Starting the 15-simulation test suite.",
        "simulation": "SIMULATION {number}: {description}",
        "success": "Success: {detail}",
        "controlled_error": "Controlled error: {detail}",
        "summary_title": "FINAL STABILITY SUMMARY",
        "total": "Simulations executed: {value}/15",
        "success_count": "Successful operations: {value}",
        "error_count": "Controlled errors: {value}",
        "clients": "Registered customers: {value}",
        "services": "Registered services: {value}",
        "reservations": "Registered reservations: {value}",
        "stable": "Status: EXECUTION COMPLETED WITHOUT INTERRUPTIONS",
        "unstable": "Status: UNEXPECTED INTERRUPTIONS WERE DETECTED",
        "audit_closed": "Audit monitor closed successfully.",
        "client_created": "Customer registered: {name}",
        "service_created": "Service registered: {name}",
        "reservation_created": "Reservation {code} created for {client}.",
        "reservation_confirmed": "Reservation {code} confirmed.",
        "reservation_cancelled": "Reservation {code} cancelled.",
        "billing": "Billing calculated: subtotal={subtotal:.2f}, VAT={tax:.2f}, total={total:.2f}.",
        "forbidden": "The requested operation is not allowed.",
        "invalid_data": "The supplied data is invalid: {detail}",
        "service_unavailable": "The service is unavailable: {detail}",
        "invalid_reservation": "The reservation is invalid: {detail}",
        "calculation_error": "The calculation could not be completed: {detail}",
        "system_error": "System error: {detail}",
        "audit_event": "EVENT",
        "audit_error": "ERROR",
        "audit_start": "Audit started.",
        "audit_end": "Audit finished.",
        "service_room": "Room reservation",
        "service_equipment": "Equipment rental",
        "service_advice": "Specialized consulting",
        "service_support": "Infrastructure support",
        "particular": "individual",
        "corporate": "corporate",
        "cancel_only_pending": "Only pending or confirmed reservations can be cancelled.",
        "confirm_only_pending": "Only pending reservations can be confirmed.",
        "duplicate_client": "A customer with that identification already exists.",
        "duplicate_service": "A service with that code already exists.",
        "missing_client": "The customer is not registered in the manager.",
        "missing_service": "The service is not registered in the manager.",
        "duration_positive": "Duration must be greater than zero.",
        "invalid_amount": "Amounts and percentages must be non-negative values.",
        "closed_monitor": "The audit monitor is already closed.",
        "corporate_discount": "Corporate discount applied: {value:.1f}%.",
        "detail_bad_customer": "identification or name is empty/too short",
        "detail_bad_email": "invalid email format",
        "detail_bad_company": "invalid company name or tax ID",
        "detail_bad_discount": "corporate discount must be between 0 and 30",
        "detail_bad_service": "invalid service code, name or rate",
        "detail_bad_duration": "duration must be positive",
        "detail_bad_reservation": "empty reservation code or non-positive duration",
        "detail_bad_related": "customer or service is invalid",
        "detail_duplicate_reservation": "duplicate reservation code",
        "detail_negative_total": "negative total",
        "detail_unavailable_reservation": "reservation cannot be confirmed because the service is unavailable",
        "desc_room": "equipped room, hourly rate plus setup fee",
        "desc_equipment": "equipment rental with a 5% operating surcharge",
        "desc_advice": "specialized professional consulting",
        "desc_support": "technical support with a 15% service surcharge",
    },
}


class GestorIdioma:
    """Proporciona mensajes de interfaz en español o inglés."""

    def __init__(self, idioma: str = "es") -> None:
        self.idioma = idioma

    @property
    def idioma(self) -> str:
        return self._idioma

    @idioma.setter
    def idioma(self, valor: str) -> None:
        if valor not in _TEXTOS:
            raise ValueError("Idioma no soportado. Use 'es' o 'en'.")
        self._idioma = valor

    def texto(self, clave: str, **datos: object) -> str:
        plantilla = _TEXTOS[self.idioma].get(clave, clave)
        return plantilla.format(**datos) if datos else plantilla

    @classmethod
    def desde_opcion(cls, opcion: str) -> "GestorIdioma":
        return cls("en" if opcion.strip() == "2" else "es")
