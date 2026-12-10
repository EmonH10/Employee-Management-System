from django.shortcuts import render
from .models import Employee
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.

def built_response(message, status, data = None, errors = None):

    response_data = {
        'message' : message
    }

    if errors:
        response_data['errors'] = errors

    if data:
        response_data['data'] = data

    return Response(response_data,status = status)


@api_view(['GET','POST'])
def employee_display_view(request):

    if request.method == "GET":

        employees = Employee.objects.all()

        emp_list = []

        for employee in employees:

            emp_dict = {
                'id' : employee.id,
                'name' : employee.name,
                'email' : employee.email,
                'role' : employee.role,
                'salary' : employee.salary,
                'address' : employee.address
            }

            emp_list.append(emp_dict)

        return built_response("Employee List is shown" , 200,data = emp_list)


    if request.method == "POST":

        data = request.data

        Employee.objects.create(**data)

        return built_response("Employee created successfully", 201, data = data)



@api_view(['GET','PUT','PATCH','DELETE'])
def employee_details_view(request ,employee_id):

    try:
        employee = Employee.objects.get(id = employee_id)

    except Employee.DoesNotExist:
        return built_response("Employee Not Found", status = 404)


    if request.method == "GET":

        emp_dict = {
            'id' : employee.id,
            'name' : employee.name,
            'email' : employee.email,
            'salary' : employee.salary,
            'role' : employee.role,
            'address' : employee.address
        }

        return built_response("Employee Found Successfully",status = 200, data = emp_dict)

    if request.method == "PUT":

        employee_data = request.data

        list_field = ["name","email","salary","role","address"]

        missing_fields = []

        for field in list_field:

            if field not in employee_data:
                missing_fields.append(field)

        if missing_fields:

            return built_response("All Fields are required", status = 400, data = employee_data, errors=missing_fields)

        employee.name = employee_data['name']
        employee.email = employee_data['email']
        employee.salary = employee_data['salary']
        employee.role = employee_data['role']
        employee.address = employee_data['address']

        employee.save()

        return built_response("Employee details replaced successfully", status= 200, data = employee_data)


    if request.method == "PATCH":

        employee_data = request.data

        employee.name = employee_data.get('name',employee.name)
        employee.email = employee_data.get('email',employee.email)
        employee.role = employee_data.get('role', employee.role)
        employee.salary = employee_data.get('salary',employee.salary)
        employee.address  = employee_data.get('address', employee.address)

        employee.save()

        return built_response("Employee details upadted successfully", status= 200, data = employee_data)



    if request.method == "DELETE":

        employee.delete()

        data = {
            'name' : employee.name,
            'email' : employee.email,
            'salary' : employee.salary,
            'role' : employee.role,
            'address' : employee.address
        }

        return built_response('Employee details deleted successfully', status = 200, data = data)