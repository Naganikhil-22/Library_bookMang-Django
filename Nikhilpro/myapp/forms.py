from django import forms

from .models import Students

class StudentForm(Forms.ModelForm):
    class Meta:
        model = Students
        fields = ['name', 'age']