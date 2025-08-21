# ERP User & Role Management System

A complete ERP system with Django REST Framework backend and React frontend, featuring JWT authentication and role-based access control.

## Features

### Backend (Django)
- **JWT Authentication** with automatic token refresh
- **Role-based Access Control** (Admin, Manager, Employee)
- **MySQL Database** integration
- **RESTful API** endpoints
- **Custom User Model** with role management

### Frontend (React)
- **Modern UI** with Tailwind CSS
- **Protected Routes** based on user roles
- **Role-specific Dashboards**
- **Responsive Design**
- **State Management** with Context API

## User Roles & Permissions

### Admin
- Full CRUD operations on all users
- View all system statistics
- Manage user roles and permissions

### Manager
- View all employees (read-only)
- Cannot edit admins or other managers
- Access to employee directory

### Employee
- View and edit own profile only
- Personal dashboard with profile management

## Project Structure

```
erp-system/
├── backend/                 # Django REST API
│   ├── erp_backend/        # Main Django project
│   ├── users/              # User management app
│   ├── requirements.txt    # Python dependencies
│   └── manage.py
└── frontend/               # React application
    ├── src/
    │   ├── components/     # React components
    │   ├── context/        # Authentication context
    │   └── services/       # API services
    ├── package.json
    └── tailwind.config.js
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+
- MySQL Server
- Git

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure MySQL Database:**
   - Create a MySQL database named `erp_database`
   - Update database credentials in `erp_backend/settings.py` if needed:
     ```python
     DATABASES = {
         "default": {
             "ENGINE": "django.db.backends.mysql",
             "NAME": "erp_database",
             "USER": "root",
             "PASSWORD": "your_password",
             "HOST": "localhost",
             "PORT": "3306",
         }
     }
     ```

5. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser (Admin):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start Django server:**
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start React development server:**
   ```bash
   npm start
   ```

## API Endpoints

### Authentication
- `POST /api/register/` - Register new user
- `POST /api/login/` - User login

### User Management
- `GET /api/profile/` - Get current user profile
- `PATCH /api/profile/` - Update current user profile
- `GET /api/users/` - List users (Admin/Manager)
- `POST /api/users/create/` - Create user (Admin only)
- `GET /api/users/{id}/` - Get user details
- `PATCH /api/users/{id}/` - Update user (Admin only)
- `DELETE /api/users/{id}/` - Delete user (Admin only)

## Usage

1. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000/api

2. **Login with different roles:**
   - Use the superuser account for Admin access
   - Create Manager and Employee accounts through the Admin dashboard

3. **Test role-based access:**
   - **Admin**: Full user management capabilities
   - **Manager**: View-only access to employee list
   - **Employee**: Personal profile management only

## Technology Stack

### Backend
- Django 4.2.7
- Django REST Framework 3.14.0
- SimpleJWT for authentication
- MySQL with mysqlclient
- CORS headers for frontend integration

### Frontend
- React 18.2.0
- React Router DOM 6.8.0
- Axios for API calls
- Tailwind CSS for styling
- Context API for state management

## Security Features

- JWT token-based authentication
- Automatic token refresh
- Role-based route protection
- CORS configuration
- Password validation
- Secure API endpoints

## Development Notes

- The system uses MySQL database (configurable in settings.py)
- JWT tokens expire after 60 minutes with 7-day refresh tokens
- All API endpoints require authentication except login/register
- Frontend automatically handles token refresh
- Responsive design works on desktop and mobile devices
