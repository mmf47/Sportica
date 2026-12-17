
from data.User import User
import hashlib
import secrets

class AuthService:

    def __init__(self):
        self.users = {}
        self.verification_codes = {}
        self.next_user_id = 1

    def hashPassword(self, password):
        return hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            b"sportica_demo_salt",
            100000
        ).hex()

    def signUp(self, name, email, password):

        email = email.strip().lower()

        if email in self.users:
            return "Account already exists. Please log in."

        if not name.strip() or "@" not in email or len(password) < 6:
            return "Invalid registration details."

        password_hash = self.hashPassword(password)

        user = User(
            self.next_user_id,
            name,
            email,
            password_hash
        )

        self.users[email] = user
        self.next_user_id += 1

        # Generate a verification code for the prototype
        code = str(secrets.randbelow(900000) + 100000)
        self.verification_codes[email] = code

        return {
            "message": "Account created. Verification required.",
            "verification_code": code
        }

    def verifyAccount(self, email, code):

        email = email.strip().lower()

        if email not in self.users:
            return "Account not found."

        if self.verification_codes.get(email) != code:
            return "Invalid verification code."

        self.users[email].verifyAccount()
        del self.verification_codes[email]

        return "Account verified successfully."

    def login(self, email, password):

        email = email.strip().lower()

        if email not in self.users:
            return "Account does not exist."

        user = self.users[email]

        if not user.isVerified:
            return "Please verify your account first."

        if user.passwordHash != self.hashPassword(password):
            return "Incorrect password."

        return user
