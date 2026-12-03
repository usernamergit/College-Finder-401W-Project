from django import forms
from .models import Resume


class TemporaryResumeForm(forms.Form):
    full_name = forms.CharField(max_length=200, label="Full name")
    email = forms.EmailField(max_length=254)
    phone = forms.CharField(max_length=40, required=False)
    summary = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 4}),
        help_text="A short introduction or career objective.",
    )
    education_school = forms.CharField(max_length=255, required=False, label="School")
    education_credential = forms.CharField(
        max_length=255, required=False, label="Degree or credential"
    )
    education_years = forms.CharField(
        max_length=30,
        required=False,
        label="Years attended",
        help_text="For example, 2022–2026",
    )
    experience_role = forms.CharField(
        max_length=255, required=False, label="Job title"
    )
    experience_organization = forms.CharField(
        max_length=255, required=False, label="Employer"
    )
    experience_bullets = forms.CharField(
        required=False,
        label="Accomplishments",
        help_text="Enter one accomplishment per line.",
        widget=forms.Textarea(attrs={"rows": 4}),
    )
    skills = forms.CharField(
        required=False,
        help_text="Separate skills with commas.",
    )


class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ["title", "full_name", "email", "phone", "summary"]
        widgets = {
            "summary": forms.Textarea(attrs={"rows": 4}),
        }