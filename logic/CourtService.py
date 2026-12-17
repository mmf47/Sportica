
from data.Admin import Admin, CourtSubmission


class CourtService:

    def __init__(self):
        self.submissions = {}

        # Create an admin responsible for court verification
        self.admin = Admin(
            admin_id="A001",
            email="admin@sportica.com"
        )

    def addCourt(
        self,
        owner,
        courtId,
        courtName,
        location,
        hourlyPrice,
        ownershipProof
    ):

        # Create a court submission for admin review
        court_submission = CourtSubmission(
            court_id=courtId,
            location=location,
            ownership_proof=ownershipProof
        )

        # Ask the admin to review the submission
        result = self.admin.review_court(
            court_submission,
            approve=True
        )

        updated_court, record = result

        # Check whether the admin approved the court
        if not updated_court.is_approved:
            return "Court was not added."

        # Add the approved court to the owner's account
        try:
            court = owner.addCourt(
                courtId,
                courtName,
                hourlyPrice,
                True
            )

            court["location"] = location

            self.submissions[courtId] = court

            return "Court added successfully."

        except (ValueError, KeyError) as error:
            return str(error)
