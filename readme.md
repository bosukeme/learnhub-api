# LearnHub API

LearnHub is a production-ready Learning Management System (LMS) backend API built with Django Rest Framework (DRF).

The system leverages DRF’s powerful features—**viewsets, serializers, permissions, throttling, and versioning**—to deliver a secure, modular, and extensible backend. LearnHub supports **role-based access control**, **course and content management**, **student enrollments**, **lesson-level progress tracking**, **course completion analytics**, **API versioning**, and **rate limiting**, making it suitable for both learning and production use.

---

## Features

### Authentication & Accounts

- Custom user model
- Roles: **Instructor** and **Student**
- Register & login endpoints
- Role-based permissions
- Auth throttling (anti-brute-force)

---

### Courses (Content Management)

- Course CRUD (Instructor-only create/update/delete)
- Public access to published courses
- Course ownership enforcement

---

### Modules & Lessons

- Nested structure: **Course → Module → Lesson**
- Ordered modules and lessons
- Instructor-only modifications
- Read-only access for students

---

### Enrollments

- Students can enroll in courses
- Unique enrollment enforcement
- Enrollment completion tracking

---

### Progress Tracking

- Lesson-level completion tracking
- Auto-compute course completion %
- Auto-mark course as completed at 100%
- Completion timestamps

---

### Instructor Analytics

- View student progress per course
- Completion percentage per student

---

### Student Dashboard

- List enrolled courses
- View completion percentage per course
- Completed vs in-progress status

---

### API Versioning

- URL-based versioning
- `/api/v1/` (current)
- Ready for `/api/v2/`

---

### Throttling & Rate Limiting

- Anonymous users: `100/day`
- Authenticated users: `1000/day`
- Auth endpoints: `10/min`
- Protects against abuse & brute force attacks

---

### Testing

- Full test coverage using `APITestCase`
- Per-app test isolation
- Permission, CRUD, and edge-case testing

---

## Tech Stack

- Python
- Django Rest Framework
- PostgreSQL
- Docker

## Environment Setup

1. Clone the repository

```bash
git clone https://github.com/bosukeme/learnhub-api.git
cd learnhub-api
```

2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venn/bin/activate  # Linux, MacOS
```

3. Install Dependencies

```bash
pip install -r requirements.txt
```

4. Configure environment variables:

```bash
SECRET_KEY=
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=
```

5. Run Migrations

```bash
python manage.py migrate
```

## Run Server locally

```sh
python manage.py runserver
```

## Run Server with docker

```sh
docker-compose up --build
```

## Access the API

```sh
API Server: http://127.0.0.1:8000
Swagger UI: http://127.0.0.1:8000/api/v1/docs/
```

## Running Tests

- Run all tests:

```bash
python manage.py test
```

- Run per app:

```bash
python manage.py test accounts
python manage.py test courses
python manage.py test enrollments
python manage.py test progress
```

## Contributing

If you would like to contribute, please follow these steps:

1. Fork repo.
2. Create feature branch: `git checkout -b feature/your-feature`.
3. Commit changes and push.
4. Open a Pull Request.

## Author

Ukeme Wilson

- <a href="https://www.linkedin.com/in/ukeme-wilson-4825a383/">Linkedin</a>.
- <a href="https://medium.com/@ukemeboswilson">Medium</a>.
- <a href="https://www.ukemewilson.site/">Website</a>.
