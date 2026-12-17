"""Administrative moderation and court verification for Sportica."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Protocol


class ModerationAction(str, Enum):
    """Supported administrative moderation actions."""

    APPROVE = "approve"
    REJECT = "reject"


@dataclass(frozen=True)
class CourtSubmission:
    """Data required to review a newly submitted court."""

    court_id: str
    location: str
    ownership_proof: str
    is_approved: bool = False


@dataclass(frozen=True)
class ModerationRecord:
    """Audit entry for a completed admin review."""

    admin_id: str
    court_id: str
    action: ModerationAction
    reason: str = ""
    reviewed_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CourtLocationVerifier(Protocol):
    """Interface for checking whether a court's location is valid."""

    def verify_location(self, court: CourtSubmission) -> bool:
        """Return True if the court's claimed location is valid."""


class OwnershipProofVerifier(Protocol):
    """Interface for checking ownership proof of a court."""

    def verify_ownership(self, court: CourtSubmission) -> bool:
        """Return True if ownership proof is valid."""


class AuditLogRepository(Protocol):
    """Interface for storing moderation audit records."""

    def save(self, record: ModerationRecord) -> None:
        """Persist a moderation audit record."""


class BasicCourtLocationVerifier:
    """Checks that a court specifies a non-empty location."""

    def verify_location(self, court: CourtSubmission) -> bool:
        """Return True when a location string is present."""
        return bool(court.location and court.location.strip())


class BasicOwnershipProofVerifier:
    """Checks that ownership proof is provided."""

    def verify_ownership(self, court: CourtSubmission) -> bool:
        """Return True when ownership proof is present."""
        return bool(court.ownership_proof and court.ownership_proof.strip())


class InMemoryAuditLogRepository:
    """Simple in-memory audit log storage."""

    def __init__(self) -> None:
        self._records: list[ModerationRecord] = []

    def save(self, record: ModerationRecord) -> None:
        """Append a moderation record to the log."""
        self._records.append(record)

    def list_records(self) -> list[ModerationRecord]:
        """Return a copy of all recorded moderation actions."""
        return list(self._records)


class CourtReviewPolicy(ABC):
    """Abstract policy for deciding whether a court passes review."""

    @abstractmethod
    def can_approve(
        self,
        court: CourtSubmission,
        location_verifier: CourtLocationVerifier,
        ownership_verifier: OwnershipProofVerifier,
    ) -> bool:
        """Return True if the court meets approval criteria."""


class StandardCourtReviewPolicy(CourtReviewPolicy):
    """Requires both valid location and valid ownership proof."""

    def can_approve(
        self,
        court: CourtSubmission,
        location_verifier: CourtLocationVerifier,
        ownership_verifier: OwnershipProofVerifier,
    ) -> bool:
        """Verify court location and ownership before approval."""
        return location_verifier.verify_location(
            court
        ) and ownership_verifier.verify_ownership(court)


class Admin:
    """Platform administrator responsible for reviewing court submissions."""

    def __init__(
        self,
        admin_id: str,
        email: str,
        location_verifier: CourtLocationVerifier | None = None,
        ownership_verifier: OwnershipProofVerifier | None = None,
        review_policy: CourtReviewPolicy | None = None,
        audit_repository: AuditLogRepository | None = None,
        is_active: bool = True,
    ) -> None:
        self.admin_id = admin_id
        self.email = email
        self.is_active = is_active
        self._location_verifier = location_verifier or BasicCourtLocationVerifier()
        self._ownership_verifier = (
            ownership_verifier or BasicOwnershipProofVerifier()
        )
        self._review_policy = review_policy or StandardCourtReviewPolicy()
        self._audit_repository = audit_repository or InMemoryAuditLogRepository()

    def review_court(
        self,
        court: CourtSubmission,
        approve: bool,
        reason: str = "",
    ) -> tuple[CourtSubmission, ModerationRecord]:
        """Approve or reject a court submission and record the decision."""
        if not self.is_active:
            raise PermissionError("Inactive admin cannot perform moderation.")

        approved = approve and self._review_policy.can_approve(
            court,
            self._location_verifier,
            self._ownership_verifier,
        )
        action = (
            ModerationAction.APPROVE if approved else ModerationAction.REJECT
        )
        updated_court = CourtSubmission(
            court_id=court.court_id,
            location=court.location,
            ownership_proof=court.ownership_proof,
            is_approved=approved,
        )
        record = ModerationRecord(
            admin_id=self.admin_id,
            court_id=court.court_id,
            action=action,
            reason=reason,
        )
        self._audit_repository.save(record)
        return updated_court, record
