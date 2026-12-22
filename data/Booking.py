
from datetime import datetime


class Booking:
    """Represents a player's court booking."""

    def __init__(self, bookingID, athleteID, slotID):
        self.bookingID = bookingID
        self.athleteID = athleteID
        self.slotID = slotID
        self.status = "confirmed"
        self.createdAt = datetime.now()
        self.cancelledAt = None

    def cancel(self):
        """Cancel an active booking."""
        if self.status == "cancelled":
            return False

        self.status = "cancelled"
        self.cancelledAt = datetime.now()
        return True

    def isCancelled(self):
        return self.status == "cancelled"

    def isActive(self):
        return self.status == "confirmed"

    def getDetails(self):
        return {
            "bookingID": self.bookingID,
            "athleteID": self.athleteID,
            "slotID": self.slotID,
            "status": self.status,
            "createdAt": self.createdAt,
            "cancelledAt": self.cancelledAt
        }
