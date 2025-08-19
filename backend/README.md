# Django Forum Backend

A Django REST API backend for a forum/discussion application.

## Features

- **Categories**: Organize discussions by categories
- **Discussions**: Create and manage discussion threads
- **Replies**: Reply to discussions
- **User Profiles**: Extended user profiles with avatars and bio
- **Authentication**: Built-in Django authentication
- **Admin Interface**: Django admin for content management
- **REST API**: Full REST API with Django REST Framework

## Installation

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   ```bash
   copy .env.example .env
   # Edit .env file with your settings
   ```

4. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser:**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Categories
- `GET /api/categories/` - List all categories

### Discussions
- `GET /api/discussions/` - List discussions (with optional category filter)
- `POST /api/discussions/` - Create new discussion (authenticated)
- `GET /api/discussions/{id}/` - Get discussion details
- `PUT /api/discussions/{id}/` - Update discussion (author only)
- `DELETE /api/discussions/{id}/` - Delete discussion (author only)
- `GET /api/discussions/recent/` - Get recent discussions

### Replies
- `GET /api/discussions/{id}/replies/` - List replies for a discussion
- `POST /api/discussions/{id}/replies/` - Create reply (authenticated)
- `PUT /api/replies/{id}/` - Update reply (author only)
- `DELETE /api/replies/{id}/` - Delete reply (author only)

### Users
- `GET /api/users/{id}/profile/` - Get user profile

## Models

- **Category**: Discussion categories
- **Discussion**: Main discussion threads
- **Reply**: Replies to discussions
- **UserProfile**: Extended user information

## Admin Interface

Access the admin interface at `/admin/` to manage:
- Categories
- Discussions
- Replies
- User profiles
- Users

## CORS Configuration

The backend is configured to accept requests from:
- `http://localhost:3000` (React apps)
- `http://localhost:8081` (Expo apps)

## Development

To add new features:
1. Create models in `forum/models.py`
2. Create serializers in `forum/serializers.py`
3. Create views in `forum/views.py`
4. Add URL patterns in `forum/urls.py`
5. Run migrations: `python manage.py makemigrations && python manage.py migrate`
