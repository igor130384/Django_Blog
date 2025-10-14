from django import forms
from .models import ChatMessage
from django.contrib.auth import get_user_model

User = get_user_model()


class MessageForm(forms.ModelForm):
    class Meta:
        model = ChatMessage
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Введите ваше сообщение...',
                'class': 'form-control'
            }),
        }