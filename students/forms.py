from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'age', 'course']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Enter email'}),
            'age': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Enter age'}),
            'course': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter course name'}),
        }