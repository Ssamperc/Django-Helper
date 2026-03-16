import uuid
from django.db import models


class TimestampMixin(models.Model):
    """Mixin que agrega campos de auditoría a los modelos"""
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Creado el')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Actualizado el')

    class Meta:
        abstract = True


class UUIDMixin(models.Model):
    """Mixin que usa UUID como primary key"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True
