from rest_framework import status, viewsets

from lego.apps.users.filters import ExchangeFilterSet
from lego.apps.users.serializers.exchanges import ExchangeSerializer
from lego.apps.users.models import Exchange

class ExchangeViewSet(viewsets.ModelViewSet):
    queryset = Exchange.objects.all()
    serializer_class = ExchangeSerializer
    filterset_class = ExchangeFilterSet

