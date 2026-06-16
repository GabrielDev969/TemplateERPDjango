from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, UserChangeForm
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model

User = get_user_model()

_TAILWIND_INPUT = (
    'block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm '
    'ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 '
    'focus:ring-2 focus:ring-inset focus:ring-indigo-600 sm:text-sm sm:leading-6'
)


class EmailAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(
        label=_('Email'),
        widget=forms.EmailInput(attrs={
            'autofocus': True,
            'autocomplete': 'email',
            'class': _TAILWIND_INPUT,
            'placeholder': 'voce@empresa.com',
        }),
    )
    password = forms.CharField(
        label=_('Senha'),
        strip=False,
        widget=forms.PasswordInput(attrs={
            'autocomplete': 'current-password',
            'class': _TAILWIND_INPUT,
        }),
    )


class CustomUserCreationForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('email', 'first_name', 'last_name', 'department', 'phone', 'cpf')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', _TAILWIND_INPUT)


class CustomUserChangeForm(UserChangeForm):
    password = None  # hide the raw password hash field

    class Meta(UserChangeForm.Meta):
        model = User
        fields = ('email', 'first_name', 'last_name', 'department', 'phone', 'cpf', 'is_active')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', _TAILWIND_INPUT)
