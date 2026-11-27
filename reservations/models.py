from django.conf import settings
from django.db import models


class Reservation(models.Model):
    STATUS = [
        ('active', 'Active'),
        ('cancelled', 'Cancelled'),
        ('fulfilled', 'Fulfilled'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reservations')
    book = models.ForeignKey('catalogue.Book', on_delete=models.CASCADE, related_name='reservations')
    reserve_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS, default='active')

    class Meta:
        ordering = ['-reserve_date']

    def __str__(self):
        return f"{self.user} - {self.book} ({self.status})"