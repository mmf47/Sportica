MIN_HOURLY_PRICE = 1.0
MAX_HOURLY_PRICE = 500.0
MAX_COURTS_PER_OWNER = 25
MIN_TITLE_LENGTH = 3
DEFAULT_ACTIVE_STATUS = True


class CourtOwner:
    """Represents a court owner who manages courts, pricing, and events."""

    def __init__(self, ownerId, fullName, isVerifiedOwner=False):
        """Initialize a court owner account with managed courts and events."""
        if not fullName:
            raise ValueError("Court owner name is required.")
        self.ownerId = ownerId
        self.fullName = fullName
        self.isVerifiedOwner = isVerifiedOwner
        self.courts = {}
        self.events = []

    def addCourt(self, courtId, courtName, hourlyPrice, hasOwnershipProof):
        """Add a new court after checking ownership proof and court limits."""
        if not hasOwnershipProof:
            # Block unverified court listings so only proven owner courts are published
            raise ValueError("Court was not added: ownership proof is required.")
        if len(self.courts) >= MAX_COURTS_PER_OWNER:
            raise ValueError("Maximum number of courts per owner reached.")
        if courtId in self.courts:
            raise ValueError("Court with this ID already exists.")
        if hourlyPrice < MIN_HOURLY_PRICE or hourlyPrice > MAX_HOURLY_PRICE:
            raise ValueError("Hourly price is outside allowed limits.")
        self.courts[courtId] = {
            "courtId": courtId,
            "courtName": courtName,
            "hourlyPrice": hourlyPrice,
            "isActive": DEFAULT_ACTIVE_STATUS,
        }
        return self.courts[courtId]

    def updateCourtPrice(self, courtId, newPrice, requesterOwnerId):
        """Update the hourly price of a court owned by this user."""
        if requesterOwnerId != self.ownerId:
            # Restrict price edits to the owner of the court to enforce access control
            raise PermissionError("Access denied.")
        if courtId not in self.courts:
            raise KeyError("Court not found.")
        if newPrice < MIN_HOURLY_PRICE or newPrice > MAX_HOURLY_PRICE:
            raise ValueError("New hourly price is outside allowed limits.")
        self.courts[courtId]["hourlyPrice"] = newPrice
        return self.courts[courtId]

    def createEvent(self, courtId, eventTitle, eventDate, isAuthenticatedOwner):
        """Create an event or tournament on one of the owner's courts."""
        if not isAuthenticatedOwner:
            raise PermissionError("Only a logged-in court owner can create events.")
        if courtId not in self.courts:
            raise KeyError("Event requires a valid court belonging to this owner.")
        if len(eventTitle.strip()) < MIN_TITLE_LENGTH:
            raise ValueError("Event title is too short.")
        eventRecord = {
            "courtId": courtId,
            "eventTitle": eventTitle.strip(),
            "eventDate": eventDate,
        }
        self.events.append(eventRecord)
        return eventRecord

    def listCourtIds(self):
        """Return the list of court IDs managed by this owner."""
        return list(self.courts.keys())