from django.db import models

class Project(models.Model):
    project_name = models.CharField(max_length=200, null=True, blank=True)
    project_description = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=200, null=True, blank=True)
    hours_consumed = models.IntegerField(null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.project_name
