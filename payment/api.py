from rest_framework import viewsets
from .models import PaymentRequest
from .serializers import PaymentRequestSerializer
from payment.celery_service.tasks import process_payout_task

class PayoutViewSet(viewsets.ModelViewSet):
    queryset = PaymentRequest.objects.all()
    serializer_class = PaymentRequestSerializer

    def perform_create(self, serializer: PaymentRequestSerializer) -> None:
        instance = serializer.save()
        process_payout_task.delay(instance.id)