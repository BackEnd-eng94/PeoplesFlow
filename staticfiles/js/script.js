console.log("Employee management application loaded...");



function render_employees(data){
    const table = document.getElementById('employee-table');
    table.innerHTML = "";

    for (const employee of data){
        const row = document.createElement('tr');

        const idCell = document.createElement('td');
        idCell.textContent = employee.id;

        const nameCell = document.createElement('td');
        nameCell.textContent = employee.name;

        const positionCell = document.createElement('td');
        positionCell.textContent = employee.position;

        const salaryCell = document.createElement('td');
        salaryCell.textContent = employee.salary;

        row.appendChild(idCell);
        row.appendChild(nameCell);
        row.appendChild(positionCell);
        row.appendChild(salaryCell);

        table.appendChild(row);

    }

}

async function get_employees(){

    const response = await fetch("/employees/");

    const data = await response.json();

    render_employees(data);

    // for(const employee of data){

    //     const row = document.createElement("tr");

    //     const idCell = document.createElement("td");
    //     idCell.textContent = employee.id;

    //     const nameCell = document.createElement("td");
    //     nameCell.textContent = employee.name;
        
    //     const positionCell = document.createElement("td");
    //     positionCell.textContent = employee.position;

    //     const salaryCell = document.createElement("td");
    //     salaryCell.textContent = employee.salary;

    //     row.appendChild(idCell);
    //     row.appendChild(nameCell);
    //     row.appendChild(positionCell);
    //     row.appendChild(salaryCell);
    //     employeeTable.appendChild(row);
    // }
}


async function advanced_search(){

    const searchButton = document.getElementById('search-button');

    searchButton.addEventListener("click", async function(){

        const params = new URLSearchParams();

        console.log("Search button clicked");

        const employeeName = document.getElementById('employee-name').value;

        const position = document.getElementById('position').value;

        const minSalary = document.getElementById('min-salary').value;

        const maxSalary = document.getElementById('max-salary').value;




        if (employeeName) params.append('employee_name', employeeName);

        if (position) params.append('position', position);

        if (minSalary) params.append('min_salary', minSalary);

        if (maxSalary) params.append('max_salary', maxSalary);

        const url = `/employees/advanced_search?${params.toString()}`

        const response = await fetch(url);

        const searchResult = await response.json();

        render_employees(searchResult);
   

    });
}


async function add_employee(){

    const addButton = document.getElementById('add-employee-button');

    addButton.addEventListener("click", async function(){

        const employeeId = Number(document.getElementById('add-employee-id').value);

        const employeeName = document.getElementById('add-employee-name').value;

        const employeePosition = document.getElementById('add-employee-position').value;

        const employeeSalary = Number(document.getElementById('add-employee-salary').value);

        console.log("Button pressed!")


        const newEmployeeData = {"id": employeeId, "name": employeeName, "position": employeePosition, "salary": employeeSalary};

        const addHeaders = {"Content-Type": "application/json"}

        const response = await fetch ('/employees/', {method: "POST", headers: addHeaders, body: JSON.stringify(newEmployeeData) });

        const newEmployee = await response.json();

        const table = document.getElementById('employee-table');

        const row = document.createElement('tr');

        const idCell = document.createElement('td');
        idCell.textContent = newEmployee.id;

        const nameCell = document.createElement('td');
        nameCell.textContent = newEmployee.name;

        const positionCell = document.createElement('td');
        positionCell.textContent = newEmployee.position;

        const salaryCell = document.createElement('td');
        salaryCell.textContent = newEmployee.salary;

        row.appendChild(idCell);
        row.appendChild(nameCell);
        row.appendChild(positionCell);
        row.appendChild(salaryCell);

        table.appendChild(row);


    });

}


get_employees();
advanced_search();
add_employee();



