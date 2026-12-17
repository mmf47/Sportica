
class User:
    """Represents a Sportica user."""

    def __init__(self, userId, name, email, passwordHash):
        self.userId = userId
        self.name = name
        self.email = email
        self.passwordHash = passwordHash
        self.isVerified = False

    def verifyAccount(self):
        self.isVerified = True

    def checkPassword(self, passwordHash):
        return self.passwordHash == passwordHash

    def getDetails(self):
        return {
            "userId": self.userId,
            "name": self.name,
            "email": self.email,
            "isVerified": self.isVerified
        }

