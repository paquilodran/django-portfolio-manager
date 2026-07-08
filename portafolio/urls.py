from django.urls import path
from .views import (
    TransaccionListCreateView, 
    ResumenPortafolioView, 
    BorrarTickerView,
    TransaccionDetailView,
    TickerRenameView
)

urlpatterns = [
    path('transacciones/', TransaccionListCreateView.as_view(), name='transacciones-list-create'),
    path('transacciones/<int:pk>/', TransaccionDetailView.as_view(), name='transaccion-detail'),
    path('transacciones/<str:ticker>/', BorrarTickerView.as_view(), name='transacciones-borrar-ticker'),
    path('transacciones/<str:ticker>/rename/', TickerRenameView.as_view(), name='transacciones-rename-ticker'),
    path('portafolio/resumen/', ResumenPortafolioView.as_view(), name='portafolio-resumen'),
]
