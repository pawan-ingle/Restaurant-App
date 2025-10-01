from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from django.shortcuts import render, redirect
from Base_App.models import BookTable, AboutUs, Feedback, ItemList, Items

# Create your views here.
def HomeView(request):
    items = Items.objects.all()
    list = ItemList.objects.all()
    review = Feedback.objects.all()
    return render(request, 'home.html', {'items': items, 'list': list, 'review': review})


def AboutView(request):
    return render(request, 'about.html')

def MenuView(request):
    items = Items.objects.all()
    list = ItemList.objects.all()
    return render(request, 'menu.html', {'items': items, 'list': list})


def BookTableView(request):
    if request.method == 'POST':
        user_name = request.POST.get('user_name')
        phone_number = request.POST.get('phone_number')
        user_email = request.POST.get('user_email')
        total_person = request.POST.get('total_person')
        booking_date = request.POST.get('booking_date')
        
        if user_name and user_email and total_person and booking_date:
            book = BookTable(
                Name=user_name,
                Phone_number=phone_number,
                Email=user_email,
                Total_Person=total_person,
                Booking_date=booking_date
            )
            book.save()
            messages.success(request, "Your table has been successfully booked!")
            return redirect('book_table')  # redirect to the same page

        messages.error(request, "Please fill in all required fields.")  # optional feedback
        return render(request, 'book_table.html')

    # For GET request, always return a response
    return render(request, 'book_table.html')

from django.shortcuts import render, redirect
from .models import Feedback

def FeedbackView(request):
    if request.method == "POST":
        user_name = request.POST.get('User_name')
        description = request.POST.get('Description')
        rating = request.POST.get('Rating')
        image = request.FILES.get('Image')  # optional

        # Save feedback
        feedback = Feedback(
            User_name=user_name,
            Description=description,
            Rating=rating,
        )
        if image:
            feedback.Image = image
        feedback.save()
        
        messages.success(request, "Thank you for your feedback!")
        return redirect('feedback')  # make sure your URL name is 'feedback'

    return render(request, 'feedback.html')
