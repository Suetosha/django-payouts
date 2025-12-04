from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from unittest.mock import patch
from .models import PaymentRequest, PaymentStatus

class PayoutTests(APITestCase):
    def setUp(self):
        self.url = reverse('payout-list')

    # Тест успешного создания заявки
    def test_create_payout_success(self):

        data = {
            "amount": "150.00",
            "currency": "USD",
            "recipient_details": "user@test.com",
            "description": "Test payment"
        }

        # Мок задачи celery
        with patch('payment.celery_service.tasks.process_payout_task.delay') as mock_task:
            response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(PaymentRequest.objects.count(), 1)

        payout = PaymentRequest.objects.first()
        self.assertEqual(payout.amount, 150.00)
        self.assertEqual(payout.status, PaymentStatus.PENDING)

    # Проверяет вызов celery задачи при создании заявки
    @patch('payment.celery_service.tasks.process_payout_task.delay')
    def test_celery_task_called(self, mock_delay):
        data = {
            "amount": "200.00",
            "currency": "EUR",
            "recipient_details": "iban_test"
        }

        self.client.post(self.url, data)
        payout = PaymentRequest.objects.first()
        mock_delay.assert_called_once()
        mock_delay.assert_called_with(payout.id)