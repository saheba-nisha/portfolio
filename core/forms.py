from django import forms
from .models import HireRequest


class HireRequestForm(forms.ModelForm):

    class Meta:
        model = HireRequest

        fields = [
            'recruiter_name',
            'company_name',
            'email',
            'phone',
            'job_role',
            'location',
            'employment_type',
            'salary',
            'message',
        ]