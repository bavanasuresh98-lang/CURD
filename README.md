# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
## PROGRAM

### students/models.py
```python
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
```

### students/views.py
```python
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
```

### studentproject/urls.py
```python
from django.urls import path
from students import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add, name='add'),
    path('update/<int:id>/', views.update, name='update'),
    path('delete/<int:id>/', views.delete, name='delete'),
]
```

### students/templates/home.html
```html
<h2>Student Records</h2>
<form method="post" action="{% url 'add' %}">
  {% csrf_token %}
  <input name="name" placeholder="Name" required>
  <input name="email" type="email" placeholder="Email" required>
  <button>Add</button>
</form>
<br>
<table border="1" cellpadding="8">
  <tr><th>ID</th><th>Name</th><th>Email</th><th>Actions</th></tr>
  {% for s in students %}
  <tr>
    <td>{{ s.id }}</td><td>{{ s.name }}</td><td>{{ s.email }}</td>
    <td><a href="{% url 'update' s.id %}">Edit</a> |
        <a href="{% url 'delete' s.id %}">Delete</a></td>
  </tr>
  {% endfor %}
</table>
```

### students/templates/update.html
```html
<h2>Update Student</h2>
<form method="post">
  {% csrf_token %}
  <input name="name" value="{{ s.name }}" required>
  <input name="email" type="email" value="{{ s.email }}" required>
  <button>Update</button>
</form>
```


## OUTPUT
![Add](output/add.png)
![View](output/view.png)
![Edit page](output/edit_page.png)
![Update form](output/update_page.png)
![After update](output/after_update.png)
![Delete](output/delete.png)


## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


