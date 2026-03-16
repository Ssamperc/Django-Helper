from django.db.models import Sum, Count
from django.utils import timezone
from .models import Reserva


class ReservaService:
    """Servicio para gestión de reservas"""

    @staticmethod
    def crear_reserva(cliente, equipo, fecha_inicio, fecha_fin, notas=''):
        """
        Crea una nueva reserva verificando disponibilidad

        Returns:
            Reserva creada
        Raises:
            ValueError si el equipo no está disponible
        """
        if not equipo.consultar_disponibilidad(fecha_inicio, fecha_fin):
            raise ValueError("El equipo no está disponible para las fechas seleccionadas")

        if not cliente.puede_realizar_reservas():
            raise ValueError("El usuario no tiene permisos para realizar reservas")

        reserva = Reserva(
            cliente=cliente,
            equipo=equipo,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            notas_cliente=notas
        )
        reserva.save()
        reserva.calcular_costo()

        return reserva

    @staticmethod
    def obtener_reservas_activas():
        """Retorna todas las reservas activas"""
        return Reserva.objects.filter(
            estado__in=[Reserva.EstadoReserva.CONFIRMADA, Reserva.EstadoReserva.EN_CURSO]
        ).select_related('cliente', 'equipo')

    @staticmethod
    def obtener_ingresos_mes():
        """Calcula los ingresos del mes actual"""
        hoy = timezone.now().date()
        return Reserva.objects.filter(
            estado=Reserva.EstadoReserva.COMPLETADA,
            fecha_fin__year=hoy.year,
            fecha_fin__month=hoy.month
        ).aggregate(
            total=Sum('costo_alquiler')
        )['total'] or 0

    @staticmethod
    def obtener_estadisticas():
        """Retorna estadísticas generales del sistema"""
        return {
            'total_reservas': Reserva.objects.count(),
            'reservas_pendientes': Reserva.objects.filter(estado=Reserva.EstadoReserva.PENDIENTE).count(),
            'reservas_activas': Reserva.objects.filter(
                estado__in=[Reserva.EstadoReserva.CONFIRMADA, Reserva.EstadoReserva.EN_CURSO]
            ).count(),
            'reservas_completadas': Reserva.objects.filter(estado=Reserva.EstadoReserva.COMPLETADA).count(),
            'ingresos_mes': ReservaService.obtener_ingresos_mes(),
        }
