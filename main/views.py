from rest_framework import viewsets
from .models import Mijoz, Buyurtma
from .serializers import MijozSerializer, MijozDetailSerializer, BuyurtmaSerializer

class MijozViewSet(viewsets.ModelViewSet):
    queryset = Mijoz.objects.all()

    def get_serializer_class(self):
        if self.action == "retrieve":
            return MijozDetailSerializer
        return MijozSerializer

class BuyurtmaViewSet(viewsets.ModelViewSet):
    queryset = Buyurtma.objects.all()
    serializer_class = BuyurtmaSerializer