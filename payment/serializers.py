from decimal import Decimal
from typing import Any

from rest_framework import serializers

from payment.models import PaymentRequest, Currency


class PaymentRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentRequest
        fields = [
            'id',
            'amount',
            'currency',
            'recipient_details',
            'status',
            'description',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    # Валидация суммы
    def validate_amount(self, value: Decimal) -> Decimal:
        if value <= 0:
            raise serializers.ValidationError("Сумма выплаты должна быть строго больше нуля.")
        return value

    # Валидация валюты
    def validate_currency(self, value: str) -> str:
        if value not in Currency.values:
            raise serializers.ValidationError(f"Валюта {value} не поддерживается.")
        return value

    # Общая валидация нескольких полей
    def validate(self, data: dict[str, Any]) -> dict[str, Any]:

        amount = data.get('amount')
        currency = data.get('currency')
        recipient = data.get('recipient_details')

        # Проверка длины реквизитов
        if recipient and len(recipient) < 5:
            raise serializers.ValidationError({
                "recipient_details": "Реквизиты получателя слишком короткие (минимум 5 символов)."
            })

        # Проверка минимальных сумм
        if amount and currency:
            if currency == Currency.RUB and amount < Decimal('100.00'):
                raise serializers.ValidationError({
                    "amount": "Минимальная сумма для вывода в рублях — 100."
                })
            elif currency == Currency.USD and amount < Decimal('10.00'):
                raise serializers.ValidationError({
                    "amount": "Минимальная сумма для вывода в долларах — 10."
                })
            elif currency == Currency.EUR and amount < Decimal('10.00'):
                raise serializers.ValidationError({
                    "amount": "Минимальная сумма для вывода в евро — 10."
                })

        return data