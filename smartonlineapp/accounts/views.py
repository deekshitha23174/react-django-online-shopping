
from django.shortcuts import render, redirect
from .forms import RegisterForm

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


# REGISTRATION
def registeruser(request):

    if request.method == 'POST':

        dataform = RegisterForm(request.POST)

        if dataform.is_valid():

            uname = dataform.cleaned_data['username']
            pwd = dataform.cleaned_data['password']
            email = dataform.cleaned_data['email']

            User.objects.create_user(
                username=uname,
                password=pwd,
                email=email
            )

            return redirect('loginurl')

    else:
        dataform = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': dataform}
    )


# LOGIN
def loginuser(request):

    if request.method == 'POST':

        uname = request.POST.get('uname')
        pwd = request.POST.get('pwd')

        uobj = authenticate(
            request,
            username=uname,
            password=pwd
        )

        if uobj is not None:
            login(request, uobj)
            return redirect('homeurl')

        return render(request, 'accounts/login.html', {
            'error': 'Invalid username or password!'
        })

    return render(request, 'accounts/login.html')


# LOGOUT
def logoutuser(request):

    logout(request)

    return redirect('loginurl')
