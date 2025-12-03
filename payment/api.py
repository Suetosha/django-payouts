from rest_framework import viewsets
from .models import PaymentRequest
from .serializers import PaymentRequestSerializer


class PayoutViewSet(viewsets.ModelViewSet):
    queryset = PaymentRequest.objects.all()
    serializer_class = PaymentRequestSerializer
