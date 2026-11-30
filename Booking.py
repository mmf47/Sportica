
from datetime import datetime
from typing import Optional


class Booking:
    def __init__(self, bookingID: int, athleteID: int, slotID: int):
        """
        Initialize a booking with its ID, athlete ID, and reserved time slot.
        Set the creation time, initial status, and cancellation time.
        """
        self.bookingID = bookingID
        self.athleteID = athleteID
        self.slotID = slotID

        self.createdAt = datetime.now()
        self.status = "confirmed"
        self.cancelledAt: Optional[datetime] = None

    def cancel(self):
        """Cancel the booking and record the cancellation time."""
        if self.status == "cancelled":
            return False

        self.status = "cancelled"
        self.cancelledAt = datetime.now()
        return True

    def isCancelled(self):
        """Check whether the booking has been cancelled."""
        return self.status == "cancelled"

    def isActive(self):
        """Check whether the booking is still active."""
        return self.status == "confirmed"

    def getDetails(self):
        """Return the booking information."""
        return {
            "bookingID": self.bookingID,
            "athleteID": self.athleteID,
            "slotID": self.slotID,
            "createdAt": self.createdAt,
            "status": self.status,
            "cancelledAt": self.cancelledAt
        }
