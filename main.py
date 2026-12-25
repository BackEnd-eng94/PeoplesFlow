from fastapi import FastAPI, Request
from pydantic import BaseModel, EmailStr
from fastapi.templating import Jinja2Templates
from fastapi import HTTPException
from fastapi.staticfiles import StaticFiles

employees = [
    {"id": 1, "name": "John", "position": "Engineering Manager", "salary": 48000},
    {"id": 2, "name": "Sarah", "position": "Software Developer", "salary": 42000},
    {"id": 3, "name": "Mike", "position": "Project Manager", "salary": 58000},
    {"id": 4, "name": "Lisa", "position": "Frontend Developer", "salary": 68000},
    {"id": 5, "name": "Tom", "position": "UI/UX Designer", "salary": 35000},
    {"id": 6, "name": "Aman", "position": "Software Developer", "salary": 89000},
    {"id": 7, "name": "Emily", "position": "HR Specialist", "salary": 34000},
    {"id": 8, "name": "David", "position": "Data Analyst", "salary": 44000},
    {"id": 9, "name": "Sophia", "position": "Senior Data Engineer", "salary": 82000},
    {"id": 10, "name": "James", "position": "HR Specialist", "salary": 52000},
    {"id": 11, "name": "Olivia", "position": "Junior Developer", "salary": 30000},
    {"id": 12, "name": "Daniel", "position": "DevOps Engineer", "salary": 68000},
    {"id": 13, "name": "Emma", "position": "QA Engineer", "salary": 39000},
    {"id": 14, "name": "William", "position": "Database Administrator", "salary": 47000},
    {"id": 15, "name": "Charlotte", "position": "Business Analyst", "salary": 46000},
    {"id": 16, "name": "Oliver", "position": "Graduate Software Engineer", "salary": 29000},
    {"id": 17, "name": "Isabella", "position": "Cloud Engineer", "salary": 62000},
    {"id": 18, "name": "Harry", "position": "Senior Backend Developer", "salary": 74000},
    {"id": 19, "name": "Mia", "position": "Product Designer", "salary": 43000},
    {"id": 20, "name": "Hannah", "position": "IT Support Engineer", "salary": 68000},
    {"id": 21, "name": "Aman", "position": "Software Developer", "salary": 68000}

]

app= FastAPI()

templates = Jinja2Templates(directory = "templates")

app.mount("/static", StaticFiles(directory = "staticfiles"), name = "static")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request= request, name = 'employees.html')

@app.get("/employees/page")
def employees_page(request: Request):
    return templates.TemplateResponse(request = request, name = 'employees.html')

class Employee(BaseModel):

    name: str
    position: str
    salary: float 

@app.get("/employees/", status_code = 200)
def get_employees():
    return employees

@app.get("/employees/advanced_search")
def advanced_employee_search(employee_name: str | None = None, position: str | None = None, min_salary: float | None = None , max_salary: float | None = None):

    search = []

    for employee in employees:

        if employee_name is not None and employee_name.lower().strip() not in employee["name"].lower():
            continue

        if position is not None and position.lower().strip() not in employee["position"].lower():
            continue

        if min_salary is not None and employee["salary"] < min_salary:
            continue

        if max_salary is not None and employee["salary"] > max_salary:
            continue

        search.append(employee)

    return search


@app.get("/employees/{employee_id}", status_code = 200)
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(status_code = 404, detail = "Employee not found")


@app.post("/employees/", status_code = 201 )
def add_employee(employee: Employee):
    employee_id = len(employees) + 1
    new_employee = {"id": employee_id,
                    "name": employee.name,
                    "position": employee.position,
                    "salary": employee.salary
                    }

    employees.append(new_employee)
    return new_employee

class EmployeePromotion(BaseModel):

    position: str
    salary: float

@app.put("/employees/{employee_id}", status_code = 200 )
def promotion(employee_id: int, promotion: EmployeePromotion):
    for x in employees:
        if x["id"] == employee_id:
            x["position"] = promotion.position
            x["salary"] = promotion.salary
            return x

    raise HTTPException(status_code = 404, detail= "Employee not found")
    

@app.delete("/employees/{employee_id}", status_code = 204)
def delete_employee(employee_id: int):
    for x in employees:
        if x["id"] == employee_id:
            employees.remove(x)
            return
    raise HTTPException(status_code = 404, detail= "Employee not found")



@app.get("/employees/optional_search", status_code = 200)
def optional_search(position: str | None = None, min_salary: int | None = None ):

    search_list = []
    if position == None and min_salary != None:
        for x in employees:
            if x["salary"] >= min_salary:
                search_list.append(x)
        return search_list
    
    elif position != None and min_salary != None:
        for x in employees:
            if x["position"] == position and x["salary"] >= min_salary:
                search_list.append(x)
        return search_list
    
    elif position != None and min_salary == None:
        for x in employees:
            if x["position"] == position:
                search_list.append(x)
        return search_list 
    
    elif position == None and min_salary == None:
        for x in employees:
            search_list = employees
        return search_list

class NewEmployee(BaseModel):

    position: str
    salary: float
    email: EmailStr


@app.post("/employees/{employee_id}", status_code = 201 )

def create_employee(employee: NewEmployee):
    
    for x in employees:
        if x["email"] == employee.email:
            raise HTTPException(status_code= 409, detail = "Email already in use")

    employee_id = len(employees) + 1 

    new_employee = {"id": employee_id,
                    "position": employee.position,
                    "salary": employee.salary,
                    "email": employee.email
                    }
    employees.append(new_employee)
    return new_employee

class Employees(BaseModel):

    id: int
    name: str
    position: str
    salary: float

@app.get("/employees/salary_statistics", status_code = 200)
def salary_statistics():

    
    statistics = {}

    total_salary = 0

    salary_list = []

    total_employees = len(employees)

    for employee in employees:
        total_salary = total_salary + employee["salary"]

    if total_employees != 0:
        average_salary_float = total_salary/total_employees

        statistics["average_salary"] = average_salary_float

    else:
        average_salary_float = 0

    if total_employees != 0:
        for employee in employees:
            salary_list.append(employee["salary"])

        salary_list_sorted = sorted(salary_list, reverse = True )
        highest_salary = salary_list_sorted[0]
        lowest_salary = salary_list_sorted[len(employees)-1]

    else:
        highest_salary = 0
        lowest_salary = 0

    statistics["average_salary"] = average_salary_float
    statistics["highest_salary"] = highest_salary
    statistics["lowest_salary"] = lowest_salary
    statistics["total_employees"] = total_employees

    return statistics

print(salary_statistics())



@app.get("/employees/department_statistics", status_code = 200 )
def department_statistics():
    frequency_map = {}

    for employee in employees:
        if employee["position"] not in frequency_map:
            frequency_map[employee["position"]] = 1
        else:
            frequency_map[employee["position"]] = frequency_map[employee["position"]] +  1
    return frequency_map 




# @app.get("/employees/top_paid", status_code = 200)
# def top_paid():


       # id and salary
#     if len(employees) >=3:
#         salaries = []
#         for employee in employees:
#             salaries.append(employee["salary"]) 

#         salaries_sorted = sorted(salaries, reverse = True)

#         salaries_unique = []

#         for salary in salaries_sorted:
#             if salary not in salaries_unique:
#                 salaries_unique.append(salary)

#             else:
#                 pass


#         employees_salarywise =[]
#         for salary in salaries_unique:
#             for employee in employees:
#                 if employee["salary"] == salary:
#                     employees_salarywise.append(employee)

#         return employees_salarywise[:3]

#     elif len(employees)<3 and len(employees)>0:
#         return employees

#     else:
#         return None

# print(top_paid())

@app.get("/employees/top_paid", status_code = 200)
def top_paid():

    sorted_employees = sorted(employees, key = lambda employee: employee["salary"] , reverse = True)
    if len(employees) >= 3:
        return sorted_employees[:3]
    elif len(employees) <3 and len(employees) > 0:
        return sorted_employees
    else:
        return None


print(top_paid())

@app.get("/employees/advanced_search")
def advanced_employee_search(employee_name: str | None = None, position: str | None = None, min_salary: float | None = None , max_salary: float | None = None):

    search = []

    for employee in employees:

        if employee_name is not None and employee["name"] != employee_name:
            continue

        if position is not None and employee["position"] != position:
            continue

        if min_salary is not None and employee["salary"] < min_salary:
            continue

        if max_salary is not None and employee["salary"] > max_salary:
            continue

        search.append(employee)

    return search



