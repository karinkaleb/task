from rest_framework import viewsets

from .models import House
from .serializers import AddressSerializer


class AddressViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = House.objects.select_related("street__city")
    serializer_class = AddressSerializer
