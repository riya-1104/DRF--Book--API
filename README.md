# DRF Book API

A RESTful Book Management API built using **Django REST Framework (DRF)** and **PostgreSQL**. This project provides secure CRUD operations, JWT authentication, user-based permissions, filtering, searching, pagination, and interactive API documentation.

## Features

- **CRUD Operations:** Create, retrieve, update, and delete books.
- **JWT Authentication:** Secure API access using access and refresh tokens.
- **User-Based Permissions:** Only authenticated users can access the API. Users can modify or delete only their own books.
- **Automatic Ownership:** The logged-in user is automatically assigned as the book owner.
- **Filtering:** Filter books by author.
- **Searching:** Search books by title and author.
- **Pagination:** Retrieve books in smaller pages.
- **API Documentation:** Interactive API documentation using Swagger UI.
- **PostgreSQL Database:** Cloud-hosted database using Neon.

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- Neon Database
- Simple JWT
- Django Filter
- drf-spectacular
- Git & GitHub

## Project Structure

```text
DRF-BOOK-API/
│
├── book_api/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── library/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── permissions.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/riya-1104/DRF--Book--API.git
cd DRF--Book--API
```

### 2. Create a virtual environment

```bash
python -m venv env
```

### 3. Activate the virtual environment

Windows:

```bash
env\Scripts\activate
```

### 4. Install dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt django-filter drf-spectacular psycopg[binary] python-decouple
```

### 5. Configure environment variables

Create a `.env` file in the project root directory and add:

```env
SECRET_KEY=your_django_secret_key
DATABASE_URL=your_postgresql_connection_string
```

**Note:** Never share or commit your `.env` file.

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/books/` | List all books |
| POST | `/api/books/` | Create a book |
| GET | `/api/books/{id}/` | Retrieve a book |
| PUT | `/api/books/{id}/` | Update a book |
| PATCH | `/api/books/{id}/` | Partially update a book |
| DELETE | `/api/books/{id}/` | Delete a book |

### Authentication Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/token/` | Obtain JWT access and refresh tokens |
| POST | `/api/token/refresh/` | Refresh access token |

### Filtering and Searching

Filter books by author:

`/api/books/?author=J.K. Rowling`

Search by title or author:

`/api/books/?search=Harry`

Pagination:

`/api/books/?page=2`

## API Documentation

Interactive API documentation is available through Swagger UI:

`http://127.0.0.1:8000/api/docs/`

## Database

This project uses PostgreSQL hosted on **Neon**. Database credentials are managed through environment variables using `python-decouple`.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building REST APIs using Django REST Framework.
- Implementing JWT-based authentication.
- Understanding serializers, viewsets, and routers.
- Implementing custom object-level permissions.
- Integrating PostgreSQL with Django.
- Adding filtering, searching, and pagination.
- Documenting APIs using Swagger.
- Managing code using Git and GitHub.

---

**Developed as a hands-on backend development project.**
