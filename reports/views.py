from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count, Sum
from django.shortcuts import render
from django.utils import timezone

from catalogue.models import Book
from circulation.models import Borrowing, Fine


def is_admin(user):
    return user.is_authenticated and (user.is_superuser or getattr(user, 'role', '') == 'admin')


@login_required
@user_passes_test(is_admin)
def dashboard(request):
    today = timezone.localdate()
    out = Borrowing.objects.filter(return_date__isnull=True)
    overdue = out.filter(due_date__lt=today).select_related('user', 'book')
    context = {
        'total_users': get_user_model().objects.count(),
        'borrowed_count': out.count(),
        'overdue_list': overdue,
        'fines_collected': Fine.objects.filter(status='paid').aggregate(t=Sum('amount'))['t'] or 0,
        'total_loans': Borrowing.objects.count(),
        'top_books': Book.objects.annotate(n=Count('borrowing')).order_by('-n')[:5],
    }
    return render(request, 'reports/dashboard.html', context)