from django.test import TestCase
from decimal import Decimal
from django.utils import timezone
from .models import Transaccion
from .services import get_cantidad_disponible, get_resumen_portafolio, procesar_transaccion
from .serializers import TransaccionSerializer

class PortafolioServicesTest(TestCase):
    def setUp(self):
        self.now = timezone.now()

    def create_transaccion(self, ticker, tipo, cantidad, precio):
        return Transaccion.objects.create(
            ticker=ticker,
            tipo_operacion=tipo,
            cantidad=Decimal(cantidad),
            precio_unitario=Decimal(precio),
            fecha_operacion=self.now
        )

    def test_precio_promedio_compra(self):
        self.create_transaccion('AAPL', 'COMPRA', '10.0000', '150.0000')
        self.create_transaccion('AAPL', 'COMPRA', '5.0000', '180.0000')

        resumen = get_resumen_portafolio()
        aapl = next(item for item in resumen if item['ticker'] == 'AAPL')
        
        self.assertEqual(aapl['cantidad_actual'], Decimal('15.0000'))
        self.assertEqual(aapl['precio_promedio_compra'], Decimal('160.0000'))
        self.assertEqual(aapl['total_invertido'], Decimal('2400.0000'))

    def test_venta_no_altera_precio_promedio(self):
        self.create_transaccion('TSLA', 'COMPRA', '10.0000', '200.0000')
        self.create_transaccion('TSLA', 'VENTA', '4.0000', '250.0000')
        
        resumen = get_resumen_portafolio()
        tsla = next(item for item in resumen if item['ticker'] == 'TSLA')
        
        self.assertEqual(tsla['cantidad_actual'], Decimal('6.0000'))
        self.assertEqual(tsla['precio_promedio_compra'], Decimal('200.0000'))
        self.assertEqual(tsla['total_invertido'], Decimal('1200.0000'))

    def test_ticker_vendido_completamente(self):
        self.create_transaccion('MSFT', 'COMPRA', '5.0000', '300.0000')
        self.create_transaccion('MSFT', 'VENTA', '5.0000', '350.0000')
        
        resumen = get_resumen_portafolio()
        msft = next(item for item in resumen if item['ticker'] == 'MSFT')
        
        self.assertEqual(msft['cantidad_actual'], Decimal('0.0000'))
        self.assertEqual(msft['total_invertido'], Decimal('0.0000'))

    def test_venta_sin_stock_suficiente(self):
        self.create_transaccion('AMZN', 'COMPRA', '2.0000', '100.0000')
        data = {
            'ticker': 'AMZN',
            'tipo_operacion': 'VENTA',
            'cantidad': '3.0000',
            'precio_unitario': '110.0000',
            'fecha_operacion': self.now
        }
        serializer = TransaccionSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
        with self.assertRaisesMessage(ValueError, "No hay suficiente stock para vender. Disponible: 2.0000"):
            procesar_transaccion(serializer)
