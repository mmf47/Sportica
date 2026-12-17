
import pytest
from datetime import datetime

from Booking import Booking


@pytest.mark.parametrize("booking_id, athlete_id, slot_id", [
    (1, 101, 201),
    (2, 102, 202),
    (3, 103, 203)
])
def test_create_booking(booking_id, athlete_id, slot_id):

    booking = Booking(booking_id, athlete_id, slot_id)

    assert booking.bookingID == booking_id
    assert booking.athleteID == athlete_id
    assert booking.slotID == slot_id
    assert booking.status == "confirmed"
    assert booking.cancelledAt is None


def test_cancel_booking():

    booking = Booking(1, 101, 201)

    result = booking.cancel()

    assert result is True
    assert booking.status == "cancelled"
    assert booking.cancelledAt is not None


def test_cancellation_timestamp():

    booking = Booking(1, 101, 201)

    booking.cancel()

    assert isinstance(booking.cancelledAt, datetime)
    assert booking.cancelledAt >= booking.createdAt


def test_is_cancelled():

    booking = Booking(1, 101, 201)

    booking.cancel()

    assert booking.isCancelled() is True


def test_is_active():

    booking = Booking(1, 101, 201)

    assert booking.isActive() is True

    booking.cancel()

    assert booking.isActive() is False


def test_cancel_booking_twice():

    booking = Booking(1, 101, 201)

    first_result = booking.cancel()
    second_result = booking.cancel()

    assert first_result is True
    assert second_result is False
    assert booking.status == "cancelled"


def test_get_booking_details():

    booking = Booking(1, 101, 201)

    details = booking.getDetails()

    assert details["bookingID"] == 1
    assert details["athleteID"] == 101
    assert details["slotID"] == 201
    assert details["status"] == "confirmed"
    assert details["cancelledAt"] is None
    assert isinstance(details["createdAt"], datetime)
