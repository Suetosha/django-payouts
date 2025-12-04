import time
import logging
from celery import shared_task
from ..models import PaymentRequest, PaymentStatus

logger = logging.getLogger(__name__)


@shared_task
def process_payout_task(payment_id: int) -> None:
    try:
        payment = PaymentRequest.objects.get(id=payment_id)

        time.sleep(5)

        if payment.amount <= 0:
            logger.error(f"Ошибка: Сумма заявки {payment_id} некорректна.")
            payment.status = PaymentStatus.FAILED
            payment.description = "Invalid amount"
        else:
            payment.status = PaymentStatus.COMPLETED
            logger.info(f"Заявка {payment_id} успешно обработана.")

        payment.save()

    except PaymentRequest.DoesNotExist:
        logger.error(f"Заявка с ID {payment_id} не найдена.")
    except Exception as e:
        logger.error(f"Произошла ошибка при обработке заявки {payment_id}: {str(e)}")
        try:
            payment = PaymentRequest.objects.get(id=payment_id)
            payment.status = PaymentStatus.FAILED
            payment.save()
        except:
            pass
