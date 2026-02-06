from rest_framework import serializers
from .models import Tasks
from django.contrib.auth.models import Tasks

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tasks
        fields = '__all__'