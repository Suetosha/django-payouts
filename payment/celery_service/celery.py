import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_payouts_api.settings')

app = Celery('django_payouts_api')

app.config_from_object('django.conf:settings', namespace='CELERY')

app.conf.update(
    imports=['payment.celery_service.tasks']
)
