from django.db import models


class HireRequest(models.Model):

    EMPLOYMENT_CHOICES = (
        ('Full Time', 'Full Time'),
        ('Part Time', 'Part Time'),
        ('Internship', 'Internship'),
        ('Contract', 'Contract'),
        ('Freelance', 'Freelance'),
    )

    recruiter_name = models.CharField(max_length=100)

    company_name = models.CharField(max_length=150)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    job_role = models.CharField(max_length=150)

    location = models.CharField(max_length=100)

    employment_type = models.CharField(
        max_length=20,
        choices=EMPLOYMENT_CHOICES
    )

    salary = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.company_name} - {self.job_role}"