from django.contrib import admin
from .models import HireRequest


@admin.register(HireRequest)
class HireRequestAdmin(admin.ModelAdmin):

    list_display = (
        'company_name',
        'recruiter_name',
        'job_role',
        'employment_type',
        'created_at',
    )

    search_fields = (
        'company_name',
        'recruiter_name',
        'job_role',
    )

    list_filter = (
        'employment_type',
        'created_at',
    )

    ordering = ('-created_at',)
# Register your models here.
