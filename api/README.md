# Secure API with JWT Authentication

A secure REST API built with Flask that implements user registration, authentication, and protected routes using JWT tokens.

## Features

- **User Registration**: Secure user registration with password hashing (PBKDF2-SHA256)
- **JWT Authentication**: Token-based authentication with configurable expiry (1 hour default)
- **Protected Routes**: Access control using JWT middleware
- **Input Validation**: Comprehensive validation for email format and password strength
- **Security Headers**: Proper HTTP status codes and error handling
- **Password Requirements**: Enforces strong passwords (8+ chars, uppercase, lowercase, numeric)

## Security Implementation

- **Password Hashing**: Uses Werkzeug's PBKDF2-SHA256 for secure password storage
- **JWT Signing**: HS256 algorithm with configurable secret key
- **Token Expiry**: Tokens expire after 1 hour to limit exposure
- **Input Sanitization**: Email normalization and input validation
- **Error Handling**: Generic error messages to prevent information disclosure

## Prerequisites

- Python 3.7+
- pip (Python package manager)

## Installation & Setup

1. **Clone or download the project files**
   ```bash
   # Ensure you have secure_api.py and requirements.txt
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables (IMPORTANT)**
   ```bash
   # On Windows:
   set SECRET_KEY=your-super-secret-key-here-make-it-random-and-long
   
   # On macOS/Linux:
   export SECRET_KEY=your-super-secret-key-here-make-it-random-and-long
   ```

5. **Run the API server**
   ```bash
   python secure_api.py
   ```

   The server will start on `http://localhost:5000`

## API Endpoints

### 1. Health Check
- **URL**: `GET /health`
- **Purpose**: Check if the API is running
- **Authentication**: None required

### 2. User Registration
- **URL**: `POST /register`
- **Purpose**: Register a new user account
- **Authentication**: None required
- **Body**: JSON
  ```json
  {
    "name": "John Doe",
    "email": "john@example.com",
    "password": "SecurePass123"
  }
  ```

### 3. User Login
- **URL**: `POST /login`
- **Purpose**: Authenticate user and receive JWT token
- **Authentication**: None required
- **Body**: JSON
  ```json
  {
    "email": "john@example.com",
    "password": "SecurePass123"
  }
  ```

### 4. Get User Profile
- **URL**: `GET /profile`
- **Purpose**: Get authenticated user's profile information
- **Authentication**: Bearer token required
- **Headers**: `Authorization: Bearer <your_jwt_token>`

## Testing Instructions

### Using curl

1. **Health Check**
   ```bash
   curl -X GET http://localhost:5000/health
   ```

2. **Register a new user**
   ```bash
   curl -X POST http://localhost:5000/register \
     -H "Content-Type: application/json" \
     -d '{
       "name": "John Doe",
       "email": "john@example.com",
       "password": "SecurePass123"
     }'
   ```

3. **Login and get JWT token**
   ```bash
   curl -X POST http://localhost:5000/login \
     -H "Content-Type: application/json" \
     -d '{
       "email": "john@example.com",
       "password": "SecurePass123"
     }'
   ```
   
   **Save the token from the response!**

4. **Access protected profile endpoint**
   ```bash
   curl -X GET http://localhost:5000/profile \
     -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
   ```

### Using Postman

1. **Import Collection**: Create a new collection in Postman

2. **Health Check Request**:
   - Method: GET
   - URL: `http://localhost:5000/health`

3. **Register Request**:
   - Method: POST
   - URL: `http://localhost:5000/register`
   - Headers: `Content-Type: application/json`
   - Body (raw JSON):
     ```json
     {
       "name": "Jane Smith",
       "email": "jane@example.com",
       "password": "MyPassword456"
     }
     ```

4. **Login Request**:
   - Method: POST
   - URL: `http://localhost:5000/login`
   - Headers: `Content-Type: application/json`
   - Body (raw JSON):
     ```json
     {
       "email": "jane@example.com",
       "password": "MyPassword456"
     }
     ```

5. **Profile Request**:
   - Method: GET
   - URL: `http://localhost:5000/profile`
   - Headers: `Authorization: Bearer <paste_token_here>`

## Password Requirements

Passwords must meet the following criteria:
- Minimum 8 characters long
- At least one uppercase letter (A-Z)
- At least one lowercase letter (a-z)
- At least one numeric digit (0-9)

## Response Formats

### Successful Registration
```json
{
  "message": "User registered successfully"
}
```

### Successful Login
```json
{
  "message": "Login successful",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "expires_in": 3600
}
```

### User Profile
```json
{
  "profile": {
    "name": "John Doe",
    "email": "john@example.com",
    "created_at": "2025-08-25T14:30:00.000000"
  }
}
```

### Error Responses
```json
{
  "message": "Error description"
}
```

## Security Considerations

### Production Deployment
1. **Change the secret key**: Use a strong, randomly generated secret key
2. **Use HTTPS**: Deploy behind a reverse proxy with SSL/TLS
3. **Database**: Replace in-memory storage with a proper database (PostgreSQL, MongoDB, etc.)
4. **Rate Limiting**: Implement rate limiting for API endpoints
5. **CORS**: Configure CORS policy for your frontend domain
6. **Logging**: Implement proper logging and monitoring
7. **Input Validation**: Consider additional input sanitization
8. **Token Refresh**: Implement refresh token mechanism for longer sessions

### Environment Variables
Set these environment variables in production:
```bash
SECRET_KEY=your-very-secure-random-secret-key-at-least-32-characters
FLASK_ENV=production
```

## Troubleshooting

### Common Issues

1. **"Token is missing" error**
   - Ensure you're including the Authorization header
   - Format: `Authorization: Bearer <token>`

2. **"Invalid credentials" error**
   - Check email and password are correct
   - Email comparison is case-insensitive

3. **"Token has expired" error**
   - Login again to get a new token
   - Tokens expire after 1 hour by default

4. **"User already exists" error**
   - The email is already registered
   - Use a different email or login instead

5. **Password validation errors**
   - Check password meets strength requirements
   - Must be 8+ chars with upper, lower, and numeric characters

## Testing Script Example

Create a simple test script:

```python
import requests
import json

BASE_URL = "http://localhost:5000"

# Test registration
register_data = {
    "name": "Test User",
    "email": "test@example.com", 
    "password": "TestPass123"
}

response = requests.post(f"{BASE_URL}/register", json=register_data)
print("Registration:", response.json())

# Test login
login_data = {
    "email": "test@example.com",
    "password": "TestPass123"
}

response = requests.post(f"{BASE_URL}/login", json=login_data)
token_data = response.json()
print("Login:", token_data)

# Test protected route
if 'token' in token_data:
    headers = {"Authorization": f"Bearer {token_data['token']}"}
    response = requests.get(f"{BASE_URL}/profile", headers=headers)
    print("Profile:", response.json())
```

## License

This is a demonstration project for educational purposes. Use at your own risk in production environments.