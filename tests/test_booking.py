
import pytest
from datetime import datetime

from data.Booking import Booking


# RAMM-03: Player cancels a booking
# BB-01: Create a booking with valid IDs; booking should start as confirmed.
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


# RAMM-03: Player cancels a booking
# BB-02: Cancel an active booking; cancellation should succeed.
def test_cancel_booking():

    booking = Booking(1, 101, 201)

    result = booking.cancel()

    assert result is True
    assert booking.status == "cancelled"
    assert booking.cancelledAt is not None


# RAMM-03: Player cancels a booking
# BB-03: Check that the cancellation time is recorded correctly.
def test_cancellation_timestamp():

    booking = Booking(1, 101, 201)

    booking.cancel()

    assert isinstance(booking.cancelledAt, datetime)
    assert booking.cancelledAt >= booking.createdAt


# RAMM-03: Player cancels a booking
# BB-04: Check that the booking is reported as cancelled after cancellation.
def test_is_cancelled():

    booking = Booking(1, 101, 201)

    booking.cancel()

    assert booking.isCancelled() is True


# RAMM-03: Player cancels a booking
# BB-05: Check that a confirmed booking is active and a cancelled booking is not.
def test_is_active():

    booking = Booking(1, 101, 201)

    assert booking.isActive() is True

    booking.cancel()

    assert booking.isActive() is False


# RAMM-03: Player cancels a booking
# BB-06: Try cancelling an already cancelled booking; the second attempt should fail.
def test_cancel_booking_twice():

    booking = Booking(1, 101, 201)

    first_result = booking.cancel()
    second_result = booking.cancel()

    assert first_result is True
    assert second_result is False
    assert booking.status == "cancelled"


# RAMM-03: Player cancels a booking
# BB-07: Retrieve booking details and check that the correct information is returned.
def test_get_booking_details():

    booking = Booking(1, 101, 201)

    details = booking.getDetails()

    assert details["bookingID"] == 1
    assert details["athleteID"] == 101
    assert details["slotID"] == 201
    assert details["status"] == "confirmed"
    assert details["cancelledAt"] is None
    assert isinstance(details["createdAt"], datetime)

# all tests passed, no defects found, 
# the automated tests examine the main functionality of the Booking class,
# including booking creation, cancellation, and status checking