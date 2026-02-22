from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Employee
from datetime import datetime
from django.db.models import Q


def index(request):
    return render(request, 'index.html')


def all_emp(request):
    emps = Employee.objects.all()
    return render(request, 'view_all_emp.html', {'emps': emps})


def add_emp(request):
    if request.method == 'POST':
        Employee.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            salary=int(request.POST['salary']),
            bonus=int(request.POST['bonus']),
            phone=int(request.POST['phone']),
            dept_id=int(request.POST['dept']),
            role_id=int(request.POST['role']),
            hire_date=datetime.now()
        )
        return HttpResponse("Employee added successfully")

    return render(request, 'add_emp.html')


def remove_emp(request, emp_id=None):
    if emp_id:
        try:
            emp = Employee.objects.get(id=emp_id)
            emp.delete()
            return HttpResponse("Employee removed successfully")
        except Employee.DoesNotExist:
            return HttpResponse("Invalid Employee ID")

    emps = Employee.objects.all()
    return render(request, 'remove_emp.html', {'emps': emps})


def filter_emp(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        dept = request.POST.get('dept')
        role = request.POST.get('role')

        emps = Employee.objects.all()

        if name:
            emps = emps.filter(
                Q(first_name__icontains=name) |
                Q(last_name__icontains=name)
            )

        if dept:
            emps = emps.filter(dept__name__icontains=dept)

        if role:
            emps = emps.filter(role__name__icontains=role)

        return render(request, 'view_all_emp.html', {'emps': emps})

    return render(request, 'filter_emp.html')