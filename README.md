# Django E-commerce Website

A working Django e-commerce project with customer and admin flows.
<img width="2436" height="1076" alt="image" src="https://github.com/user-attachments/assets/680e2dc8-f182-4eda-bc4d-aab7ebb8cf40" />
<img width="2328" height="886" alt="image" src="https://github.com/user-attachments/assets/393dd8c5-39a5-4d0d-b17d-a258cf35ed96" />


## What Is Implemented

- Product listing and category filtering
- Shopping cart (session-based): add, remove, increment, decrement quantity
- Checkout flow: converts cart items into order records
- Order history for logged-in customers
- Admin panel for CRUD operations on categories, products, customers, and orders
- Customer account system: signup, login, logout
- Password hashing for customer credentials
- Route-level access control for protected customer pages (`/cart`, `/check-out`, `/orders`)

## Authentication and Authorization

### Authentication

- Customer authentication is custom and session-based.
- Passwords are hashed on signup using Django hashers (`make_password`).
- Login verifies hashed passwords using `check_password`.
- On successful login, customer ID is stored in session (`request.session["customer"]`).

### Authorization

- Middleware (`store/middlewares/auth.py`) protects customer-only routes:
  - `/cart/`
  - `/check-out/`
  - `/orders/`
- Unauthenticated users are redirected to `/login/?return_url=...`.
- Admin authorization uses Django’s built-in admin permissions and superuser/staff controls at `/admin/`.

## Payment Status

- This project **does not include real payment gateway integration** (Razorpay/Stripe/PayPal, etc.).
- Current checkout supports selecting a payment method (`COD`, `Card`, `UPI`) and stores:
  - `payment_method`
  - `payment_status`
  - `transaction_id` (mock/generated for non-COD)
- Payment handling is currently a demo/data-model flow, not an actual transaction.

## Tech Stack

- Python 3.11+
- Django 5.2.11
- SQLite (default)
- Pillow (for product image uploads)

## Project Structure

```text
ecommerce/
  ecommerce/
    settings.py
    urls.py
  store/
    admin.py
    urls.py
    middlewares/
      auth.py
    models/
      category.py
      customer.py
      products.py
      orders.py
    templatetags/
      cart.py
    views/
      home.py
      login.py
      signup.py
      cart.py
      checkout.py
      orders.py
    templates/
      base.html
      index.html
      login.html
      signup.html
      cart.html
      orders.html
  manage.py
  requirements.txt
```

## Setup and Run

1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

4. Create an admin user:

```powershell
python manage.py createsuperuser
```

5. Start the server:

```powershell
python manage.py runserver
```

6. Open:

- Store: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## How To Start Project (Quick)

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## How To Use

1. Login to admin and create `Category` entries.
2. Add `Products` (name, price, category, image optional).
3. Register a customer using `/signup/`.
4. Browse products on `/`, add items to cart, and update quantities.
5. Open `/cart/`, provide address/phone/payment method, and place order.
6. Track order history on `/orders/`.

## Current Limitations

- No real payment gateway integration yet.
- Cart is session-based and not persisted per user in DB.
- Basic validation only (no advanced fraud checks, inventory locking, coupons, etc.).
- Development configuration (`DEBUG=True`) is not production-ready.

## Future Improvements

- Integrate real payment provider (Stripe/Razorpay/PayPal)
- Add inventory/stock management
- Add order state workflow (placed, shipped, delivered, cancelled)
- Add persisted cart model tied to customer accounts
- Add automated tests and CI pipeline

## Notes

- Passwords are stored using Django password hashing.
- Uploaded media is served in development via `MEDIA_URL`/`MEDIA_ROOT`.
