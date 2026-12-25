# PeopleFlow

Employee management application built with Python, FastAPI and JavaScript.

## Features
- View employees
- Add employees
- Search by name and position
- Filter by salary range
- Dynamic employee table

## Technologies
- Python 3.12.5
- FastAPI
- JavaScript
- HTML
- CSS
- Docker

## Installation

Clone the repository:

    git clone <repository-url>
    cd PeopleFlow

Create a virtual environment:

    python -m venv .venv

Activate the environment:

    .venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

## Run Application

    uvicorn main:app --reload

Open your browser:

    http://127.0.0.1:8000

API documentation:

    http://127.0.0.1:8000/docs

## Docker

Build the image:

    docker build -t peopleflow .

Run the container:

    docker run -p 8000:8000 peopleflow

Open:

    http://127.0.0.1:8000

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/employees/` | Get all employees |
| GET | `/employees/{employee_id}` | Get employee by ID |
| GET | `/employees/advanced_search` | Search employees |
| POST | `/employees/` | Add employee |

## Database

Currently uses an in-memory Python list. Employee records reset when the application restarts.

PostgreSQL integration planned.

## Author

Aman Kharabanda

GitHub: https://github.com/BackEnd-eng94

## Copyright

Copyright (c) 2026 Aman Kharabanda. All rights reserved.