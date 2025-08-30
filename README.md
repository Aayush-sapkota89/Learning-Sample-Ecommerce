# EcomStore - React + Django Ecommerce

A full-stack ecommerce application built with React (frontend) and Django (backend).

## Features

### Frontend (React + TypeScript)
- Modern, responsive design with Tailwind CSS
- Product browsing and search
- Shopping cart functionality
- User authentication (login/register)
- Order management
- Category filtering and sorting

### Backend (Django + DRF)
- RESTful API with Django REST Framework
- User authentication and profiles
- Product and category management
- Order processing with inventory management
- Admin interface for content management

## Quick Start

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the setup script (migrations, sample data, superuser):
   ```bash
   python run_server.py
   ```

The Django server will start at `http://localhost:8000`

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

The React app will start at `http://localhost:5173`

## Admin Access

- URL: `http://localhost:8000/admin/`
- Username: `admin`
- Password: `admin123`

## API Endpoints

### Products
- `GET /api/products/` - List all products
- `GET /api/products/{id}/` - Get product details
- `GET /api/products/featured/` - Get featured products
- `GET /api/products/categories/` - List categories

### Authentication
- `POST /api/accounts/register/` - User registration
- `POST /api/accounts/login/` - User login
- `POST /api/accounts/logout/` - User logout
- `GET /api/accounts/me/` - Get current user

### Orders
- `GET /api/orders/` - List user orders
- `POST /api/orders/create/` - Create new order
- `GET /api/orders/{id}/` - Get order details

## Project Structure

```
├── frontend/                 # React TypeScript frontend
│   ├── src/
│   │   ├── components/       # Reusable components
│   │   ├── context/          # React context providers
│   │   ├── pages/            # Page components
│   │   ├── services/         # API services
│   │   └── types/            # TypeScript type definitions
│   └── ...
├── backend/                  # Django backend
│   ├── ecommerce/            # Main Django project
│   ├── products/             # Products app
│   ├── orders/               # Orders app
│   ├── accounts/             # User accounts app
│   └── ...
└── README.md
```

## Technologies Used

### Frontend
- React 18 with TypeScript
- Vite for build tooling
- Tailwind CSS for styling
- React Router for navigation
- Axios for API calls
- Lucide React for icons

### Backend
- Django 4.2
- Django REST Framework
- SQLite database (development)
- Django CORS Headers
- Pillow for image handling

## Development Notes

- The backend includes sample data that gets populated automatically
- CORS is configured to allow requests from the React development server
- The frontend uses context providers for state management (auth and cart)
- All API calls include proper error handling
- The design follows modern ecommerce UX patterns with responsive layouts