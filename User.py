class User:
    """A person who has an account in Sportica."""

    def __init__(self, userId: int, name: str, email: str, passwordHash: str):
        """Create a user with their ID, name, email and hashed password."""
        self.userId = userId
        self.name = name
        self.email = email
        self.passwordHash = passwordHash

    def getDetails(self) -> dict:
        """Return the user information without the password hash."""
        return {
            "userId": self.userId,
            "name": self.name,
            "email": self.email,
        }
// comment
