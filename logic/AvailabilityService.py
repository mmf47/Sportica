
class AvailabilityService:

    def __init__(self):
        self.courts = {}

    def registerCourt(self, courtId, availableTimes):
        self.courts[courtId] = {
            "availableTimes": availableTimes,
            "bookedTimes": []
        }

    def getAvailableTimes(self, courtId):

        if courtId not in self.courts:
            return "Court not found."

        court = self.courts[courtId]

        available = [
            time for time in court["availableTimes"]
            if time not in court["bookedTimes"]
        ]

        if not available:
            return "No available times."

        return available

    def bookTime(self, courtId, selectedTime):

        if courtId not in self.courts:
            return "Court not found."

        court = self.courts[courtId]

        if selectedTime not in court["availableTimes"]:
            return "Invalid booking time."

        if selectedTime in court["bookedTimes"]:
            return "This time is already booked."

        court["bookedTimes"].append(selectedTime)

        return "Booking successful."
