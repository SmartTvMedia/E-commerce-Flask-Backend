# E-Commerce Backend API

A RESTful E-Commerce Backend API built with Flask, SQLAlchemy, JWT Authentication, and Paystack Payment Integration.

This project provides all the backend services required for an online shopping platform including authentication, product management, shopping cart, wishlist, shipping, payment processing, reviews, and order management.

---

## Features

### Authentication
- User Registration
- User Login
- JWT Authentication
- Password Hashing
- Protected Routes

### Profile
- View Profile
- Update Profile
- Delete Profile
- Change Password

### Categories
- Create Category
- View Categories
- Update Category
- Delete Category

### Products
- Add Product
- View Products
- View Single Product
- Update Product
- Delete Product
- Search Products
- Latest Products
- Products By Category

### Cart
- Add to Cart
- View Cart
- Update Cart Quantity
- Remove Cart Item
- Clear Cart

### Wishlist
- Add to Wishlist
- View Wishlist
- Remove from Wishlist

### Shipping
- Add Shipping Address
- View Shipping Address
- Update Shipping Address
- Delete Shipping Address

### Payments
- Initialize Paystack Payment
- Verify Payment
- Automatic Order Creation
- Automatic Stock Reduction
- Automatic Cart Clearing

### Orders
- View Orders
- View Order Details
- Admin View Orders
- Update Order Status

### Reviews
- Create Product Review
- View Reviews
- Update Review
- Delete Review

---

## Technologies Used

- Python
- Flask
- Flask SQLAlchemy
- Flask Migrate
- SQLite
- JWT Authentication
- Paystack API
- Werkzeug
- Postman
- Git
- GitHub

---

## Project Structure

```
authentication/
│
├── app/
│   ├── decorators/
│   ├── models/
│   ├── routes/
│   ├── static/
│   ├── extension.py
│   ├── config.py
│   └── __init__.py
│
├── migrations/
├── instance/
├── requirements.txt
├── run.py
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Move into the project

```bash
cd authentication
```

Create virtual environment

```bash
python -m venv book
```

Activate virtual environment

Windows

```bash
book\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file or configure your settings with:

```
SECRET_KEY=your_secret_key

PAYSTACK_SECRET_KEY=your_paystack_secret_key

DATABASE_URL=sqlite:///database.db
```

---

## Database

Create database

```bash
flask db init
```

Generate migration

```bash
flask db migrate -m "Initial database"
```

Apply migration

```bash
flask db upgrade
```

---

## Run the Application

```bash
python run.py
```

or

```bash
flask run
```

---

## API Testing

This project was tested using:

- Postman
- Paystack Sandbox

---

## Authentication

Protected routes require a JWT token.

```
Authorization

Bearer <your_token>
```

---

## Payment Flow

User Login

↓

Add Products

↓

Add Shipping Address

↓

Add Products To Cart

↓

Initialize Paystack Payment

↓

Complete Payment

↓

Verify Payment

↓

Order Created

↓

Stock Updated

↓

Cart Cleared

---

## Future Improvements

- Email Notifications
- Product Images Cloud Upload
- Coupon System
- Delivery Tracking
- Payment Webhooks
- Admin Dashboard
- Pagination
- Product Ratings Analytics

---

## Author

Felix Kenneth

Computer Science

University of Ibadan

---

## License
## License & Rights

Copyright © 2026 SmarttvMedia. All rights reserved.

This codebase and its documentation are proprietary and confidential. Unauthorized copying, modification, distribution, or use of any part of this repository, in whole or in part, is strictly prohibited without prior written permission from the owner.
