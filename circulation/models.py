from django.conf import settings
from django.db import models


class Borrowing(models.Model):
    STATUS = [
        ('borrowed', 'Borrowed'),
        ('returned', 'Returned'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    book = models.ForeignKey('catalogue.Book', on_delete=models.CASCADE)
    issue_date = models.DateField()
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS, default='borrowed')

    def __str__(self):
        return f"{self.user} - {self.book}"


class Fine(models.Model):
    STATUS = [
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
    ]
    borrowing = models.OneToOneField(Borrowing, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS, default='unpaid')
    paid_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Fine {self.amount} ({self.status})"