from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from catalogue.models import Book
from .models import Reservation


@login_required
@require_POST
def reserve_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if book.copies_available > 0:
        messages.warning(request, "This book is available. Ask the librarian to issue it.")
    elif Reservation.objects.filter(user=request.user, book=book, status='active').exists():
        messages.warning(request, "You already reserved this book.")
    else:
        Reservation.objects.create(user=request.user, book=book)
        messages.success(request, "Book reserved successfully.")
    return redirect('reservations:my_reservations')


@login_required
@require_POST
def cancel_reservation(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, user=request.user, status='active')
    reservation.status = 'cancelled'
    reservation.save()
    messages.success(request, "Reservation cancelled.")
    return redirect('reservations:my_reservations')


@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(user=request.user).select_related('book')
    return render(request, 'reservations/my_reservations.html', {'reservations': reservations})