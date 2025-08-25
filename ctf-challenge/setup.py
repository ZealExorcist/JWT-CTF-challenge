#!/usr/bin/env python3
"""
QuantumBank CTF Challenge Setup Script
"""

import subprocess
import sys
import os
import time

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def check_python_version():
    """Check if Python version is suitable"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7+ required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def setup_challenge():
    """Set up the CTF challenge environment"""
    print("=" * 60)
    print("🏦 QUANTUMBANK CTF CHALLENGE SETUP")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Install requirements
    if not install_requirements():
        return False
    
    print("\n🎯 Challenge Setup Complete!")
    print("-" * 30)
    print("🚀 To start the challenge:")
    print("   python quantum_bank.py")
    print("")
    print("🌐 Then visit: http://localhost:8080")
    print("")
    print("🔑 Demo credentials:")
    print("   Username: alice")
    print("   Password: password123")
    print("")
    print("🛠️ Exploitation toolkit:")
    print("   python exploit_toolkit.py")
    print("")
    print("📚 Read README.md for full instructions")
    print("📋 Check SOLUTION.md for walkthrough")
    
    return True

def quick_start():
    """Quick start option to run the challenge immediately"""
    print("\n🚀 Quick Start Option")
    print("-" * 20)
    
    choice = input("Would you like to start the server now? (y/n): ").lower()
    
    if choice in ['y', 'yes']:
        print("\n🏦 Starting QuantumBank server...")
        print("Press Ctrl+C to stop the server")
        print("-" * 40)
        
        try:
            # Import and run the bank
            import quantum_bank
        except ImportError:
            # If import fails, try running as subprocess
            subprocess.run([sys.executable, "quantum_bank.py"])
        except KeyboardInterrupt:
            print("\n\n👋 Server stopped. Thanks for playing!")

if __name__ == "__main__":
    if setup_challenge():
        quick_start()
    else:
        print("\n❌ Setup failed. Please check the errors above.")
        sys.exit(1)
