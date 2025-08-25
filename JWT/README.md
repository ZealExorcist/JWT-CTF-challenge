# JWT Security Attack Demonstration

  

## Overview

  

This project demonstrates common JWT (JSON Web Token) security vulnerabilities and attack vectors for educational purposes. The demonstration includes practical examples of JWT attacks and their mitigations.

  

## ⚠️ DISCLAIMER

  

**This tool is for educational and authorized testing purposes only. Do not use against systems you do not own or have explicit permission to test. Unauthorized access to computer systems is illegal.**

  

## Features

  

This demonstration covers the following JWT attacks:

  

1. **None Algorithm Attack (alg=none)** - Bypassing signature verification

2. **Weak Secret Brute Force** - Cracking weak HMAC secrets

3. **Algorithm Confusion Attack** - RSA to HMAC confusion

4. **Token Manipulation & Replay** - Modifying token claims

  

## Requirements

  

### Python Dependencies

  

```bash

pip install PyJWT[crypto] cryptography

```

  

### System Requirements

  

- Python 3.7+

- Internet connection (for some demonstrations)

  

## Installation

  

1. Clone or download this repository

2. Install dependencies:

   ```bash

   pip install -r requirements.txt

   ```

3. Run the demonstration:

   ```bash

   python jwt_attack_demo.py

   ```

  

## Usage

  

### Basic Execution

  

```bash

python jwt_attack_demo.py

```

  

### Individual Attack Demonstrations

  

You can modify the script to run specific attacks by commenting out others in the `run_all_attacks()` method.

  

## Attack Descriptions

  

### 1. None Algorithm Attack

  

**Vulnerability**: JWT specification allows `"alg": "none"` for unsigned tokens

**Attack**: Modify algorithm to "none" and remove signature

**Impact**: Complete authentication bypass

  

**Example**:

```python

# Malicious token with alg=none

header = {"alg": "none", "typ": "JWT"}

payload = {"sub": "admin", "admin": True}

# No signature required!

```

  

### 2. Weak Secret Brute Force

  

**Vulnerability**: Using weak or predictable HMAC secrets

**Attack**: Dictionary/brute force attack on token signature

**Impact**: Token forgery and privilege escalation

  

**Tools**:

- hashcat: `hashcat -m 16500 token.txt wordlist.txt`

- Custom brute force (included in demo)

  

### 3. Algorithm Confusion

  

**Vulnerability**: Accepting multiple algorithms without proper validation

**Attack**: Change RS256 to HS256, use public key as HMAC secret

**Impact**: Token forgery without private key

  

**Technical Details**:

- RSA public key used as HMAC secret

- Server validates with same public key

- Attacker can forge valid tokens

  

### 4. Token Manipulation & Replay

  

**Vulnerability**: Lack of proper token validation and expiration

**Attack**: Modify token claims or reuse captured tokens

**Impact**: Privilege escalation, unauthorized access

  

## Security Testing Scenarios

  

### Scenario 1: Penetration Testing

- Test JWT implementation in web applications

- Identify weak configurations

- Validate security controls

  

### Scenario 2: Security Awareness Training

- Demonstrate common JWT vulnerabilities

- Show impact of poor implementation

- Train developers on secure coding

  

### Scenario 3: Vulnerability Research

- Analyze JWT libraries for weaknesses

- Test different algorithm implementations

- Research new attack vectors

  

## Mitigation Strategies

  

### 1. Algorithm Whitelist

```python

# Only allow specific algorithms

jwt.decode(token, secret, algorithms=["HS256"])

```

  

### 2. Strong Secrets

```python

# Use cryptographically random secrets (256+ bits)

import secrets

secret = secrets.token_bytes(32)

```

  

### 3. Proper Validation

```python

# Validate all claims

jwt.decode(token, secret, algorithms=["HS256"],

          audience="myapp", issuer="myserver")

```

  

### 4. Short Expiration

```python

# Use short token lifetimes

payload = {

    "exp": datetime.utcnow() + timedelta(minutes=15)

}

```

  

## Output Examples

  

The demonstration will show:

- Original legitimate tokens

- Attack payloads and methods

- Successful exploitations

- Mitigation recommendations

  

## Troubleshooting

  

### Common Issues

  

1. **Module Import Errors**

   ```bash

   pip install --upgrade PyJWT[crypto] cryptography

   ```

  

2. **Cryptography Backend Issues**

   ```bash

   pip install --upgrade cryptography

   ```

  

3. **Permission Errors**

   - Run with appropriate permissions

   - Check file system access

  

## Educational Resources

  

### Learning Materials

- [JWT.io](https://jwt.io/) - JWT debugger and documentation

- [OWASP JWT Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)

- [PortSwigger JWT Attacks](https://portswigger.net/web-security/jwt)

  

### Security Tools

- **Burp Suite** - JWT Editor extension

- **hashcat** - Password cracking tool

- **john** - John the Ripper password cracker

- **jwt_tool** - JWT manipulation toolkit

  

## Legal and Ethical Considerations

  

### Authorized Testing Only

- Obtain proper authorization before testing

- Follow responsible disclosure practices

- Respect system owners and users

  

### Educational Purpose

- Use for learning and skill development

- Share knowledge responsibly

- Promote security awareness

  

## Contributing

  

Contributions are welcome! Please:

1. Fork the repository

2. Create a feature branch

3. Add tests for new attacks

4. Submit a pull request

  

## License

  

This project is licensed under the MIT License - see the LICENSE file for details.

  

## References

  

- RFC 7519: JSON Web Token (JWT)

- OWASP Top 10 API Security Risks

- Common JWT Attack Vectors and Mitigations

- Cryptographic Security Best Practices

  

## Contact

  

For questions, suggestions, or security concerns, please create an issue in the repository.

  

---

  

**Remember: With great power comes great responsibility. Use this knowledge to build more secure systems, not to cause harm.**