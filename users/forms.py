from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)  # Добавляем email (опционально)
    class Meta:
        model = User
        fields = ('username', 'email','first_name','last_name', 'password1', 'password2')  # Поля: username, email, пароль (подтверждение)
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user