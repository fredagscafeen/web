from celery import shared_task
from django.utils import timezone

from .models import Item

WEEKS_TO_KEEP_NOT_IN_STOCK_ITEMS = 8


@shared_task
def delete_old_items_no_longer_in_stock():
    return Item.objects.filter(
        inStock=False,
        lastModified__lt=timezone.now()
        - timezone.timedelta(weeks=WEEKS_TO_KEEP_NOT_IN_STOCK_ITEMS),
    ).delete()
