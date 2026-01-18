from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def solutions(request):
    return render(request, 'solutions.html')

def drivepay(request):
    return render(request, 'drivepay.html')

def impact(request):
    return render(request, 'impact.html')

def roadmap(request):
    return render(request, 'roadmap.html')

def contact(request):
    return render(request, 'contact.html')
