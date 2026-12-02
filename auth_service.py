import hashlib
import os

# Store registered users
users = {}

# Function to hash a password
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt, 600000
    ).hex()

# Function to register a new user
def register_user(email, password):

    # Check if the user already exists
    if email in users:
        return "User already exists"

    # Check password length
    if len(password) < 12:
        return "Password is too short"

    # Generate salt and hash the password
    salt = os.urandom(16)

    # Store user information
    users[email] = {
        "salt": salt.hex(),
        "password": hash_password(password, salt)
    }

    return "Registration successful"