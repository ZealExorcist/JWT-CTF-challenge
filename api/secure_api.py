
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import datetime
from functools import wraps
import re
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'Secert-key')

users = {}

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'[0-9]', password):
        return False
    return True

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None

        auth_header = request.headers.get('Authorization')
        if auth_header:
            try:
                token = auth_header.split(' ')[1]
            except IndexError:
                return jsonify({'message': 'Invalid token format'}), 401

        if not token:
            return jsonify({'message': 'Token is missing'}), 401

        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            current_user_email = data['email']

            if current_user_email not in users:
                return jsonify({'message': 'Invalid token'}), 401

        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Invalid token'}), 401

        return f(current_user_email, *args, **kwargs)

    return decorated

@app.route('/register', methods=['POST'])
def register():

    try:
        data = request.get_json()

        if not data:
            return jsonify({'message': 'No input data provided'}), 400

        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        name = data.get('name', '').strip()

        if not email or not password or not name:
            return jsonify({'message': 'Email, password, and name are required'}), 400

        if not validate_email(email):
            return jsonify({'message': 'Invalid email format'}), 400

        if not validate_password(password):
            return jsonify({
                'message': 'Password must be at least 8 characters long and contain uppercase, lowercase, and numeric characters'
            }), 400

        if email in users:
            return jsonify({'message': 'User already exists'}), 409

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        users[email] = {
            'name': name,
            'email': email,
            'password': hashed_password,
            'created_at': datetime.datetime.utcnow().isoformat()
        }

        return jsonify({'message': 'User registered successfully'}), 201

    except Exception as e:
        return jsonify({'message': 'Internal server error'}), 500

@app.route('/login', methods=['POST'])
def login():

    try:
        data = request.get_json()

        if not data:
            return jsonify({'message': 'No input data provided'}), 400

        email = data.get('email', '').strip().lower()
        password = data.get('password', '')

        if not email or not password:
            return jsonify({'message': 'Email and password are required'}), 400

        if email not in users:
            return jsonify({'message': 'Invalid credentials'}), 401

        user = users[email]

        if not check_password_hash(user['password'], password):
            return jsonify({'message': 'Invalid credentials'}), 401

        token_payload = {
            'email': email,
            'exp': datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1),
            'iat': datetime.datetime.now(datetime.timezone.utc)
        }

        token = jwt.encode(token_payload, app.config['SECRET_KEY'], algorithm='HS256')

        return jsonify({
            'message': 'Login successful',
            'token': token,
            'expires_in': 3600
        }), 200

    except Exception as e:
        return jsonify({'message': 'Internal server error'}), 500

@app.route('/profile', methods=['GET'])
@token_required
def get_profile(current_user_email):

    try:
        user = users[current_user_email]

        profile = {
            'name': user['name'],
            'email': user['email'],
            'created_at': user['created_at']
        }

        return jsonify({'profile': profile}), 200

    except Exception as e:
        return jsonify({'message': 'Internal server error'}), 500

@app.route('/health', methods=['GET'])
def health_check():

    return jsonify({'status': 'healthy', 'timestamp': datetime.datetime.now(datetime.timezone.utc).isoformat()}), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({'message': 'Endpoint not found'}), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({'message': 'Method not allowed'}), 405

if __name__ == '__main__':

    if not app.config['SECRET_KEY'] or app.config['SECRET_KEY'] == 'Secret-key':
        print("WARNING: Using default secret key. Set SECRET_KEY environment variable in production!")

    app.run(debug=False, host='0.0.0.0', port=5000)
