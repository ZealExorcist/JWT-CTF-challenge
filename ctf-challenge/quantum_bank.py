#!/usr/bin/env python3
"""
QuantumBank CTF Challenge - JWT Security Testing
A vulnerable banking application for educational purposes
"""

from flask import Flask, request, jsonify, render_template_string, redirect, url_for
import jwt
import json
import base64
import hashlib
import time
import secrets
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend
from functools import wraps

app = Flask(__name__)

# Bank configuration
BANK_NAME = "QuantumBank"
FOUNDING_YEAR = "2019"  # Hint for brute force attack
WEAK_SECRET = "quantum"  # Vulnerable secret for HS256
GOLDEN_WALLET_BALANCE = 1337420

# RSA Keys for RS256 (will be vulnerable to algorithm confusion)
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
    backend=default_backend()
)

public_key = private_key.public_key()
public_key_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

# User database (in memory for CTF)
users_db = {
    "alice": {
        "password": "password123",
        "balance": 100,
        "admin": False,
        "user_id": "usr_001"
    },
    "admin": {
        "password": f"admin{FOUNDING_YEAR}",  # admin2019 - brute forceable
        "balance": 50000,
        "admin": True,
        "user_id": "usr_admin"
    },
    "quantumbot": {
        "password": "impossible_to_guess_" + secrets.token_hex(16),
        "balance": GOLDEN_WALLET_BALANCE,
        "admin": True,
        "user_id": "usr_quantum",
        "special": "golden_wallet_owner"
    }
}

# HTML Templates
DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>{{ bank_name }} - Secure Banking</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
        .container { max-width: 800px; margin: 0 auto; background: rgba(255,255,255,0.1); padding: 30px; border-radius: 15px; }
        .header { text-align: center; margin-bottom: 30px; }
        .section { background: rgba(255,255,255,0.1); padding: 20px; margin: 15px 0; border-radius: 10px; }
        .balance { font-size: 24px; color: #FFD700; }
        .btn { background: #4CAF50; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin: 5px; }
        .btn:hover { background: #45a049; }
        .danger { background: #f44336; }
        .warning { background: #ff9800; }
        input[type="text"], input[type="password"] { padding: 10px; margin: 5px; border: none; border-radius: 5px; width: 200px; }
        .jwt-token { word-break: break-all; background: rgba(0,0,0,0.3); padding: 10px; border-radius: 5px; font-family: monospace; font-size: 12px; }
        .footer { text-align: center; margin-top: 30px; font-size: 12px; opacity: 0.7; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏦 {{ bank_name }}</h1>
            <p>The Future of Quantum-Secured Banking</p>
        </div>
        
        {% if user %}
        <div class="section">
            <h2>Welcome, {{ user.name }}!</h2>
            <div class="balance">💰 Balance: ${{ user.balance }}</div>
            {% if user.admin %}
            <p>🔑 Admin Access: <span style="color: #4CAF50;">GRANTED</span></p>
            {% else %}
            <p>🔒 Admin Access: <span style="color: #f44336;">DENIED</span></p>
            {% endif %}
        </div>
        
        <div class="section">
            <h3>Account Actions</h3>
            <button class="btn" onclick="viewAccount()">📊 View Account Details</button>
            <button class="btn warning" onclick="showTransfer()">💸 Transfer Money</button>
            {% if user.admin %}
            <button class="btn danger" onclick="accessVault()">🏆 Access Golden Vault</button>
            <button class="btn danger" onclick="viewUsers()">👥 View All Users</button>
            <button class="btn danger" onclick="showMint()">💰 Mint Money</button>
            {% endif %}
        </div>
        
        <div id="transfer-section" class="section" style="display: none;">
            <h3>Transfer Money</h3>
            <input type="text" id="recipient" placeholder="Recipient Username">
            <input type="text" id="amount" placeholder="Amount">
            <button class="btn" onclick="transferMoney()">Send</button>
        </div>
        
        <div id="mint-section" class="section" style="display: none;">
            <h3>Mint New Money (Admin Only)</h3>
            <input type="text" id="mint-amount" placeholder="Amount to mint">
            <button class="btn danger" onclick="mintMoney()">💰 Create Money</button>
        </div>
        
        <div class="section">
            <h3>🔐 Your JWT Token</h3>
            <p style="font-size: 12px;">For debugging purposes (totally secure, trust us!):</p>
            <div class="jwt-token" id="jwt-display">{{ jwt_token }}</div>
            <button class="btn" onclick="copyToken()">📋 Copy Token</button>
        </div>
        
        {% else %}
        <div class="section">
            <h2>🔑 Login to QuantumBank</h2>
            <form method="POST" action="/login">
                <input type="text" name="username" placeholder="Username" required><br>
                <input type="password" name="password" placeholder="Password" required><br>
                <button type="submit" class="btn">Login</button>
            </form>
        </div>
        
        <div class="section">
            <h3>Demo Credentials</h3>
            <p>👤 <strong>Regular User:</strong> alice / password123</p>
            <p>💡 <em>Hint: The admin credentials might be related to when this bank was founded...</em></p>
        </div>
        {% endif %}
        
        <div class="footer">
            <p>🔒 Secured by Quantum-Encrypted JWT Technology™</p>
            <p>🌟 Winner of "Most Secure Bank 2024" by CyberSecurity Monthly</p>
        </div>
    </div>

    <script>
        function showTransfer() {
            document.getElementById('transfer-section').style.display = 'block';
        }
        
        function showMint() {
            document.getElementById('mint-section').style.display = 'block';
        }
        
        function copyToken() {
            const tokenElement = document.getElementById('jwt-display');
            navigator.clipboard.writeText(tokenElement.textContent);
            alert('JWT token copied to clipboard!');
        }
        
        function viewAccount() {
            fetch('/account', {
                headers: {
                    'Authorization': 'Bearer ' + document.getElementById('jwt-display').textContent
                }
            })
            .then(response => response.json())
            .then(data => alert(JSON.stringify(data, null, 2)));
        }
        
        function transferMoney() {
            const recipient = document.getElementById('recipient').value;
            const amount = document.getElementById('amount').value;
            
            fetch('/transfer', {
                method: 'POST',
                headers: {
                    'Authorization': 'Bearer ' + document.getElementById('jwt-display').textContent,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({recipient: recipient, amount: parseFloat(amount)})
            })
            .then(response => response.json())
            .then(data => {
                alert(JSON.stringify(data, null, 2));
                if(data.success) location.reload();
            });
        }
        
        function accessVault() {
            fetch('/admin/vault', {
                headers: {
                    'Authorization': 'Bearer ' + document.getElementById('jwt-display').textContent
                }
            })
            .then(response => response.json())
            .then(data => alert(JSON.stringify(data, null, 2)));
        }
        
        function viewUsers() {
            fetch('/admin/users', {
                headers: {
                    'Authorization': 'Bearer ' + document.getElementById('jwt-display').textContent
                }
            })
            .then(response => response.json())
            .then(data => alert(JSON.stringify(data, null, 2)));
        }
        
        function mintMoney() {
            const amount = document.getElementById('mint-amount').value;
            
            fetch('/admin/mint', {
                method: 'POST',
                headers: {
                    'Authorization': 'Bearer ' + document.getElementById('jwt-display').textContent,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({amount: parseFloat(amount)})
            })
            .then(response => response.json())
            .then(data => {
                alert(JSON.stringify(data, null, 2));
                if(data.success) location.reload();
            });
        }
    </script>
</body>
</html>
"""

def verify_jwt_token(token):
    """
    Vulnerable JWT verification function with multiple attack vectors:
    1. None algorithm vulnerability
    2. Algorithm confusion (RS256 -> HS256)
    3. Weak secret brute force
    4. Missing algorithm specification
    """
    try:
        # Decode header to check algorithm
        header = jwt.get_unverified_header(token)
        algorithm = header.get('alg', 'HS256')
        
        # VULNERABILITY 1: Accept "none" algorithm
        if algorithm.lower() == 'none':
            # For "none" algorithm, just decode without verification
            payload = jwt.decode(token, options={"verify_signature": False}, algorithms=["none"])
            return payload
        
        # VULNERABILITY 2: Algorithm confusion attack
        if algorithm == 'HS256':
            # Try multiple possible secrets
            possible_secrets = [
                WEAK_SECRET,  # Main weak secret
                f"admin{FOUNDING_YEAR}",  # Predictable secret
                "secret", "password", "key", "jwt",
                public_key_pem,  # Algorithm confusion vulnerability
                public_key_pem.decode() if isinstance(public_key_pem, bytes) else public_key_pem
            ]
            
            for secret in possible_secrets:
                try:
                    payload = jwt.decode(token, secret, algorithms=["HS256"])
                    return payload
                except jwt.InvalidSignatureError:
                    continue
                except Exception:
                    continue
        
        # VULNERABILITY 3: RS256 with public key
        elif algorithm == 'RS256':
            try:
                payload = jwt.decode(token, public_key, algorithms=["RS256"])
                return payload
            except jwt.InvalidSignatureError:
                pass
        
        # VULNERABILITY 4: Accept any algorithm if no specific check
        try:
            # This is vulnerable - allows algorithm substitution
            payload = jwt.decode(token, WEAK_SECRET, algorithms=None)  # Accept any algorithm
            return payload
        except:
            pass
            
        return None
        
    except Exception as e:
        print(f"JWT verification error: {e}")
        return None

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({"error": "No token provided"}), 401
        
        if token.startswith('Bearer '):
            token = token[7:]
        
        payload = verify_jwt_token(token)
        if not payload:
            return jsonify({"error": "Invalid token"}), 401
        
        request.user = payload
        return f(*args, **kwargs)
    return decorated

def require_admin(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not hasattr(request, 'user') or not request.user.get('admin', False):
            return jsonify({"error": "Admin access required"}), 403
        return f(*args, **kwargs)
    return decorated

@app.route('/')
def dashboard():
    token = request.cookies.get('jwt_token')
    user_data = None
    
    if token:
        payload = verify_jwt_token(token)
        if payload:
            username = payload.get('sub')
            if username in users_db:
                user_data = {
                    'name': username,
                    'balance': users_db[username]['balance'],
                    'admin': payload.get('admin', False)
                }
    
    return render_template_string(DASHBOARD_HTML, 
                                bank_name=BANK_NAME,
                                user=user_data,
                                jwt_token=token or '')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    if username not in users_db or users_db[username]['password'] != password:
        return jsonify({"error": "Invalid credentials"}), 401
    
    # Create JWT token with vulnerabilities
    payload = {
        "sub": username,
        "admin": users_db[username]['admin'],
        "user_id": users_db[username]['user_id'],
        "iat": int(time.time()),
        "exp": int(time.time()) + 3600,
        "bank": BANK_NAME
    }
    
    # Use weak secret for HS256
    token = jwt.encode(payload, WEAK_SECRET, algorithm="HS256")
    
    response = redirect(url_for('dashboard'))
    response.set_cookie('jwt_token', token, httponly=False)  # Not httponly for easier manipulation
    return response

@app.route('/account')
@require_auth
def account():
    username = request.user.get('sub')
    if username not in users_db:
        return jsonify({"error": "User not found"}), 404
    
    user_info = users_db[username].copy()
    user_info.pop('password', None)  # Don't expose passwords
    
    return jsonify({
        "user": username,
        "account_info": user_info,
        "token_claims": request.user
    })

@app.route('/transfer', methods=['POST'])
@require_auth
def transfer():
    data = request.get_json()
    recipient = data.get('recipient')
    amount = data.get('amount', 0)
    
    sender = request.user.get('sub')
    
    if recipient not in users_db:
        return jsonify({"error": "Recipient not found"}), 404
    
    if amount <= 0:
        return jsonify({"error": "Invalid amount"}), 400
    
    if users_db[sender]['balance'] < amount:
        return jsonify({"error": "Insufficient funds"}), 400
    
    # Process transfer
    users_db[sender]['balance'] -= amount
    users_db[recipient]['balance'] += amount
    
    return jsonify({
        "success": True,
        "message": f"Transferred ${amount} to {recipient}",
        "new_balance": users_db[sender]['balance']
    })

@app.route('/admin/vault')
@require_auth
@require_admin
def admin_vault():
    # Check if accessing golden wallet
    username = request.user.get('sub')
    
    # Special check for quantum wallet
    if username == 'quantumbot' or request.user.get('user_id') == 'usr_quantum':
        return jsonify({
            "🏆 CONGRATULATIONS! 🏆": "You've successfully hacked the Golden Bitcoin Wallet!",
            "flag": "CTF{JWT_N0n3_4lg0r1thm_4nd_w34k_s3cr3t_pwn3d_qu4ntum_b4nk}",
            "golden_wallet_balance": f"₿{GOLDEN_WALLET_BALANCE}",
            "achievement": "Master JWT Hacker",
            "vulnerabilities_exploited": [
                "None algorithm bypass",
                "Weak secret brute force", 
                "Algorithm confusion attack",
                "Token manipulation"
            ],
            "message": "The quantum-secured bank wasn't so quantum after all! 🎉"
        })
    
    return jsonify({
        "vault_access": "granted",
        "admin_user": username,
        "available_vaults": [
            {"name": "Standard Vault", "balance": "$50,000"},
            {"name": "Premium Vault", "balance": "$250,000"},
            {"name": "Golden Bitcoin Wallet", "balance": f"₿{GOLDEN_WALLET_BALANCE}", "access": "DENIED - Special permissions required"}
        ],
        "hint": "Some accounts have special privileges that aren't visible in the admin flag..."
    })

@app.route('/admin/users')
@require_auth
@require_admin
def admin_users():
    safe_users = {}
    for username, user_data in users_db.items():
        safe_user = user_data.copy()
        safe_user.pop('password', None)
        # Hide the quantum bot's special flag
        if 'special' in safe_user:
            safe_user['special'] = "classified"
        safe_users[username] = safe_user
    
    return jsonify({
        "users": safe_users,
        "total_users": len(safe_users),
        "admin_note": "Some user properties may be hidden for security reasons"
    })

@app.route('/admin/mint', methods=['POST'])
@require_auth
@require_admin
def admin_mint():
    data = request.get_json()
    amount = data.get('amount', 0)
    
    if amount <= 0:
        return jsonify({"error": "Invalid amount"}), 400
    
    username = request.user.get('sub')
    users_db[username]['balance'] += amount
    
    return jsonify({
        "success": True,
        "message": f"Minted ${amount} to your account",
        "new_balance": users_db[username]['balance']
    })

@app.route('/debug/jwt/<token>')
def debug_jwt(token):
    """Debug endpoint to analyze JWT tokens"""
    try:
        header = jwt.get_unverified_header(token)
        payload = jwt.decode(token, options={"verify_signature": False})
        
        return jsonify({
            "header": header,
            "payload": payload,
            "token_parts": token.split('.'),
            "analysis": {
                "algorithm": header.get('alg'),
                "is_signed": len(token.split('.')) == 3 and token.split('.')[2] != '',
                "is_expired": payload.get('exp', 0) < time.time() if 'exp' in payload else False
            }
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    print(f"""
🏦 {BANK_NAME} CTF Challenge Server Starting...

📋 Challenge Information:
   - Server: http://localhost:8080
   - Demo User: alice / password123
   - Goal: Access the Golden Bitcoin Wallet
   
🔧 Available Attack Vectors:
   1. None algorithm bypass
   2. Weak secret brute force  
   3. Algorithm confusion (RS256 → HS256)
   4. Token manipulation
   
💡 Hints:
   - Check the source code for secrets
   - The admin password is related to {FOUNDING_YEAR}
   - JWT tokens are displayed for "debugging"
   - Special users might have hidden properties
   
🎯 Flag Format: CTF{{...}}
""")
    
    app.run(debug=True, host='0.0.0.0', port=8080)
