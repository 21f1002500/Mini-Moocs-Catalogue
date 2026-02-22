# Mini MOOC Course Portal

A lightweight Django application for managing a course catalog. Users can sign up, enroll in courses, and track their progress through lessons.

## Features
- User authentication (Signup/Login/Logout)
- Course listings and detailed descriptions
- Enrollment system (Only enrolled users can view lessons)
- Lesson progress tracking (Marks lessons as "Viewed" on visit)
- Responsive UI using Vanilla CSS
- Docker-ready configuration

## Getting Started

### Local Setup
1. **Install requirements**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Setup Database**:
   ```bash
   python manage.py migrate
   ```
3. **Create Admin**:
   ```bash
   python manage.py createsuperuser
   ```
4. **Run Server**:
   ```bash
   python manage.py runserver
   ```

### Running with Docker
```bash
docker-compose up --build
```
The application will be accessible at `http://localhost:8000`.

## Testing
To run the unit tests:
```bash
python manage.py test
```

## Admin Portal
Management of courses and lessons can be done via the Django admin at `/admin`.
