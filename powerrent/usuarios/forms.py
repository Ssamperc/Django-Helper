from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Usuario


class RegistroClienteForm(UserCreationForm):
    """Formulario de registro para clientes"""
    first_name = forms.CharField(max_length=100, label='Nombre', required=True)
    last_name = forms.CharField(max_length=100, label='Apellido', required=True)
    email = forms.EmailField(required=True, label='Correo Electrónico')
    telefono = forms.CharField(max_length=20, required=False, label='Teléfono')
    ciudad = forms.CharField(max_length=100, required=False, label='Ciudad')

    class Meta:
        model = Usuario
        fields = ['username', 'first_name', 'last_name', 'email', 'telefono', 'ciudad', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo_usuario = Usuario.TipoUsuario.CLIENTE
        if commit:
            user.save()
        return user


class PerfilUsuarioForm(forms.ModelForm):
    """Formulario de edición de perfil"""

    class Meta:
        model = Usuario
        fields = ['first_name', 'last_name', 'email', 'telefono', 'direccion', 'ciudad', 'codigo_postal']
        labels = {
            'first_name': 'Nombre',
            'last_name': 'Apellido',
            'email': 'Correo Electrónico',
        }


class LoginForm(AuthenticationForm):
    """Formulario de inicio de sesión personalizado"""
    username = forms.CharField(label='Usuario o Email')
    password = forms.CharField(widget=forms.PasswordInput, label='Contraseña')
