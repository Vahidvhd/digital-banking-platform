from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import ATMAccount


@receiver(post_save, sender=User)
def create_atm_account(sender, instance, created, **kwargs):

    if created:
        ATMAccount.objects.create(user=instance)