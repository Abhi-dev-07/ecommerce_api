# 🛒 Django Ecommerce API

A RESTful Ecommerce backend built using Django and Django REST Framework (DRF). Supports product and category management, JWT authentication, and Redis caching.

---

## 📦 Features

- User registration & login (JWT-based)
- CRUD for products and categories
- Redis-based caching for product list
- Admin panel for managing content
- Modular app structure (authentication, products, orders, cart, etc.)

---

## 🚀 Technologies Used

- Python 3.10+
- Django 5.x
- Django REST Framework
- djangorestframework-simplejwt (JWT auth)
- Redis (for caching)
- SQLite / PostgreSQL (your choice)

---

## 📁 Project Structure

```bash
ecommerce_api/
│
├── accounts/          # User auth & registration
├── products/          # Product & category management
├── orders/            # Order processing
├── cart/              # Shopping cart logic
├── ecommerce_api/     # Main project config
├── manage.py
└── README.md




git clone https://github.com/your-username/ecommerce_api.git
cd ecommerce_api


python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


pip install -r requirements.txt
pip install django djangorestframework djangorestframework-simplejwt redis


python manage.py makemigrations
python manage.py migrate

python manage.py createsuperuser

brew install redis
brew services start redis


sudo apt update
sudo apt install redis
sudo systemctl start redis


redis-cli ping
# Output: PONG

python manage.py runserver



📡 API Endpoints
🔐 Auth
POST /api/auth/register/ – Register new user

POST /api/auth/login/ – Get access + refresh JWT tokens

📦 Products & Categories
GET /api/products/ – List products

POST /api/products/ – Create product

GET /api/categories/ – List categories

POST /api/categories/ – Create category

You must provide a valid JWT token for POST/PUT/DELETE operations.

