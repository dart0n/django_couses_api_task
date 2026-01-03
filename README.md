# Course Catalog API

A Django REST Framework API for managing a course catalog with full CRUD operations, search, and filtering capabilities.

## Features

- **Add a course** to the catalog
- **Display a list** of all courses
- **Display course details** by ID
- **Search courses** by name and filter by dates
- **Update course** attributes (full or partial)
- **Delete courses**

## Course Attributes

- `title`: Course title (string, max 200 characters)
- `start_date`: Course start date (date)
- `end_date`: Course end date (date)
- `number_of_lectures`: Number of lectures (positive integer, minimum 1)
- `created_at`: Timestamp of creation (auto-generated)
- `updated_at`: Timestamp of last update (auto-generated)

## Technology Stack

- **Python 3.12+**
- **Django 6.0**
- **Django REST Framework 3.15+**
- **SQLite** (default database)
- **Poetry** (dependency management)
- **environs** (environment variable management)

## Prerequisites

- Python 3.12 or higher
- Poetry (install from [poetry.pypa.io](https://python-poetry.org/docs/#installation))

## Installation

1. **Clone the repository:**

   ```bash
   git clone <repository-url>
   ```

2. **Install dependencies using Poetry:**

   ```bash
   poetry install
   ```

3. **Set up environment variables:**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set your `SECRET_KEY`. You can generate a new secret key with:

   ```bash
   poetry run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

4. **Activate the Poetry shell:**

   ```bash
   poetry shell
   ```

   Or run commands with `poetry run` prefix.

5. **Run database migrations:**

   ```bash
   poetry run python manage.py migrate
   ```

6. **Create a superuser (optional, for admin access):**
   ```bash
   poetry run python manage.py createsuperuser
   ```

## Running the Development Server

Start the Django development server:

```bash
poetry run python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

All endpoints return JSON responses.

### Base URL

```
http://127.0.0.1:8000/api/
```

### Endpoints

#### 1. List All Courses

**GET** `/api/courses/`

Returns a list of all courses.

**Response:**

```json
[
  {
    "id": 1,
    "title": "Python Basics",
    "start_date": "2024-01-01",
    "end_date": "2024-01-31",
    "number_of_lectures": 10,
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
]
```

#### 2. Get Course by ID

**GET** `/api/courses/{id}/`

Returns detailed information about a specific course.

**Response:**

```json
{
  "id": 1,
  "title": "Python Basics",
  "start_date": "2024-01-01",
  "end_date": "2024-01-31",
  "number_of_lectures": 10,
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### 3. Create a New Course

**POST** `/api/courses/`

Creates a new course in the catalog.

**Request Body:**

```json
{
  "title": "Django Advanced",
  "start_date": "2024-02-01",
  "end_date": "2024-02-28",
  "number_of_lectures": 15
}
```

**Response:** `201 Created` with the created course object.

#### 4. Update a Course (Full)

**PUT** `/api/courses/{id}/`

Updates all fields of a course.

**Request Body:**

```json
{
  "title": "Updated Course Title",
  "start_date": "2024-03-01",
  "end_date": "2024-03-31",
  "number_of_lectures": 20
}
```

**Response:** `200 OK` with the updated course object.

#### 5. Update a Course (Partial)

**PATCH** `/api/courses/{id}/`

Updates only specified fields of a course.

**Request Body:**

```json
{
  "title": "Partially Updated Title"
}
```

**Response:** `200 OK` with the updated course object.

#### 6. Delete a Course

**DELETE** `/api/courses/{id}/`

Deletes a course from the catalog.

**Response:** `204 No Content`

#### 7. Search and Filter Courses

**GET** `/api/courses/search/` or **GET** `/api/courses/?title={title}&start_date={date}&end_date={date}`

Search courses by title and filter by dates.

**Query Parameters:**

- `title`: Search by course title (case-insensitive partial match)
- `start_date`: Filter courses with `start_date >= start_date` (format: YYYY-MM-DD)
- `end_date`: Filter courses with `end_date <= end_date` (format: YYYY-MM-DD)

**Example:**

```
GET /api/courses/?title=Python&start_date=2024-01-01&end_date=2024-12-31
```

**Response:** List of matching courses.

## Example API Usage

### Using cURL

**Create a course:**

```bash
curl -X POST http://127.0.0.1:8000/api/courses/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Python Basics",
    "start_date": "2024-01-01",
    "end_date": "2024-01-31",
    "number_of_lectures": 10
  }'
```

**List all courses:**

```bash
curl http://127.0.0.1:8000/api/courses/
```

**Get course by ID:**

```bash
curl http://127.0.0.1:8000/api/courses/1/
```

**Search courses:**

```bash
curl "http://127.0.0.1:8000/api/courses/?title=Python&start_date=2024-01-01"
```

**Update a course:**

```bash
curl -X PATCH http://127.0.0.1:8000/api/courses/1/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Title"}'
```

**Delete a course:**

```bash
curl -X DELETE http://127.0.0.1:8000/api/courses/1/
```

## Testing

Run the test suite:

```bash
poetry run pytest
```

Run tests with coverage:

```bash
poetry run pytest --cov=courses --cov-report=html
```

View coverage report:

```bash
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
```

## Validation Rules

- `title`: Required, maximum 200 characters
- `start_date`: Required, must be a valid date
- `end_date`: Required, must be a valid date and must be after `start_date`
- `number_of_lectures`: Required, must be a positive integer (minimum 1)

## Admin Interface

Access the Django admin interface at:

```
http://127.0.0.1:8000/admin/
```

Use the superuser credentials created during setup.

## Project Structure

```
py_dj_test_task_yal/
├── course_catalog/
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Root URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── courses/                 # Courses app
│   ├── __init__.py
│   ├── admin.py            # Admin configuration
│   ├── models.py           # Course model
│   ├── serializers.py      # DRF serializers
│   ├── views.py            # API views
│   ├── urls.py             # App URL configuration
│   ├── tests.py            # Test suite
│   └── migrations/         # Database migrations
├── manage.py
├── pyproject.toml          # Poetry configuration
├── poetry.lock             # Locked dependencies
├── db.sqlite3              # SQLite database (created after migrate)
└── README.md
```

## Development

### Code Quality

The project includes development dependencies for code quality:

- **Black**: Code formatting
- **isort**: Import sorting
- **flake8**: Linting
- **mypy**: Type checking

Run code formatting:

```bash
poetry run black .
poetry run isort .
```

Run linting:

```bash
poetry run flake8 .
```
