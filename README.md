# Car Rental Service - College Assignment Project

A complete, beginner-friendly car rental website built with Flask, SQLAlchemy, Bootstrap, and jQuery. This project demonstrates full-stack web development with user authentication, database relationships, CRUD operations, and responsive design.

## 🚀 Features

### User Features
- **User Registration & Login** - Secure authentication with password hashing
- **Browse Cars** - View available cars with search and filter options
- **Book Rentals** - Select dates and book cars with automatic price calculation
- **Customer Dashboard** - View booking history and manage rentals
- **Profile Management** - Update personal information and change password
- **Cancel Bookings** - Cancel pending or confirmed rentals

### Admin Features
- **Admin Dashboard** - Overview of business statistics
- **Car Management** - Add, edit, and delete cars (CRUD operations)
- **Rental Management** - View all bookings and update rental status
- **User Management** - View registered users

### Technical Features
- **Responsive Design** - Works on desktop, tablet, and mobile devices
- **Form Validation** - Both client-side (JavaScript) and server-side (Flask)
- **Session Management** - Secure user sessions
- **Password Hashing** - Werkzeug security for password protection
- **Database Relationships** - One-to-Many relationships (User→Rentals, Car→Rentals)
- **Error Handling** - Custom 404 and 500 error pages
- **Modern UI/UX** - Clean, professional design with animations

## 📁 Project Structure

```
car_rental_project/
│
├── app.py                      # Main Flask application (routes & logic)
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
│
├── static/                     # Static files (CSS, JS, images)
│   ├── css/
│   │   └── style.css          # Custom CSS styles
│   └── js/
│       └── main.js            # JavaScript with jQuery
│
└── templates/                  # HTML templates
    ├── base.html              # Base template (navigation, footer)
    ├── index.html             # Home/landing page
    ├── register.html          # User registration
    ├── login.html             # User login
    ├── cars.html              # Car listings with filters
    ├── book_rental.html       # Booking form
    ├── customer_dashboard.html # Customer dashboard
    ├── profile.html           # User profile page
    ├── admin_dashboard.html   # Admin dashboard
    ├── admin_cars.html        # Car management
    ├── admin_rentals.html     # Rental management
    ├── add_car.html           # Add new car
    ├── edit_car.html          # Edit car details
    ├── 404.html               # Page not found error
    └── 500.html               # Server error page
```

## 🗄️ Database Schema

### Tables

1. **Users Table**
   - id (Primary Key)
   - username (Unique)
   - email (Unique)
   - password_hash
   - full_name
   - phone
   - is_admin (Boolean)
   - created_at

2. **Cars Table**
   - id (Primary Key)
   - brand
   - model
   - year
   - color
   - seats
   - transmission
   - fuel_type
   - daily_rate
   - image_url
   - is_available (Boolean)
   - created_at

3. **Rentals Table**
   - id (Primary Key)
   - user_id (Foreign Key → Users)
   - car_id (Foreign Key → Cars)
   - start_date
   - end_date
   - total_cost
   - status (Pending, Confirmed, Completed, Cancelled)
   - created_at

### Relationships
- **User to Rentals**: One-to-Many (One user can have many rentals)
- **Car to Rentals**: One-to-Many (One car can have many rentals)

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Web browser (Chrome, Firefox, Safari, etc.)

### Step-by-Step Installation

1. **Extract the Project**
   ```bash
   # Extract the zip file to your desired location
   # Navigate to the project folder
   cd car_rental_project
   ```

2. **Create Virtual Environment (Recommended)**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   python app.py
   ```

5. **Access the Website**
   - Open your web browser
   - Navigate to: `http://localhost:5000`
   - The database will be automatically created on first run

## 👤 Demo Accounts

The application comes with pre-configured demo accounts:

### Admin Account
- **Username**: `admin`
- **Password**: `admin123`
- **Access**: Full admin panel access

### Regular User Account
- **Username**: `john_doe`
- **Password**: `password123`
- **Access**: Customer features

## 📱 Pages Overview

### Public Pages (No Login Required)
1. **Home Page** (`/`) - Landing page with featured cars
2. **Browse Cars** (`/cars`) - All available cars with search/filter
3. **Login** (`/login`) - User login
4. **Register** (`/register`) - New user registration

### Customer Pages (Login Required)
5. **Customer Dashboard** (`/customer/dashboard`) - Booking overview
6. **Profile** (`/profile`) - Edit profile and change password
7. **Book Rental** (`/book/<car_id>`) - Book a specific car

### Admin Pages (Admin Login Required)
8. **Admin Dashboard** (`/admin/dashboard`) - Business statistics
9. **Manage Cars** (`/admin/cars`) - View all cars
10. **Add Car** (`/admin/cars/add`) - Add new car
11. **Edit Car** (`/admin/cars/edit/<id>`) - Edit car details
12. **Manage Rentals** (`/admin/rentals`) - View all bookings

## 🎨 Technologies Used

### Backend
- **Flask** - Python web framework
- **SQLAlchemy** - Database ORM
- **SQLite** - Database (file-based, no server needed)
- **Werkzeug** - Password hashing

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with custom animations
- **Bootstrap 5.3** - Responsive framework
- **JavaScript/jQuery 3.6** - Interactive features
- **Font Awesome 6.4** - Icons

## 🔒 Security Features

- **Password Hashing** - Passwords are never stored in plain text
- **Session Management** - Secure user sessions with Flask
- **SQL Injection Protection** - SQLAlchemy ORM prevents SQL injection
- **Access Control** - Route decorators protect admin pages
- **CSRF Protection** - Forms are protected (can be enhanced with Flask-WTF)

## ✅ Form Validation

### Client-Side (JavaScript)
- Username: 3+ characters, alphanumeric
- Email: Valid email format
- Password: 6+ characters minimum
- Date validation: Past dates prevented
- Real-time feedback

### Server-Side (Flask)
- Required field validation
- Duplicate username/email check
- Password confirmation match
- Date logic validation
- Database constraint validation

## 🎯 Key Learning Concepts

This project demonstrates:

1. **MVC Architecture** - Model-View-Controller pattern
2. **CRUD Operations** - Create, Read, Update, Delete
3. **Database Relationships** - Foreign keys and joins
4. **User Authentication** - Login/logout system
5. **Session Management** - Maintaining user state
6. **Form Handling** - GET and POST requests
7. **Template Inheritance** - DRY principle with Jinja2
8. **Responsive Design** - Mobile-first approach
9. **Error Handling** - Custom error pages
10. **Security Best Practices** - Password hashing, access control

## 🔧 Customization Guide

### Change Database
The default is SQLite. To use MySQL or PostgreSQL:
```python
# In app.py, change this line:
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///car_rental.db'

# To MySQL:
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost/dbname'

# To PostgreSQL:
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost/dbname'
```

### Add More Cars
1. Login as admin (`admin` / `admin123`)
2. Go to Admin Dashboard → Manage Cars → Add New Car
3. Fill in the form and submit

### Change Color Scheme
Edit `static/css/style.css` and modify the CSS variables:
```css
:root {
    --primary-color: #2c3e50;    /* Change this */
    --secondary-color: #3498db;  /* Change this */
    --accent-color: #e74c3c;     /* Change this */
}
```

## 🐛 Troubleshooting

### Issue: "Module not found" error
**Solution**: Make sure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Port 5000 already in use
**Solution**: Change the port in app.py:
```python
app.run(debug=True, host='0.0.0.0', port=8000)
```

### Issue: Database errors
**Solution**: Delete the database file and restart:
```bash
rm car_rental.db
python app.py
```

### Issue: Images not loading
**Solution**: Check your internet connection (images are loaded from external URLs)

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://www.sqlalchemy.org/)
- [Bootstrap Documentation](https://getbootstrap.com/)
- [jQuery Documentation](https://jquery.com/)

## 📝 Assignment Submission Checklist

✅ Backend
- [x] Flask framework
- [x] SQLAlchemy database
- [x] User authentication
- [x] Password hashing
- [x] Session management
- [x] CRUD operations

✅ Database
- [x] 3 tables: Users, Cars, Rentals
- [x] One-to-Many relationships
- [x] Foreign keys

✅ Frontend
- [x] Bootstrap responsive design
- [x] HTML5, CSS3
- [x] JavaScript/jQuery
- [x] Form validation (client & server)
- [x] Modern UI/UX

✅ Features
- [x] User registration & login
- [x] Customer dashboard
- [x] Admin dashboard
- [x] Browse cars with filters
- [x] Booking system
- [x] Profile management

✅ Pages (8 total)
- [x] Home page
- [x] Car listings
- [x] Register
- [x] Login
- [x] Customer dashboard
- [x] Admin dashboard
- [x] Book rental
- [x] Profile

✅ Additional
- [x] Responsive design
- [x] Well-commented code
- [x] Proper project structure
- [x] Error handling
- [x] Navigation & footer

## 👨‍💻 Author

Created for college assignment - Car Rental Service Web Application

## 📄 License

This project is created for educational purposes. Feel free to use and modify for your learning.

## 🙏 Acknowledgments

- Bootstrap for the responsive framework
- Font Awesome for icons
- Unsplash for placeholder images
- Flask community for excellent documentation

---

**Note**: This is a demonstration project for educational purposes. For production use, additional security measures, database optimization, and error handling should be implemented.

**Good luck with your assignment! 🚀**
