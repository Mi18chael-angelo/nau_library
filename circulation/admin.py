from django.contrib import admin
from .models import Borrowing, Fine

admin.site.register(Borrowing)
admin.site.register(Fine)