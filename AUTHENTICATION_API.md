# User Authentication & Wishlist API Documentation

Complete JWT-based authentication and wishlist management API for the Laptop Baba platform.

## Features

- ✅ User registration with email validation
- ✅ JWT-based login with access and refresh tokens
- ✅ User profile management (view and update)
- ✅ Token refresh endpoint
- ✅ Logout with token blacklisting
- ✅ Wishlist management (add, view, remove products)
- ✅ Product details integration from Laptop model

## Installation

### 1. Install Dependencies

Add JWT packages to your `requirements.txt`:
```bash
pip install -r requirements.txt
```

Key packages:
- `djangorestframework-simplejwt>=5.2.0`
- `PyJWT>=2.8.0`

### 2. Update Settings

The `settings.py` is pre-configured with:
- Custom User model (`AUTH_USER_MODEL = 'users.User'`)
- SimpleJWT authentication
- REST framework setup
- JWT token configuration

### 3. Database Migrations

```bash
python manage.py makemigrations users
python manage.py migrate
```

### 4. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

## API Endpoints

### Base URL
```
/api/v1/
```

---

## Authentication Endpoints

### 1. Register User
**POST** `/api/v1/auth/register/`

Register a new user account.

**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePassword123",
  "confirm_password": "SecurePassword123"
}
```

**Response (201 Created):**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  }
}
```

**Validation Rules:**
- Email must be unique
- Username must be unique
- Password minimum 8 characters
- Passwords must match

---

### 2. Login User
**POST** `/api/v1/auth/login/`

Authenticate user and receive JWT tokens.

**Request Body:**
```json
{
  "email": "john@example.com",
  "password": "SecurePassword123"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Usage:**
Add access token to request headers:
```
Authorization: Bearer {access_token}
```

---

### 3. Refresh Token
**POST** `/api/v1/auth/token/refresh/`

Get a new access token using the refresh token.

**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Response (200 OK):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

---

### 4. Logout
**POST** `/api/v1/auth/logout/`

Logout and blacklist the refresh token.

**Authentication Required:** ✅

**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Response (200 OK):**
```json
{
  "message": "Successfully logged out"
}
```

---

## User Profile Endpoints

### 5. Get User Profile
**GET** `/api/v1/user/profile/`

Get authenticated user's profile information.

**Authentication Required:** ✅

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "joined_at": "2024-02-11T10:30:00Z"
}
```

---

### 6. Update User Profile
**PUT** `/api/v1/user/profile/`

Update user profile (username only).

**Authentication Required:** ✅

**Request Body:**
```json
{
  "username": "new_username"
}
```

**Response (200 OK):**
```json
{
  "message": "Profile updated successfully",
  "user": {
    "id": 1,
    "username": "new_username",
    "email": "john@example.com",
    "joined_at": "2024-02-11T10:30:00Z"
  }
}
```                                           
---

## Wishlist Endpoints

### 7. Get Wishlist
**GET** `/api/v1/user/wishlist/`

Get all items in the user's wishlist with full product details.

**Authentication Required:** ✅

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "product_id": 5,
    "product_details": {
      "id": 5,
      "name": "MacBook Pro 16",
      "brand": "Apple",
      "price": 2499.99,
      "image": "/media/laptop_images/macbook.jpg",
      "rating": 4.5
    },
    "created_at": "2024-02-11T15:20:00Z"
  }
]
```

---

### 8. Add Product to Wishlist
**POST** `/api/v1/user/wishlist/`

Add a product to the user's wishlist.

**Authentication Required:** ✅

**Request Body:**
```json
{
  "product_id": 5
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "product_id": 5,
  "product_details": {
    "id": 5,
    "name": "MacBook Pro 16",
    "brand": "Apple",
    "price": 2499.99,
    "image": "/media/laptop_images/macbook.jpg",
    "rating": 4.5
  },
  "created_at": "2024-02-11T15:20:00Z"
}
```

**Validation:**
- Product must exist
- Product cannot be already in wishlist (duplicate prevention)

---

### 9. Remove Product from Wishlist
**DELETE** `/api/v1/user/wishlist/remove/{product_id}/`

Remove a product from the user's wishlist.

**Authentication Required:** ✅

**Response (204 No Content):**
```json
{
  "message": "Product removed from wishlist"
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "field": ["error message"],
  "confirm_password": ["Passwords do not match."]
}
```

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 404 Not Found
```json
{
  "error": "Wishlist item not found"
}
```

---

## Testing with cURL

### Register
```bash
curl -X POST http://localhost:8000/api/v1/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePassword123",
    "confirm_password": "SecurePassword123"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePassword123"
  }'
```

### Get Profile (with token)
```bash
curl -X GET http://localhost:8000/api/v1/user/profile/ \
  -H "Authorization: Bearer {access_token}"
```

### Get Wishlist
```bash
curl -X GET http://localhost:8000/api/v1/user/wishlist/ \
  -H "Authorization: Bearer {access_token}"
```

### Add to Wishlist
```bash
curl -X POST http://localhost:8000/api/v1/user/wishlist/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{"product_id": 5}'
```

### Remove from Wishlist
```bash
curl -X DELETE http://localhost:8000/api/v1/user/wishlist/remove/5/ \
  -H "Authorization: Bearer {access_token}"
```

---

## Testing with Python

### Using requests library
```python
import requests

BASE_URL = "http://localhost:8000/api/v1"

# Register
register_data = {
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePassword123",
    "confirm_password": "SecurePassword123"
}
response = requests.post(f"{BASE_URL}/auth/register/", json=register_data)
print(response.json())

# Login
login_data = {
    "email": "john@example.com",
    "password": "SecurePassword123"
}
response = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
tokens = response.json()
access_token = tokens['access']

# Get Profile
headers = {"Authorization": f"Bearer {access_token}"}
response = requests.get(f"{BASE_URL}/user/profile/", headers=headers)
print(response.json())

# Add to Wishlist
wishlist_data = {"product_id": 5}
response = requests.post(f"{BASE_URL}/user/wishlist/", json=wishlist_data, headers=headers)
print(response.json())

# Get Wishlist
response = requests.get(f"{BASE_URL}/user/wishlist/", headers=headers)
print(response.json())
```

---

## JWT Token Details

### Access Token
- **Lifetime:** 60 minutes
- **Use:** API requests
- **Header:** `Authorization: Bearer {token}`

### Refresh Token
- **Lifetime:** 7 days
- **Use:** Get new access token
- **Endpoint:** `/api/v1/auth/token/refresh/`

---

## Database Schema

### User Model
```python
id (PK)
username (unique)
email (unique)
password (hashed)
joined_at (auto_now_add)
is_active
last_login
```

### Wishlist Model
```python
id (PK)
user_id (FK to User)
product_id (IntegerField)
created_at (auto_now_add)
unique_together: (user, product_id)
```

---

## Running Tests

```bash
python manage.py test users
```

---

## Troubleshooting

### "Authentication credentials were not provided"
- Ensure token is sent in `Authorization: Bearer {token}` header
- Token may have expired, use refresh endpoint

### "Invalid email or password"
- Check email spelling
- Ensure password is correct case-sensitive

### "Email already registered"
- Email is unique per user
- Use different email or login if already registered

### "Product does not exist"
- Verify product_id exists in Laptop model
- Check that product was created before adding to wishlist

---

## Security Notes

⚠️ **Important for Production:**
1. Set `DEBUG = False` in settings
2. Use strong, unique `SECRET_KEY`
3. Configure `ALLOWED_HOSTS` properly
4. Enable HTTPS/SSL
5. Set secure cookie flags
6. Keep dependencies updated
7. Implement rate limiting for auth endpoints
8. Use environment variables for sensitive data

---

## Future Enhancements

- [ ] Token blacklist persistence (database)
- [ ] Email verification on registration
- [ ] Password reset functionality
- [ ] Social authentication (Google, GitHub)
- [ ] Two-factor authentication
- [ ] User roles and permissions
- [ ] Wishlist sharing feature
- [ ] Price drop notifications for wishlist items

---

## Support

For issues or questions, refer to:
- [Django REST Framework Docs](https://www.django-rest-framework.org/)
- [SimpleJWT Docs](https://django-rest-framework-simplejwt.readthedocs.io/)
- [Django Docs](https://docs.djangoproject.com/)
