from .base import *

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS += ['django.contrib.staticfiles']

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
