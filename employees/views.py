from django.shortcuts import render
from django.shortcuts import get_object_or_404
from employees.models import Employee
from django.http import HttpResponse

# Create your views here.

def employees_details(request, pk):
    
    employee= get_object_or_404(Employee, pk=pk)
    context = {
        'employee': employee,
    }

    return render(request, 'employee_details.html',context )
