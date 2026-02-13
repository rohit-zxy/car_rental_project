# Car Rental Project

A Flask + SQLite web application for a car rental workflow with customer and admin experiences.

## What this project does

- User registration, login, logout
- Customer car browsing with search/filter by:
  - keyword (brand/model)
  - transmission
  - fuel type
  - price range
- Rental booking with server-side date validation and total cost calculation
- Customer dashboard to track rentals and cancel eligible bookings
- Profile update (name, email, phone, optional password change)
- Admin dashboard with fleet/user/rental stats
- Admin car management (add, edit, delete)
- Admin rental status management
- Custom 404 and 500 pages

## Tech stack

- Backend: Flask 3, Flask-SQLAlchemy, SQLAlchemy
- Database: SQLite
- Auth/security: Werkzeug password hashing + session-based auth
- Frontend: Jinja2 templates, Bootstrap, custom CSS/JS

## Project structure

```text
car_rental_project/
├── app.py
├── requirements.txt
├── README.md
├── QUICKSTART.txt
├── static/
│   ├── css/style.css
│   └── js/main.js
└── templates/
    ├── base.html
    ├── index.html
    ├── cars.html
    ├── book_rental.html
    ├── login.html
    ├── register.html
    ├── customer_dashboard.html
    ├── profile.html
    ├── admin_dashboard.html
    ├── admin_cars.html
    ├── admin_rentals.html
    ├── add_car.html
    ├── edit_car.html
    ├── 404.html
    └── 500.html
```

## Prerequisites

- Python 3.8+
- `pip`

## Setup

1. Create and activate virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python app.py
```

4. Open in browser:

- [http://localhost:5001](http://localhost:5001)

Notes:
- App is configured to run on port `5001` in `app.py`.
- On first run, the app creates the SQLite database and seed data automatically.

## Seed accounts (auto-created on first run)

- Admin
  - username: `admin`
  - password: `admin123`
- Customer
  - username: `john_doe`
  - password: `password123`

## Core routes

### Public

- `GET /` home page
- `GET /cars` browse/filter cars
- `GET|POST /register` register user
- `GET|POST /login` login
- `GET /logout` logout

### Customer (`login_required`)

- `GET|POST /book/<car_id>` book a car
- `GET /customer/dashboard` customer rentals dashboard
- `GET /customer/cancel/<rental_id>` cancel rental (only Pending/Confirmed)
- `GET|POST /profile` edit profile and optional password

### Admin (`admin_required`)

- `GET /admin/dashboard` admin metrics + recent rentals
- `GET /admin/cars` car list
- `GET|POST /admin/cars/add` add car
- `GET|POST /admin/cars/edit/<car_id>` edit car
- `GET /admin/cars/delete/<car_id>` delete car
- `GET /admin/rentals` list rentals
- `GET /admin/rentals/update/<rental_id>/<status>` update status

Valid rental statuses:
- `Pending`
- `Confirmed`
- `Completed`
- `Cancelled`

## Data model

### `users`

- `id` (PK)
- `username` (unique, required)
- `email` (unique, required)
- `password_hash` (required)
- `full_name` (required)
- `phone`
- `is_admin` (default: false)
- `created_at`

### `cars`

- `id` (PK)
- `brand` (required)
- `model` (required)
- `year` (required)
- `color`
- `seats` (required)
- `transmission`
- `fuel_type`
- `daily_rate` (required)
- `image_url`
- `is_available` (default: true)
- `created_at`

### `rentals`

- `id` (PK)
- `user_id` (FK -> `users.id`)
- `car_id` (FK -> `cars.id`)
- `start_date`
- `end_date`
- `total_cost`
- `status` (default: `Pending`, booking flow sets `Confirmed`)
- `created_at`

Relationships:
- one `user` -> many `rentals`
- one `car` -> many `rentals`

## Business rules implemented

- Start date cannot be in the past.
- End date must be after start date.
- Total cost = `(number_of_days_inclusive) * daily_rate`.
- Customers can cancel only `Pending` or `Confirmed` rentals.
- Admin-only routes are guarded by `admin_required` decorator.

## Troubleshooting

- Import/module errors:

```bash
pip install -r requirements.txt
```

- Port conflict (`5001` already in use):
  - Change `port=5001` in `app.py`.

- Need a fresh local DB:
  - Remove `instance/car_rental.db` and rerun `python app.py`.

## Development notes

- `SECRET_KEY` is hardcoded for local development only.
- `debug=True` is enabled in `app.py` for local use.
- For production, set environment-based secrets, disable debug, and use a production WSGI server.
