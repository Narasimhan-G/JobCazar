from django.db import models
from django.contrib.auth.models import User,auth

class JobApplication(models.Model):
    class JobStatus(models.TextChoices):
        SELECTED = 'Selected','selected'
        REJECTED = 'Rejected','rejected'
        WAITLISTED = 'Waitlisted','waitlisted'
        ONGOING = 'Ongoing','ongoing'
        UNAPPLIED = 'NotApplied','notapplied'
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='applications')
    company = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(
        max_length= 30,
        choices= JobStatus.choices,
        default = JobStatus.UNAPPLIED
    )
    jobDescription = models.FileField(upload_to='JD', blank=True, null=True)
    url = models.URLField()
    notes = models.TextField(max_length=500)
