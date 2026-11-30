class Sport:
    """Stores information about a sport in Sportica."""

    def __init__(self, sportID, name):
        """Creates a sport with its ID and name."""
        self.sportID = sportID
        self.name = name

    def getName(self):
        """Returns the sport name."""
        return self.name