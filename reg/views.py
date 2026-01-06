from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password
from .models import Registration
# Create your views here.
def register(request):
    if request.method == 'POST':
        Registration.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            email=request.POST['email'],
            password=make_password(request.POST['password']),
            phone=request.POST['phone']
        )

        return HttpResponse("Registered Successfully")

    return render(request, 'reg/registration.html')