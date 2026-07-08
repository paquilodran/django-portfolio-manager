from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Transaccion
from .serializers import TransaccionSerializer
from .services import procesar_transaccion, get_resumen_portafolio

class BorrarTickerView(APIView):
    def delete(self, request, ticker):
        deleted, _ = Transaccion.objects.filter(ticker=ticker.upper()).delete()
        if deleted:
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({'error': 'Ticker no encontrado'}, status=status.HTTP_404_NOT_FOUND)


class TransaccionListCreateView(APIView):
    def get(self, request):
        ticker = request.query_params.get('ticker', None)
        if ticker:
            transacciones = Transaccion.objects.filter(ticker=ticker.upper()).order_by('-fecha_operacion')
        else:
            transacciones = Transaccion.objects.all().order_by('-fecha_operacion')
        serializer = TransaccionSerializer(transacciones, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TransaccionSerializer(data=request.data)
        if serializer.is_valid():
            try:
                transaccion = procesar_transaccion(serializer)
                response_serializer = TransaccionSerializer(transaccion)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)
            except ValueError as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ResumenPortafolioView(APIView):
    def get(self, request):
        resumen = get_resumen_portafolio()
        return Response(resumen, status=status.HTTP_200_OK)

class TransaccionDetailView(APIView):
    def put(self, request, pk):
        transaccion = get_object_or_404(Transaccion, pk=pk)
        serializer = TransaccionSerializer(transaccion, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        transaccion = get_object_or_404(Transaccion, pk=pk)
        transaccion.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class TickerRenameView(APIView):
    def patch(self, request, ticker):
        nuevo_ticker = request.data.get('nuevo_ticker')
        if not nuevo_ticker:
            return Response({'error': 'Se requiere nuevo_ticker'}, status=status.HTTP_400_BAD_REQUEST)
        
        updated = Transaccion.objects.filter(ticker=ticker.upper()).update(ticker=nuevo_ticker.upper())
        if updated > 0:
            return Response({'mensaje': f'{updated} transacciones actualizadas.'})
        return Response({'error': 'Ticker no encontrado'}, status=status.HTTP_404_NOT_FOUND)
