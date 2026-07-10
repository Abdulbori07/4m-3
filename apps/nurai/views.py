from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Student

def index(request):
    students = Student.objects.all()
    return render(request, "index.html", locals())