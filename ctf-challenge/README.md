# JWT CTF Challenge: "The Quantum Banking Heist"

## 🏦 Scenario
Welcome to QuantumBank, the world's most "secure" financial institution! Your mission is to infiltrate their revolutionary blockchain-backed banking system and steal the ultimate prize: the **Golden Bitcoin Wallet** containing exactly `1,337,420` coins.

## 🎯 Challenge Description
You've been hired as a "security researcher" (wink wink) to test QuantumBank's new JWT-based authentication system. The bank claims their system is unhackable because:
- They use "military-grade" JWT tokens
- Their secret keys are "quantum-encrypted" 
- They implement "blockchain-verified" user privileges

Your job: Prove them wrong and drain their Golden Bitcoin Wallet!

## 🚀 Getting Started
1. Start the banking server: `python quantum_bank.py`
2. The bank will be running on `http://localhost:8080`
3. You start as a regular customer with $100 in your account
4. Your goal: Become an admin and access the Golden Bitcoin Wallet

## 🔍 Available Endpoints
- `GET /` - Banking dashboard
- `POST /login` - Login with credentials
- `GET /account` - View account balance (requires JWT)
- `POST /transfer` - Transfer money (requires JWT)
- `GET /admin/vault` - Access Golden Bitcoin Wallet (admin only)
- `GET /admin/users` - View all users (admin only)
- `POST /admin/mint` - Create new money (admin only)

## 🗝️ Initial Credentials
- Username: `alice`
- Password: `password123`

## 🏁 Victory Conditions
Successfully access the Golden Bitcoin Wallet and retrieve the flag!

## 💡 Hints
1. "Nobody ever reads the source code" - Bank Security Officer
2. "Our JWT implementation is flawless, we even handle unsigned tokens!" - Lead Developer
3. "We use the same technology as Bitcoin, so it's definitely secure!" - Marketing Team
4. "The admin password is super secure - it's based on our founding year!" - CEO

## 🛡️ Difficulty Level
**Medium** - Requires understanding of JWT vulnerabilities and basic cryptography

---
*Good luck, and remember: this is just a simulation! 😉*
