from django.db import models

class Transaccion(models.Model):
    TIPO_OPERACION_CHOICES = [
        ('COMPRA', 'Compra'),
        ('VENTA', 'Venta'),
    ]

    ticker = models.CharField(max_length=10)
    tipo_operacion = models.CharField(max_length=10, choices=TIPO_OPERACION_CHOICES)
    cantidad = models.DecimalField(max_digits=15, decimal_places=4)
    precio_unitario = models.DecimalField(max_digits=15, decimal_places=4)
    fecha_operacion = models.DateTimeField()
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['ticker', 'fecha_operacion']),
        ]
        verbose_name_plural = 'Transacciones'

    def save(self, *args, **kwargs):
        if self.ticker:
            self.ticker = self.ticker.upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tipo_operacion} {self.cantidad} {self.ticker} @ {self.precio_unitario}"
