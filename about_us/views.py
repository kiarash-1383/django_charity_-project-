from django.shortcuts import render
from accounts.models import *


def about_us(request):
    
    all_user = User.objects.all()

    return render(request , 'about_us.html' , {'users' : all_user})