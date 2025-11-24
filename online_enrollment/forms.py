from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from . models import studentinformation, academicbackground, parentguardianinformation, persontocontact, programdescription

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required = True, widget = forms.EmailInput(attrs = {'class': 'form-control'}))
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.help_text = None

    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        if len(password1) < 4:
            raise forms.ValidationError("Password must be at least 4 characters long.")
        return password1

class StudentForm(forms.ModelForm):
    class Meta:
        model = studentinformation
        fields = ['full_name', 'age', 'birthday', 'gender', 'contact_number']

class AcademicForm(forms.ModelForm):
    class Meta:
        model = academicbackground
        fields = ['student_id_number', 'course', 'year_level', 'LRN', 'units_earned']

class ParentForm(forms.ModelForm):
    class Meta:
        model = parentguardianinformation
        fields = ['full_name', 'age', 'birthday', 'contact_number', 'address']

class PersontoContactForm(forms.ModelForm):
    class Meta:
        model = persontocontact
        fields = ['full_name', 'address', 'contact_number', 'email_address', 'facebook_name']

class ProgramForm(forms.ModelForm):
    class Meta:
        model = programdescription
        fields = ['course', 'program_adviser', 'program_chairperson', 'program_courses', 'program_duration']
