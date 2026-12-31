from django.http import HttpResponse
from django.shortcuts import render
from .models import User

# Create your views here.
def index(request):
    # return HttpResponse("Hello from Jobify!")
    return render(request, 'jobifyapp/index.html')

def open_signup(request):
    return render(request, 'jobifyapp/signup.html')

def signup(request):
    if request.method == 'POST':
        # Get the form data from the request
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        try:
            User.objects.get(username=username)
            return HttpResponse("Username already exists. Please choose a different username.")
        except User.DoesNotExist:
            User.objects.create(username=username, 
                                email=email, 
                                password=password,
                                mobile=mobile,
                                address=address)
            return HttpResponse("Signup successful!")

def open_signin(request):
    return render(request, 'jobifyapp/signin.html')


