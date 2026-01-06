from django.shortcuts import render, redirect
from django.contrib.auth.hashers import check_password
from reg.models import Registration

def logout_view(request):
    request.session.flush()
    return redirect('login')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Registration.objects.get(email=email)
        except Registration.DoesNotExist:
            return  render(request, 'log/login.html',  {'error': 'Invalid Credentials'})


        if check_password(password, user.password):

            request.session['user_id']=user.id
            request.session['email']=user.email

            return render( request, "log/login.html", {'Success': 'Login Successfully!'})
        return render(request, 'log/login.html',{'error': 'Invalid Credentials'})
    return render(request, 'log/login.html')