from rest_framework import serializers
from .models import Project
from django.contrib.auth.models import Project

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'