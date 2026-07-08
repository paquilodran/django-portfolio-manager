from django.contrib import admin
from .models import Transaccion

@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    list_display = ('ticker', 'tipo_operacion', 'cantidad', 'precio_unitario', 'fecha_operacion')
    list_filter = ('tipo_operacion', 'ticker')
