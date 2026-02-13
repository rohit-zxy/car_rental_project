# app.py - Main Flask Application File
# This is the heart of our Car Rental Service application
# It contains all the routes (URLs) and business logic

from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from functools import wraps
import os

# Initialize Flask application
app = Flask(__name__)

# Secret key for session management (keeps user login sessions secure)
# In production, use a strong random key and keep it secret!
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'

# Database configuration - using SQLite for simplicity
# SQLite creates a file-based database (no separate database server needed)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///car_rental.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# ==================== DATABASE MODELS ====================
# Models define the structure of our database tables

# User Model - stores user account information
class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20))
    is_admin = db.Column(db.Boolean, default=False)  # True for admin users
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship: One User can have Many Rentals
    rentals = db.relationship('Rental', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and store password securely"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password against stored hash"""
        return check_password_hash(self.password_hash, password)

# Car Model - stores information about rental cars
class Car(db.Model):
    __tablename__ = 'cars'
    
    id = db.Column(db.Integer, primary_key=True)
    brand = db.Column(db.String(50), nullable=False)
    model = db.Column(db.String(50), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    color = db.Column(db.String(30))
    seats = db.Column(db.Integer, nullable=False)
    transmission = db.Column(db.String(20))  # Manual or Automatic
    fuel_type = db.Column(db.String(20))  # Petrol, Diesel, Electric
    daily_rate = db.Column(db.Float, nullable=False)  # Price per day
    image_url = db.Column(db.String(200))
    is_available = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship: One Car can have Many Rentals
    rentals = db.relationship('Rental', backref='car', lazy=True, cascade='all, delete-orphan')

# Rental Model - stores rental booking information
class Rental(db.Model):
    __tablename__ = 'rentals'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    car_id = db.Column(db.Integer, db.ForeignKey('cars.id'), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    total_cost = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='Pending')  # Pending, Confirmed, Completed, Cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def calculate_days(self):
        """Calculate number of rental days"""
        return (self.end_date - self.start_date).days + 1

# ==================== HELPER FUNCTIONS ====================

def login_required(f):
    """Decorator to protect routes that require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator to protect admin-only routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page', 'warning')
            return redirect(url_for('login'))
        user = User.query.get(session['user_id'])
        if not user or not user.is_admin:
            flash('Admin access required', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home/Landing Page"""
    # Get featured cars (first 6 available cars)
    featured_cars = Car.query.filter_by(is_available=True).limit(6).all()
    return render_template('index.html', cars=featured_cars)

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User Registration Page"""
    if request.method == 'POST':
        # Get form data
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        full_name = request.form.get('full_name')
        phone = request.form.get('phone')
        
        # Server-side validation
        if not all([username, email, password, full_name]):
            flash('All fields are required', 'danger')
            return redirect(url_for('register'))
        
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return redirect(url_for('register'))
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'danger')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'danger')
            return redirect(url_for('register'))
        
        # Create new user
        new_user = User(
            username=username,
            email=email,
            full_name=full_name,
            phone=phone
        )
        new_user.set_password(password)
        
        try:
            db.session.add(new_user)
            db.session.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except:
            db.session.rollback()
            flash('An error occurred. Please try again.', 'danger')
            return redirect(url_for('register'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User Login Page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Find user in database
        user = User.query.filter_by(username=username).first()
        
        # Check credentials
        if user and user.check_password(password):
            # Store user info in session
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_admin'] = user.is_admin
            
            flash(f'Welcome back, {user.full_name}!', 'success')
            
            # Redirect based on user type
            if user.is_admin:
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('customer_dashboard'))
        else:
            flash('Invalid username or password', 'danger')
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User Logout"""
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

@app.route('/cars')
def cars():
    """Car Listings Page with Search and Filter"""
    # Get search and filter parameters
    search = request.args.get('search', '')
    transmission = request.args.get('transmission', '')
    fuel_type = request.args.get('fuel_type', '')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    
    # Build query
    query = Car.query.filter_by(is_available=True)
    
    # Apply filters
    if search:
        query = query.filter(
            (Car.brand.ilike(f'%{search}%')) | 
            (Car.model.ilike(f'%{search}%'))
        )
    
    if transmission:
        query = query.filter_by(transmission=transmission)
    
    if fuel_type:
        query = query.filter_by(fuel_type=fuel_type)
    
    if min_price:
        query = query.filter(Car.daily_rate >= min_price)
    
    if max_price:
        query = query.filter(Car.daily_rate <= max_price)
    
    cars = query.all()
    
    return render_template('cars.html', cars=cars)

@app.route('/book/<int:car_id>', methods=['GET', 'POST'])
@login_required
def book_rental(car_id):
    """Book Rental Page"""
    car = Car.query.get_or_404(car_id)
    
    if not car.is_available:
        flash('This car is not available for rental', 'warning')
        return redirect(url_for('cars'))
    
    if request.method == 'POST':
        start_date_str = request.form.get('start_date')
        end_date_str = request.form.get('end_date')
        
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            
            # Validation
            if start_date < datetime.now().date():
                flash('Start date cannot be in the past', 'danger')
                return redirect(url_for('book_rental', car_id=car_id))
            
            if end_date <= start_date:
                flash('End date must be after start date', 'danger')
                return redirect(url_for('book_rental', car_id=car_id))
            
            # Calculate total cost
            days = (end_date - start_date).days + 1
            total_cost = days * car.daily_rate
            
            # Create rental
            rental = Rental(
                user_id=session['user_id'],
                car_id=car_id,
                start_date=start_date,
                end_date=end_date,
                total_cost=total_cost,
                status='Confirmed'
            )
            
            db.session.add(rental)
            db.session.commit()
            
            flash(f'Rental booked successfully! Total cost: Rs.{total_cost:.2f}', 'success')
            return redirect(url_for('customer_dashboard'))
            
        except ValueError:
            flash('Invalid date format', 'danger')
            return redirect(url_for('book_rental', car_id=car_id))
    
    return render_template('book_rental.html', car=car)

@app.route('/customer/dashboard')
@login_required
def customer_dashboard():
    """Customer Dashboard"""
    user = User.query.get(session['user_id'])
    
    # Get user's rentals (sorted by most recent)
    rentals = Rental.query.filter_by(user_id=user.id).order_by(Rental.created_at.desc()).all()
    
    return render_template('customer_dashboard.html', user=user, rentals=rentals)

@app.route('/customer/cancel/<int:rental_id>')
@login_required
def cancel_rental(rental_id):
    """Cancel a rental"""
    rental = Rental.query.get_or_404(rental_id)
    
    # Check if rental belongs to current user
    if rental.user_id != session['user_id']:
        flash('Unauthorized action', 'danger')
        return redirect(url_for('customer_dashboard'))
    
    # Only allow cancellation for pending or confirmed rentals
    if rental.status in ['Pending', 'Confirmed']:
        rental.status = 'Cancelled'
        db.session.commit()
        flash('Rental cancelled successfully', 'success')
    else:
        flash('Cannot cancel this rental', 'warning')
    
    return redirect(url_for('customer_dashboard'))

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """User Profile Page"""
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        user.full_name = request.form.get('full_name')
        user.email = request.form.get('email')
        user.phone = request.form.get('phone')
        
        # Update password if provided
        new_password = request.form.get('new_password')
        if new_password:
            user.set_password(new_password)
        
        try:
            db.session.commit()
            flash('Profile updated successfully', 'success')
        except:
            db.session.rollback()
            flash('Error updating profile', 'danger')
        
        return redirect(url_for('profile'))
    
    return render_template('profile.html', user=user)

# ==================== ADMIN ROUTES ====================

@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    """Admin Dashboard"""
    # Get statistics
    total_cars = Car.query.count()
    total_users = User.query.filter_by(is_admin=False).count()
    total_rentals = Rental.query.count()
    active_rentals = Rental.query.filter_by(status='Confirmed').count()
    
    # Get recent rentals
    recent_rentals = Rental.query.order_by(Rental.created_at.desc()).limit(10).all()
    
    return render_template('admin_dashboard.html',
                         total_cars=total_cars,
                         total_users=total_users,
                         total_rentals=total_rentals,
                         active_rentals=active_rentals,
                         recent_rentals=recent_rentals)

@app.route('/admin/cars')
@admin_required
def admin_cars():
    """Manage Cars Page"""
    cars = Car.query.all()
    return render_template('admin_cars.html', cars=cars)

@app.route('/admin/cars/add', methods=['GET', 'POST'])
@admin_required
def add_car():
    """Add New Car"""
    if request.method == 'POST':
        car = Car(
            brand=request.form.get('brand'),
            model=request.form.get('model'),
            year=int(request.form.get('year')),
            color=request.form.get('color'),
            seats=int(request.form.get('seats')),
            transmission=request.form.get('transmission'),
            fuel_type=request.form.get('fuel_type'),
            daily_rate=float(request.form.get('daily_rate')),
            image_url=request.form.get('image_url'),
            is_available=True
        )
        
        try:
            db.session.add(car)
            db.session.commit()
            flash('Car added successfully', 'success')
            return redirect(url_for('admin_cars'))
        except:
            db.session.rollback()
            flash('Error adding car', 'danger')
    
    return render_template('add_car.html')

@app.route('/admin/cars/edit/<int:car_id>', methods=['GET', 'POST'])
@admin_required
def edit_car(car_id):
    """Edit Car"""
    car = Car.query.get_or_404(car_id)
    
    if request.method == 'POST':
        car.brand = request.form.get('brand')
        car.model = request.form.get('model')
        car.year = int(request.form.get('year'))
        car.color = request.form.get('color')
        car.seats = int(request.form.get('seats'))
        car.transmission = request.form.get('transmission')
        car.fuel_type = request.form.get('fuel_type')
        car.daily_rate = float(request.form.get('daily_rate'))
        car.image_url = request.form.get('image_url')
        car.is_available = request.form.get('is_available') == 'on'
        
        try:
            db.session.commit()
            flash('Car updated successfully', 'success')
            return redirect(url_for('admin_cars'))
        except:
            db.session.rollback()
            flash('Error updating car', 'danger')
    
    return render_template('edit_car.html', car=car)

@app.route('/admin/cars/delete/<int:car_id>')
@admin_required
def delete_car(car_id):
    """Delete Car"""
    car = Car.query.get_or_404(car_id)
    
    try:
        db.session.delete(car)
        db.session.commit()
        flash('Car deleted successfully', 'success')
    except:
        db.session.rollback()
        flash('Cannot delete car with existing rentals', 'danger')
    
    return redirect(url_for('admin_cars'))

@app.route('/admin/rentals')
@admin_required
def admin_rentals():
    """View All Rentals"""
    rentals = Rental.query.order_by(Rental.created_at.desc()).all()
    return render_template('admin_rentals.html', rentals=rentals)

@app.route('/admin/rentals/update/<int:rental_id>/<status>')
@admin_required
def update_rental_status(rental_id, status):
    """Update Rental Status"""
    rental = Rental.query.get_or_404(rental_id)
    
    if status in ['Pending', 'Confirmed', 'Completed', 'Cancelled']:
        rental.status = status
        db.session.commit()
        flash('Rental status updated', 'success')
    else:
        flash('Invalid status', 'danger')
    
    return redirect(url_for('admin_rentals'))

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return render_template('500.html'), 500

# ==================== DATABASE INITIALIZATION ====================

def init_database():
    """Initialize database with sample data"""
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if admin user exists
        if not User.query.filter_by(username='admin').first():
            # Create admin user
            admin = User(
                username='admin',
                email='admin@carrental.com',
                full_name='Admin User',
                phone='1234567890',
                is_admin=True
            )
            admin.set_password('admin123')
            db.session.add(admin)
            
            # Create sample regular user
            user = User(
                username='john_doe',
                email='john@example.com',
                full_name='John Doe',
                phone='9876543210',
                is_admin=False
            )
            user.set_password('password123')
            db.session.add(user)
            
            # Create sample cars
            sample_cars = [
                Car(brand='Toyota', model='Camry', year=2022, color='Silver', seats=5,
                    transmission='Automatic', fuel_type='Petrol', daily_rate=50.00,
                    image_url='https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?w=400'),
                Car(brand='Honda', model='Civic', year=2023, color='Blue', seats=5,
                    transmission='Manual', fuel_type='Petrol', daily_rate=45.00,
                    image_url='https://images.unsplash.com/photo-1590362891991-f776e747a588?w=400'),
                Car(brand='Tesla', model='Model 3', year=2023, color='White', seats=5,
                    transmission='Automatic', fuel_type='Electric', daily_rate=90.00,
                    image_url='https://images.unsplash.com/photo-1560958089-b8a1929cea89?w=400'),
                Car(brand='BMW', model='X5', year=2022, color='Black', seats=7,
                    transmission='Automatic', fuel_type='Diesel', daily_rate=120.00,
                    image_url='https://images.unsplash.com/photo-1555215695-3004980ad54e?w=400'),
                Car(brand='Ford', model='Mustang', year=2023, color='Red', seats=4,
                    transmission='Manual', fuel_type='Petrol', daily_rate=100.00,
                    image_url='https://images.unsplash.com/photo-1560801877-7bda6dd63e51?w=900&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8Zm9yZCUyMG11c3RhbmclMjBndHxlbnwwfHwwfHx8MA%3D%3D'),
                Car(brand='Mercedes', model='C-Class', year=2022, color='Gray', seats=5,
                    transmission='Automatic', fuel_type='Diesel', daily_rate=110.00,
                    image_url='https://images.unsplash.com/photo-1618843479313-40f8afb4b4d8?w=400'),
            ]
            
            for car in sample_cars:
                db.session.add(car)
            
            db.session.commit()
            print("Database initialized with sample data!")
            print("Admin credentials - Username: admin, Password: admin123")
            print("User credentials - Username: john_doe, Password: password123")

# ==================== MAIN ====================

if __name__ == '__main__':
    # Initialize database on first run
    init_database()
    
    # Run the application
    # debug=True enables auto-reload and better error messages (disable in production)
    app.run(debug=True, host='0.0.0.0', port=5001)
