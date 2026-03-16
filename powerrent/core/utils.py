from django.core.mail import send_mail
from django.conf import settings


def enviar_email_notificacion(destinatario, asunto, mensaje):
    """Envía un email de notificación"""
    try:
        send_mail(
            asunto,
            mensaje,
            settings.DEFAULT_FROM_EMAIL,
            [destinatario],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error enviando email: {e}")
        return False
