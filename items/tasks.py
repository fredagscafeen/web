from celery import shared_task
from constance import config
from django.utils import timezone

from .models import Item


@shared_task
def delete_old_items_no_longer_in_stock():
    return Item.objects.filter(
        inStock=False,
        lastModified__lt=timezone.now()
        - timezone.timedelta(weeks=config.WEEKS_TO_KEEP_ITEMS_NO_LONGER_IN_STOCK),
    ).delete()
