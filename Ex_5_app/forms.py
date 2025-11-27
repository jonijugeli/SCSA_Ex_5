from django import forms
from .models import Course

class StudentForm(forms.Form):
    full_name = forms.CharField(
        max_length=100,
        label="Student Name",
        widget=forms.TextInput(attrs={
            'class': "form-control",
            "placeholder": "Enter Student's full name"
        })
    )

    email = forms.EmailField(
        max_length=100,
        label="Student's Email",
        widget=forms.TextInput(attrs={
            'class': "form-control",
            "placeholder": "Enter Student's Email"
        })
    )

    course = forms.ModelChoiceField(
        queryset=Course.objects.all(),   # MUST have queryset
        label="Course",
        widget=forms.Select(attrs={
            'class': "form-control"
        })
    )

    def clean_email(self):
        email = self.cleaned_data['email']
        if not email.endswith("edu.ge"):
            raise forms.ValidationError("Only .edu.ge email addresses are allowed.")
        return email
    

class CourseModelForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Course name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Course Description',
                'rows': 3
            }),
        }