from rest_framework import serializers
from .models import ErrorReport
from datetime import datetime

# Reinicia información del estado del servidor
class StatusSerializer(serializers.Serializer):
    status = serializers.CharField(max_length=100)
    date = serializers.DateTimeField()

# Serializer para los errores
class ErrorSerializer(serializers.ModelSerializer):
    class Meta:
        model = ErrorReport
        fields = ['id', 'code', 'description', 'date']
