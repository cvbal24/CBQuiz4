from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    project = models.ForeignKey('project.Project', on_delete=models.CASCADE)
    task_name = models.CharField(max_length=200, null=True, blank=True)
    task_description = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=200, null=True, blank=True)
    user_assigned = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    hours_consumed = models.IntegerField(null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.task_name
