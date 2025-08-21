# ERP Frontend - Vite + React + JSX

Modern React frontend built with Vite for the ERP User & Role Management System.

## Features

- **Vite + React 18** - Fast development with modern JSX
- **Tailwind CSS** - Modern responsive styling
- **React Router v6** - Client-side routing with protected routes
- **Axios** - HTTP client with interceptors for JWT handling
- **Role-based Authentication** - Admin, Manager, Employee dashboards
- **Modern React Patterns** - Hooks, Context API, functional components

## Project Structure

```
src/
├── components/
│   ├── dashboards/
│   │   ├── AdminDashboard.jsx
│   │   ├── ManagerDashboard.jsx
│   │   └── EmployeeDashboard.jsx
│   ├── Dashboard.jsx
│   ├── Login.jsx
│   ├── ProtectedRoute.jsx
│   ├── UserForm.jsx
│   └── UserList.jsx
├── context/
│   └── AuthContext.jsx
├── services/
│   └── api.js
├── App.jsx
├── main.jsx
└── index.css
```

## Installation

```bash
cd frontend-new
npm install
npm run dev
```

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## Environment

- Development server runs on http://localhost:3000
- API proxy configured for http://localhost:8000/api
- Hot module replacement enabled

## Components

### Authentication
- **AuthContext** - Global authentication state management
- **Login** - Modern login form with error handling
- **ProtectedRoute** - Route protection based on authentication and roles

### Dashboards
- **AdminDashboard** - Full CRUD operations, user statistics
- **ManagerDashboard** - Read-only employee directory
- **EmployeeDashboard** - Personal profile management

### User Management
- **UserList** - Responsive table with role badges and actions
- **UserForm** - Modal form for creating/editing users

## API Integration

- Automatic JWT token handling
- Token refresh on expiration
- Error handling and user feedback
- Proxy configuration for development

## Styling

- Tailwind CSS for utility-first styling
- Responsive design for mobile and desktop
- Consistent color scheme and spacing
- Smooth transitions and hover effects
