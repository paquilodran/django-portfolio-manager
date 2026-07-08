from rest_framework import serializers
from django.utils import timezone
from .models import Transaccion

class TransaccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaccion
        fields = '__all__'

    def validate_cantidad(self, value):
        if value <= 0:
            raise serializers.ValidationError("La cantidad debe ser mayor a 0.")
        return value

    def validate_precio_unitario(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio unitario debe ser mayor a 0.")
        return value

    def validate_fecha_operacion(self, value):
        if value > timezone.now():
            raise serializers.ValidationError("La fecha de operación no puede ser futura.")
        return value

    def validate_ticker(self, value):
        return value.upper()
