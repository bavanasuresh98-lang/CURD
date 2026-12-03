from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    return render(request, 'home.html', {'students': Student.objects.all()})

def add(request):
    if request.method == 'POST':
        Student.objects.create(name=request.POST['name'], email=request.POST['email'])
    return redirect('home')

def update(request, id):
    s = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        s.name = request.POST['name']
        s.email = request.POST['email']
        s.save()
        return redirect('home')
    return render(request, 'update.html', {'s': s})

def delete(request, id):
    get_object_or_404(Student, id=id).delete()
    return redirect('home')