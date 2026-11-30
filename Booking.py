from datetime import datetime
from typing import Optional


class Booking:
    def __init__(
        self,
        booking_id: int,
        athlete_id: int,
        slot_id: int
    ):
        self.booking_id = booking_id
        self.athlete_id = athlete_id
        self.slot_id = slot_id

        self.created_at = datetime.now()
        self.status = "confirmed"
        self.cancelled_at: Optional[datetime] = None

    def cancel(self):
        """Cancel the booking and record the cancellation time."""
        if self.status == "cancelled":
            return False

        self.status = "cancelled"
        self.cancelled_at = datetime.now()
        return True

    def is_cancelled(self):
        """Check whether the booking has been cancelled."""
        return self.status == "cancelled"

    def is_active(self):
        """Check whether the booking is still active."""
        return self.status == "confirmed"

    def get_details(self):
        """Return the booking information."""
        return {
            "bookingID": self.booking_id,
            "athleteID": self.athlete_id,
            "slotID": self.slot_id,
            "createdAt": self.created_at,
            "status": self.status,
            "cancelledAt": self.cancelled_at
        }