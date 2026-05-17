import random
from datetime import date

from django.db import models
from django.contrib.auth.models import User


def generate_card_number():
    while True:
        number = "603799" + str(random.randint(1000000000, 9999999999))

        if not ATMAccount.objects.filter(card_number=number).exists():
            return number


def generate_account_number():
    while True:
        number = str(random.randint(100000000000, 999999999999))

        if not ATMAccount.objects.filter(account_number=number).exists():
            return number


def generate_cvv():
    return str(random.randint(100, 999))


def generate_expiry_date():
    today = date.today()
    expiry_year = today.year + 4
    return f"{today.month:02d}/{str(expiry_year)[-2:]}"


class ATMAccount(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        default="user"
    )

    balance = models.DecimalField(
    max_digits=12,
    decimal_places=2,
    default=0
    )

    card_number = models.CharField(
        max_length=16,
        unique=True,
        blank=True,
        null=True
    )

    account_number = models.CharField(
        max_length=12,
        unique=True,
        blank=True,
        null=True
    )

    cvv = models.CharField(
        max_length=3,
        blank=True,
        null=True
    )

    expiry_date = models.CharField(
        max_length=5,
        blank=True,
        null=True
    )

    def save(self, *args, **kwargs):
        if not self.card_number:
            self.card_number = generate_card_number()

        if not self.account_number:
            self.account_number = generate_account_number()

        if not self.cvv:
            self.cvv = generate_cvv()

        if not self.expiry_date:
            self.expiry_date = generate_expiry_date()

        super().save(*args, **kwargs)

    def __str__(self):
        return self.user.username

class Transaction(models.Model):

    TRANSACTION_TYPES = [
        ("deposit", "Deposit"),
        ("withdraw", "Withdraw"),
        ("transfer", "Transfer"),
    ]

    account = models.ForeignKey(
        ATMAccount,
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    description = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    transaction_id = models.CharField(
        max_length=20,
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.account.user.username} - {self.transaction_type} - {self.amount}"