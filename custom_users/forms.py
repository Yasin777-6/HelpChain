
from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'body', 'start_time', 'hours_award']
        widgets = {
            'start_time': forms.DateTimeInput(
                attrs={
                    'class': 'form-control',
                    'type': 'datetime-local',  # HTML5 datetime picker
                }
            ),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control'}),
            'hours_award': forms.NumberInput(attrs={'class': 'form-control'}),  # ✅ correct
        }
