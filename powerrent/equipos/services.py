from datetime import timedelta
from django.db.models import Count, Q
from django.utils import timezone
from .models import Equipo, Categoria


class EquipoService:
    """Servicio para gestión de equipos"""

    @staticmethod
    def buscar_equipos_disponibles(fecha_inicio, fecha_fin, categoria=None, precio_max=None):
        """
        Busca equipos disponibles en un rango de fechas

        Args:
            fecha_inicio: Fecha de inicio del alquiler
            fecha_fin: Fecha de fin del alquiler
            categoria: Categoría para filtrar (opcional)
            precio_max: Precio máximo por día (opcional)

        Returns:
            QuerySet de Equipos
        """
        equipos = Equipo.objects.filter(
            activo=True,
            disponible=True,
            estado=Equipo.EstadoEquipo.DISPONIBLE
        ).select_related('categoria')

        if categoria:
            equipos = equipos.filter(categoria=categoria)

        if precio_max:
            equipos = equipos.filter(precio_por_dia__lte=precio_max)

        # Filtrar equipos con reservas que se solapen
        equipos_disponibles = []
        for equipo in equipos:
            if equipo.consultar_disponibilidad(fecha_inicio, fecha_fin):
                equipos_disponibles.append(equipo.id)

        return equipos.filter(id__in=equipos_disponibles)

    @staticmethod
    def obtener_equipos_populares(limit=10):
        """
        Obtiene los equipos más rentados

        Returns:
            QuerySet de Equipos
        """
        return Equipo.objects.annotate(
            total_reservas=Count('reservas')
        ).order_by('-total_reservas')[:limit]

    @staticmethod
    def calcular_tasa_ocupacion(equipo, dias=30):
        """
        Calcula la tasa de ocupación de un equipo

        Returns:
            float: Porcentaje de ocupación (0-100)
        """
        from reservas.models import Reserva

        fecha_inicio = timezone.now().date() - timedelta(days=dias)
        fecha_fin = timezone.now().date()

        reservas = Reserva.objects.filter(
            equipo=equipo,
            estado__in=[Reserva.EstadoReserva.CONFIRMADA, Reserva.EstadoReserva.COMPLETADA],
            fecha_inicio__gte=fecha_inicio,
            fecha_fin__lte=fecha_fin
        )

        dias_rentados = sum(r.dias_alquiler for r in reservas)
        if dias == 0:
            return 0.0
        tasa_ocupacion = (dias_rentados / dias) * 100

        return min(tasa_ocupacion, 100.0)

    @staticmethod
    def generar_reporte_mantenimiento():
        """
        Genera reporte de equipos que requieren mantenimiento

        Returns:
            QuerySet de Equipos
        """
        return Equipo.objects.filter(
            Q(proxima_fecha_mantenimiento__lte=timezone.now().date()) |
            Q(estado=Equipo.EstadoEquipo.MANTENIMIENTO)
        ).select_related('categoria')
