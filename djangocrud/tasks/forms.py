from django import forms
from django.forms import ModelForm
from .models import Task

class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'important']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Escribe el título de la tarea'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Escribe la descripción de la tarea',
                'rows': 3,
                'style': 'resize: none; overflow: hidden;',
                'oninput': 'this.style.height = ""; this.style.height = this.scrollHeight + "px"'
            }),
            'important': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }