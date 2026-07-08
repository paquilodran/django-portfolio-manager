from decimal import Decimal
from django.db.models import Sum
from .models import Transaccion

def get_cantidad_disponible(ticker: str) -> Decimal:
    compras = Transaccion.objects.filter(ticker=ticker, tipo_operacion='COMPRA').aggregate(total=Sum('cantidad'))['total'] or Decimal('0.0000')
    ventas = Transaccion.objects.filter(ticker=ticker, tipo_operacion='VENTA').aggregate(total=Sum('cantidad'))['total'] or Decimal('0.0000')
    return Decimal(compras) - Decimal(ventas)

def procesar_transaccion(serializer) -> Transaccion:
    datos = serializer.validated_data
    ticker = datos.get('ticker')
    tipo_operacion = datos.get('tipo_operacion')
    cantidad = Decimal(str(datos.get('cantidad')))

    if tipo_operacion == 'VENTA':
        disponible = get_cantidad_disponible(ticker)
        if cantidad > disponible:
            raise ValueError(f"No hay suficiente stock para vender. Disponible: {disponible:.4f}")
    
    return serializer.save()

def get_resumen_portafolio() -> list:
    tickers = Transaccion.objects.values_list('ticker', flat=True).distinct()
    resumen = []

    for ticker in tickers:
        compras = Transaccion.objects.filter(ticker=ticker, tipo_operacion='COMPRA')
        
        total_comprado = Decimal('0.0000')
        costo_total = Decimal('0.0000')
        
        for compra in compras:
            c = Decimal(str(compra.cantidad))
            p = Decimal(str(compra.precio_unitario))
            total_comprado += c
            costo_total += c * p

        precio_promedio = Decimal('0.0000')
        if total_comprado > 0:
            precio_promedio = costo_total / total_comprado

        cantidad_actual = get_cantidad_disponible(ticker)
        total_invertido = cantidad_actual * precio_promedio

        resumen.append({
            'ticker': ticker,
            'cantidad_actual': round(cantidad_actual, 4),
            'precio_promedio_compra': round(precio_promedio, 4),
            'total_invertido': round(total_invertido, 4),
        })

    return sorted(resumen, key=lambda x: x['ticker'])
