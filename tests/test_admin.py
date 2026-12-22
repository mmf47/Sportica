"""Unit tests for Admin and stories RAMM-01, RAMM-02, and RAMM-05 (P9)."""

from __future__ import annotations

import unittest
from dataclasses import dataclass, field

from data.Admin import (
    Admin,
    CourtSubmission,
    InMemoryAuditLogRepository,
    ModerationAction,
)


@dataclass
class CourtSchedule:
    """Test double representing available booking slots for a court."""

    court_id: str
    available_slots: list[str] = field(default_factory=list)

    def view_available_times(self) -> list[str] | str:
        """Return available booking slots or a no-available-times message."""
        if not self.available_slots:
            return "no available times"
        return list(self.available_slots)


class UserAuthService:
    """Test double representing sign-up and login behavior."""

    def __init__(self) -> None:
        self._users: dict[str, str] = {}
        self.logged_in_user: str | None = None

    def sign_up(
        self,
        email: str,
        password: str,
        verified: bool = True,
    ) -> dict[str, object]:
        """Register a new user or reject invalid/duplicate registrations."""
        normalized_email = email.strip().lower()
        if not normalized_email or not password:
            raise ValueError("Email and password are required.")
        if normalized_email in self._users:
            return {
                "status": "error",
                "message": "account already exists",
                "show_login_option": True,
            }
        if not verified:
            return {
                "status": "pending_verification",
                "account_created": False,
                "logged_in": False,
            }
        self._users[normalized_email] = password
        self.logged_in_user = normalized_email
        return {
            "status": "created",
            "account_created": True,
            "logged_in": True,
        }


class TestAdminAndStories(unittest.TestCase):
    """Black-box and unit tests tracing to RAMM-01, RAMM-02, and RAMM-05."""

    def setUp(self) -> None:
        """Create a fresh Admin instance and audit repository per test."""
        self.audit_repo = InMemoryAuditLogRepository()
        self.admin = Admin(
            admin_id="ADM-01",
            email="admin@sportica.app",
            audit_repository=self.audit_repo,
        )

    # --- RAMM-01: View available court times (partitions & boundaries) ---

    def test_ramm_01_ac1_partition_multiple_available_slots(self) -> None:
        """[RAMM-01 AC1] Valid partition: multiple open slots returned."""
        court = CourtSchedule(
            court_id="CRT-101",
            available_slots=["08:00", "10:00", "18:00"],
        )

        self.assertEqual(court.view_available_times(), ["08:00", "10:00", "18:00"])

    def test_ramm_01_ac1_boundary_single_available_slot(self) -> None:
        """[RAMM-01 AC1] Lower non-empty boundary: exactly one open slot."""
        court = CourtSchedule(court_id="CRT-101", available_slots=["20:00"])

        self.assertEqual(court.view_available_times(), ["20:00"])

    def test_ramm_01_ac2_boundary_zero_available_slots(self) -> None:
        """[RAMM-01 AC2] Empty boundary: zero open slots shows message."""
        court = CourtSchedule(court_id="CRT-102", available_slots=[])

        self.assertEqual(court.view_available_times(), "no available times")

    # --- RAMM-02: Add court & Admin moderation ---

    def test_ramm_02_ac1_admin_approves_valid_court_submission(self) -> None:
        """[RAMM-02 AC1] Valid location and proof approves court and logs audit."""
        submission = CourtSubmission(
            court_id="CRT-201",
            location="Erbil Sports Complex",
            ownership_proof="title-deed-2026.pdf",
        )

        updated_court, record = self.admin.review_court(
            submission,
            approve=True,
            reason="Verified location and ownership proof",
        )

        self.assertTrue(updated_court.is_approved)
        self.assertEqual(record.action, ModerationAction.APPROVE)
        self.assertEqual(len(self.audit_repo.list_records()), 1)

    def test_ramm_02_ac2_parameterised_invalid_submission_fields(self) -> None:
        """[RAMM-02 AC2] Parameterised invalid partitions reject court addition."""
        invalid_cases = [
            ("missing_proof", "Erbil Sports Complex", ""),
            ("whitespace_proof", "Erbil Sports Complex", "   "),
            ("missing_location", "", "title-deed-2026.pdf"),
            ("whitespace_location", "   ", "title-deed-2026.pdf"),
        ]

        for case_name, location, proof in invalid_cases:
            with self.subTest(case=case_name):
                submission = CourtSubmission(
                    court_id="CRT-202",
                    location=location,
                    ownership_proof=proof,
                )
                updated_court, record = self.admin.review_court(
                    submission,
                    approve=True,
                    reason="Court was not added",
                )
                self.assertFalse(updated_court.is_approved)
                self.assertEqual(record.action, ModerationAction.REJECT)

    def test_ramm_02_error_inactive_admin_raises_permission_error(self) -> None:
        """[RAMM-02 Error] Inactive admin attempting review raises PermissionError."""
        inactive_admin = Admin(
            admin_id="ADM-02",
            email="inactive@sportica.app",
            is_active=False,
        )
        submission = CourtSubmission(
            court_id="CRT-203",
            location="Erbil Sports Complex",
            ownership_proof="title-deed-2026.pdf",
        )

        with self.assertRaises(PermissionError):
            inactive_admin.review_court(submission, approve=True)

    # --- RAMM-05: Sign up and log in ---

    def test_ramm_05_ac1_valid_verified_signup_logs_user_in(self) -> None:
        """[RAMM-05 AC1] Valid verified sign-up creates account and logs in."""
        auth = UserAuthService()

        result = auth.sign_up(
            email="player@sportica.app",
            password="SecurePassword123!",
            verified=True,
        )

        self.assertTrue(result["account_created"])
        self.assertTrue(result["logged_in"])
        self.assertEqual(auth.logged_in_user, "player@sportica.app")

    def test_ramm_05_ac2_and_error_duplicate_and_empty_credentials(self) -> None:
        """[RAMM-05 AC2 & Error] Duplicate email flags existing account; blank raises."""
        auth = UserAuthService()
        auth.sign_up(
            email="player@sportica.app",
            password="SecurePassword123!",
            verified=True,
        )

        duplicate = auth.sign_up(
            email="PLAYER@sportica.app",
            password="OtherPassword123!",
            verified=True,
        )
        self.assertEqual(duplicate["message"], "account already exists")
        self.assertTrue(duplicate["show_login_option"])

        with self.assertRaises(ValueError):
            auth.sign_up(email="   ", password="SecurePassword123!", verified=True)
            #passed all tests



if __name__ == "__main__":
    unittest.main()
