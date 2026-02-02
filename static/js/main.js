/* static/js/main.js - Main JavaScript File for Car Rental Service */
/* This file contains all client-side validation and interactive features */

// Wait for DOM to be fully loaded before executing scripts
$(document).ready(function() {
    
    // ==================== FORM VALIDATION ====================
    
    // Registration Form Validation
    $('#registerForm').on('submit', function(e) {
        let isValid = true;
        let errorMsg = '';
        
        // Get form values
        const username = $('#username').val().trim();
        const email = $('#email').val().trim();
        const password = $('#password').val();
        const confirmPassword = $('#confirm_password').val();
        const fullName = $('#full_name').val().trim();
        
        // Clear previous error messages
        $('.error-message').remove();
        $('.is-invalid').removeClass('is-invalid');
        
        // Username validation
        if (username.length < 3) {
            isValid = false;
            showFieldError('#username', 'Username must be at least 3 characters long');
        } else if (!/^[a-zA-Z0-9_]+$/.test(username)) {
            isValid = false;
            showFieldError('#username', 'Username can only contain letters, numbers, and underscores');
        }
        
        // Email validation
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(email)) {
            isValid = false;
            showFieldError('#email', 'Please enter a valid email address');
        }
        
        // Full name validation
        if (fullName.length < 2) {
            isValid = false;
            showFieldError('#full_name', 'Please enter your full name');
        }
        
        // Password validation
        if (password.length < 6) {
            isValid = false;
            showFieldError('#password', 'Password must be at least 6 characters long');
        }
        
        // Confirm password validation
        if (password !== confirmPassword) {
            isValid = false;
            showFieldError('#confirm_password', 'Passwords do not match');
        }
        
        // Prevent form submission if validation fails
        if (!isValid) {
            e.preventDefault();
            // Scroll to first error
            $('html, body').animate({
                scrollTop: $('.is-invalid').first().offset().top - 100
            }, 500);
        }
    });
    
    // Login Form Validation
    $('#loginForm').on('submit', function(e) {
        let isValid = true;
        
        const username = $('#username').val().trim();
        const password = $('#password').val();
        
        $('.error-message').remove();
        $('.is-invalid').removeClass('is-invalid');
        
        if (username.length === 0) {
            isValid = false;
            showFieldError('#username', 'Username is required');
        }
        
        if (password.length === 0) {
            isValid = false;
            showFieldError('#password', 'Password is required');
        }
        
        if (!isValid) {
            e.preventDefault();
        }
    });
    
    // Booking Form Validation
    $('#bookingForm').on('submit', function(e) {
        let isValid = true;
        
        const startDate = new Date($('#start_date').val());
        const endDate = new Date($('#end_date').val());
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        
        $('.error-message').remove();
        $('.is-invalid').removeClass('is-invalid');
        
        // Start date validation
        if (!$('#start_date').val()) {
            isValid = false;
            showFieldError('#start_date', 'Please select a start date');
        } else if (startDate < today) {
            isValid = false;
            showFieldError('#start_date', 'Start date cannot be in the past');
        }
        
        // End date validation
        if (!$('#end_date').val()) {
            isValid = false;
            showFieldError('#end_date', 'Please select an end date');
        } else if (endDate <= startDate) {
            isValid = false;
            showFieldError('#end_date', 'End date must be after start date');
        }
        
        if (!isValid) {
            e.preventDefault();
        }
    });
    
    // Car Management Form Validation
    $('#carForm').on('submit', function(e) {
        let isValid = true;
        
        $('.error-message').remove();
        $('.is-invalid').removeClass('is-invalid');
        
        // Validate required fields
        const brand = $('#brand').val().trim();
        const model = $('#model').val().trim();
        const year = parseInt($('#year').val());
        const seats = parseInt($('#seats').val());
        const dailyRate = parseFloat($('#daily_rate').val());
        
        if (brand.length === 0) {
            isValid = false;
            showFieldError('#brand', 'Brand is required');
        }
        
        if (model.length === 0) {
            isValid = false;
            showFieldError('#model', 'Model is required');
        }
        
        const currentYear = new Date().getFullYear();
        if (year < 1990 || year > currentYear + 1) {
            isValid = false;
            showFieldError('#year', `Year must be between 1990 and ${currentYear + 1}`);
        }
        
        if (seats < 2 || seats > 9) {
            isValid = false;
            showFieldError('#seats', 'Seats must be between 2 and 9');
        }
        
        if (dailyRate <= 0) {
            isValid = false;
            showFieldError('#daily_rate', 'Daily rate must be greater than 0');
        }
        
        if (!isValid) {
            e.preventDefault();
            $('html, body').animate({
                scrollTop: $('.is-invalid').first().offset().top - 100
            }, 500);
        }
    });
    
    // Helper function to show field error
    function showFieldError(fieldId, message) {
        $(fieldId).addClass('is-invalid');
        $(fieldId).after(`<div class="error-message text-danger small mt-1">${message}</div>`);
    }
    
    // ==================== REAL-TIME PRICE CALCULATION ====================
    
    // Calculate rental cost when dates change
    $('#start_date, #end_date').on('change', function() {
        calculateRentalCost();
    });
    
    function calculateRentalCost() {
        const startDate = new Date($('#start_date').val());
        const endDate = new Date($('#end_date').val());
        const dailyRate = parseFloat($('#daily_rate_value').val());
        
        if (startDate && endDate && endDate > startDate && dailyRate) {
            // Calculate number of days
            const timeDiff = endDate.getTime() - startDate.getTime();
            const days = Math.ceil(timeDiff / (1000 * 3600 * 24)) + 1;
            
            // Calculate total cost
            const totalCost = days * dailyRate;
            
            // Display cost breakdown
            $('#rental_summary').html(`
                <div class="alert alert-info">
                    <h5>Rental Summary</h5>
                    <p><strong>Number of Days:</strong> ${days}</p>
                    <p><strong>Daily Rate:</strong> $${dailyRate.toFixed(2)}</p>
                    <p><strong>Total Cost:</strong> $${totalCost.toFixed(2)}</p>
                </div>
            `);
        } else {
            $('#rental_summary').html('');
        }
    }
    
    // ==================== SEARCH FUNCTIONALITY ====================
    
    // Real-time search for cars
    $('#carSearch').on('keyup', function() {
        const searchTerm = $(this).val().toLowerCase();
        
        $('.car-card').each(function() {
            const carText = $(this).text().toLowerCase();
            if (carText.includes(searchTerm)) {
                $(this).show();
            } else {
                $(this).hide();
            }
        });
        
        // Show "no results" message if needed
        if ($('.car-card:visible').length === 0) {
            if ($('#noResults').length === 0) {
                $('.car-container').append(`
                    <div id="noResults" class="col-12 text-center py-5">
                        <i class="fas fa-search fa-3x text-muted mb-3"></i>
                        <h4 class="text-muted">No cars found</h4>
                        <p>Try adjusting your search criteria</p>
                    </div>
                `);
            }
        } else {
            $('#noResults').remove();
        }
    });
    
    // ==================== CONFIRMATION DIALOGS ====================
    
    // Confirm before deleting
    $('.delete-confirm').on('click', function(e) {
        if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
            e.preventDefault();
        }
    });
    
    // Confirm before cancelling rental
    $('.cancel-rental').on('click', function(e) {
        if (!confirm('Are you sure you want to cancel this rental?')) {
            e.preventDefault();
        }
    });
    
    // ==================== TOOLTIPS AND POPOVERS ====================
    
    // Initialize Bootstrap tooltips
    $('[data-toggle="tooltip"]').tooltip();
    
    // Initialize Bootstrap popovers
    $('[data-toggle="popover"]').popover();
    
    // ==================== AUTO-HIDE ALERTS ====================
    
    // Auto-hide success messages after 5 seconds
    setTimeout(function() {
        $('.alert-success').fadeOut('slow');
    }, 5000);
    
    // ==================== SMOOTH SCROLLING ====================
    
    // Smooth scroll for anchor links
    $('a[href^="#"]').on('click', function(e) {
        e.preventDefault();
        
        const target = $(this.getAttribute('href'));
        if (target.length) {
            $('html, body').stop().animate({
                scrollTop: target.offset().top - 80
            }, 1000);
        }
    });
    
    // ==================== IMAGE PREVIEW ====================
    
    // Preview image URL in car form
    $('#image_url').on('input', function() {
        const imageUrl = $(this).val();
        if (imageUrl) {
            $('#imagePreview').html(`
                <img src="${imageUrl}" class="img-fluid rounded" 
                     style="max-height: 200px;" 
                     onerror="this.src='https://via.placeholder.com/400x300?text=Invalid+Image+URL'">
            `);
        } else {
            $('#imagePreview').html('');
        }
    });
    
    // ==================== PASSWORD STRENGTH INDICATOR ====================
    
    $('#password').on('keyup', function() {
        const password = $(this).val();
        let strength = 0;
        let message = '';
        let colorClass = '';
        
        if (password.length >= 6) strength++;
        if (password.length >= 10) strength++;
        if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength++;
        if (/[0-9]/.test(password)) strength++;
        if (/[^a-zA-Z0-9]/.test(password)) strength++;
        
        switch(strength) {
            case 0:
            case 1:
                message = 'Weak';
                colorClass = 'bg-danger';
                break;
            case 2:
            case 3:
                message = 'Medium';
                colorClass = 'bg-warning';
                break;
            case 4:
            case 5:
                message = 'Strong';
                colorClass = 'bg-success';
                break;
        }
        
        if (password.length > 0) {
            $('#passwordStrength').html(`
                <div class="progress mt-2" style="height: 5px;">
                    <div class="progress-bar ${colorClass}" role="progressbar" 
                         style="width: ${strength * 20}%"></div>
                </div>
                <small class="text-muted">Password strength: ${message}</small>
            `);
        } else {
            $('#passwordStrength').html('');
        }
    });
    
    // ==================== DYNAMIC DATE RESTRICTIONS ====================
    
    // Set minimum date for start date to today
    const today = new Date().toISOString().split('T')[0];
    $('#start_date').attr('min', today);
    
    // Update end date minimum when start date changes
    $('#start_date').on('change', function() {
        const startDate = $(this).val();
        $('#end_date').attr('min', startDate);
        
        // Clear end date if it's before new start date
        const endDate = $('#end_date').val();
        if (endDate && endDate < startDate) {
            $('#end_date').val('');
        }
    });
    
    // ==================== FILTER FUNCTIONALITY ====================
    
    // Apply filters on car listing page
    $('#applyFilters').on('click', function() {
        $(this).closest('form').submit();
    });
    
    // Clear all filters
    $('#clearFilters').on('click', function() {
        window.location.href = '/cars';
    });
    
    // ==================== ANIMATION ON SCROLL ====================
    
    // Add animation to elements when they come into view
    function animateOnScroll() {
        $('.animate-on-scroll').each(function() {
            const elementTop = $(this).offset().top;
            const elementBottom = elementTop + $(this).outerHeight();
            const viewportTop = $(window).scrollTop();
            const viewportBottom = viewportTop + $(window).height();
            
            if (elementBottom > viewportTop && elementTop < viewportBottom) {
                $(this).addClass('animated fadeIn');
            }
        });
    }
    
    // Trigger on page load and scroll
    animateOnScroll();
    $(window).on('scroll', animateOnScroll);
    
    // ==================== LOADING SPINNER ====================
    
    // Show loading spinner on form submission
    $('form').on('submit', function() {
        if ($(this).valid !== false) {
            $(this).find('button[type="submit"]').prop('disabled', true).html(
                '<span class="spinner-border spinner-border-sm mr-2"></span>Loading...'
            );
        }
    });
    
    // ==================== RENTAL STATISTICS ====================
    
    // If on dashboard, load statistics with animation
    if ($('.stat-card').length > 0) {
        $('.stat-card h3').each(function() {
            const $this = $(this);
            const countTo = parseInt($this.text());
            
            $({ countNum: 0 }).animate({
                countNum: countTo
            }, {
                duration: 2000,
                easing: 'swing',
                step: function() {
                    $this.text(Math.floor(this.countNum));
                },
                complete: function() {
                    $this.text(this.countNum);
                }
            });
        });
    }
    
    // ==================== MOBILE MENU CLOSE ====================
    
    // Close mobile menu when clicking on a link
    $('.navbar-nav a').on('click', function() {
        if ($(window).width() < 992) {
            $('.navbar-collapse').collapse('hide');
        }
    });
    
    // ==================== PRINT FUNCTIONALITY ====================
    
    // Print receipt/booking details
    $('.print-btn').on('click', function() {
        window.print();
    });
    
});

// ==================== GLOBAL FUNCTIONS ====================

// Format currency
function formatCurrency(amount) {
    return '$' + parseFloat(amount).toFixed(2);
}

// Format date
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(dateString).toLocaleDateString(undefined, options);
}

// Show notification
function showNotification(message, type = 'info') {
    const alertClass = `alert-${type}`;
    const notification = `
        <div class="alert ${alertClass} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="close" data-dismiss="alert">
                <span>&times;</span>
            </button>
        </div>
    `;
    
    $('.container').first().prepend(notification);
    
    // Auto-hide after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);
}

// Console log for debugging (remove in production)
console.log('Car Rental Service - JavaScript Loaded Successfully!');
console.log('Version: 1.0.0');
console.log('Framework: jQuery + Bootstrap');
